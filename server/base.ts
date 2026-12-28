// Le stockage du leaderboard (T706) : Postgres si DATABASE_URL est donnée (Neon en ligne), sinon la mémoire (local, essais).
// Rien n'interroge la base sans qu'on le demande : elle peut dormir. Ni l'adresse de la base ni le texte d'une erreur ne sortent d'ici.
import pg from 'pg';

/** Un temps tel qu'il s'écrit ; `cle` : le pseudo réduit à ce qui le distingue (shared/records.ts, cleNom). */
export interface Temps { epreuve: string; pseudo: string; cle: string; secondes: number; trace: string; version: string }
/** Un pseudo réservé : empreintes de la clé secrète du téléphone et du code de reprise. */
export interface Pseudo { cle: string; pseudo: string; empreinte: string; code: string }
export interface Base {
  /** Le meilleur temps non annulé de chaque pseudo, par épreuve, du plus ancien au plus récent ; et les pseudos réservés. */
  charger(): Promise<{ temps: Pick<Temps, 'epreuve' | 'pseudo' | 'secondes'>[]; pseudos: Pseudo[] }>;
  pseudo(cle: string): Promise<Pseudo | null>;
  /** Réserve le pseudo s'il est libre ; rend la réservation qui vaut. */
  reserver(p: Pseudo): Promise<Pseudo>;
  changer(p: Pseudo): Promise<void>;
  /** Qui a déjà envoyé exactement cette trace (temps annulés compris). */
  memeTrace(trace: string): Promise<{ cle: string; epreuve: string; secondes: number } | null>;
  meilleur(epreuve: string, cle: string): Promise<number | null>;
  ajouter(t: Temps): Promise<void>;
  fermer(): Promise<void>;
}

export function baseMemoire(): Base {
  const temps: (Temps & { annule?: boolean })[] = [], pseudos = new Map<string, Pseudo>();
  const meilleurs = () => {
    const m = new Map<string, Temps>();
    for (const t of temps) { const q = t.epreuve + ' ' + t.cle, a = m.get(q); if (!t.annule && (!a || t.secondes < a.secondes)) m.set(q, t); }
    return temps.filter(t => m.get(t.epreuve + ' ' + t.cle) === t);
  };
  return {
    charger: async () => ({ temps: meilleurs(), pseudos: [...pseudos.values()].map(p => ({ ...p })) }),
    pseudo: async cle => { const p = pseudos.get(cle); return p ? { ...p } : null; },
    reserver: async p => { const a = pseudos.get(p.cle) ?? p; pseudos.set(p.cle, { ...a }); return { ...a }; },
    changer: async p => { pseudos.set(p.cle, { ...p }); },
    memeTrace: async trace => temps.find(t => t.trace === trace) ?? null,
    meilleur: async (e, cle) => meilleurs().find(t => t.epreuve === e && t.cle === cle)?.secondes ?? null,
    ajouter: async t => { temps.push({ ...t }); },
    fermer: async () => {},
  };
}

const TABLES = `
create table if not exists leaderboard (id bigserial primary key, epreuve text not null, pseudo text not null, cle text not null,
  secondes double precision not null, cree_le timestamptz not null default now(), annule boolean not null default false,
  trace text not null, version text not null default '');
create table if not exists pseudos (cle text primary key, pseudo text not null, empreinte text not null, code text not null,
  cree_le timestamptz not null default now());`;

export function basePostgres(adresse: string): Base {
  let url: URL;
  // une adresse illisible : le serveur tourne sans tableau, et son texte (un secret) n'est recopié nulle part
  try { url = new URL(adresse); } catch {
    const non = async (): Promise<never> => { throw Object.assign(new Error('base'), { code: 'ADRESSE_ILLISIBLE' }); };
    return { charger: non, pseudo: non, reserver: non, changer: non, memeTrace: non, meilleur: non, ajouter: non, fermer: async () => {} };
  }
  const local = /^(localhost|127\.|\[::1\])/.test(url.hostname) || url.hostname === '';
  // les réglages TLS de l'adresse passeraient devant les nôtres : retirés, le certificat d'une base distante est toujours vérifié
  for (const k of ['sslmode', 'sslcert', 'sslkey', 'sslrootcert', 'uselibpqcompat']) url.searchParams.delete(k);
  // pas de `statement_timeout` : il part à la connexion, et un pooler (l'adresse « pooled » de Neon) peut la refuser pour cela
  const pool = new pg.Pool({
    connectionString: url.toString(), ssl: local ? false : { rejectUnauthorized: true }, max: 3,
    connectionTimeoutMillis: 10_000, query_timeout: 10_000, idleTimeoutMillis: 30_000,
  });
  // une connexion au repos coupée par la base qui s'endort : sans écouteur, l'erreur arrêterait le serveur
  pool.on('error', () => {});
  let pretes: Promise<unknown> | null = null;
  const q = async <R extends pg.QueryResultRow>(sql: string, v: unknown[] = []): Promise<R[]> => {
    pretes ??= pool.query(TABLES).catch(e => { pretes = null; throw e; });
    await pretes;
    return (await pool.query<R>(sql, v)).rows;
  };
  const un = async <R extends pg.QueryResultRow>(sql: string, v: unknown[]) => (await q<R>(sql, v))[0] ?? null;
  const pseudo = (cle: string) => un<Pseudo>('select cle, pseudo, empreinte, code from pseudos where cle = $1', [cle]);
  return {
    charger: async () => ({
      temps: await q<Temps>(`select epreuve, pseudo, secondes from (select distinct on (epreuve, cle) id, epreuve, pseudo, secondes
        from leaderboard where not annule order by epreuve, cle, secondes, id) m order by id`),
      pseudos: await q<Pseudo>('select cle, pseudo, empreinte, code from pseudos'),
    }),
    pseudo,
    reserver: async p => {
      await q('insert into pseudos (cle, pseudo, empreinte, code) values ($1, $2, $3, $4) on conflict (cle) do nothing', [p.cle, p.pseudo, p.empreinte, p.code]);
      return (await pseudo(p.cle))!;
    },
    changer: async p => { await q('update pseudos set empreinte = $2, code = $3 where cle = $1', [p.cle, p.empreinte, p.code]); },
    memeTrace: trace => un<{ cle: string; epreuve: string; secondes: number }>('select cle, epreuve, secondes from leaderboard where trace = $1 limit 1', [trace]),
    meilleur: async (e, cle) => (await un<{ s: number | null }>('select min(secondes) as s from leaderboard where epreuve = $1 and cle = $2 and not annule', [e, cle]))?.s ?? null,
    ajouter: async t => { await q('insert into leaderboard (epreuve, pseudo, cle, secondes, trace, version) values ($1, $2, $3, $4, $5, $6)', [t.epreuve, t.pseudo, t.cle, t.secondes, t.trace, t.version]); },
    fermer: () => pool.end(),
  };
}
