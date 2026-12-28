// Le leaderboard (T706) de bout en bout sans navigateur : les envois de la page (jeu/envois.ts) contre les routes du serveur (server/leaderboard.ts),
// en mémoire, et contre une vraie base Postgres quand LEADERBOARD_PG en donne une (vide) ; sinon ce bloc est sauté. En `.mjs` pour que tsc ne suive pas
// les imports du serveur (ses types de Node gagneraient tous les essais).
import { afterAll, describe, expect, it } from "vitest";
import { baseMemoire, basePostgres } from "../../server/base";
import { origineTemps, ouvrirLeaderboard } from "../../server/leaderboard";
import { serveurHttp } from "../../server/page";
import { creerEnvois } from "../src/jeu/envois";
import { courseStade, STADE, tourEnVoiture } from "./courses";
const serveurs = [];
afterAll(() => {
  for (const s of serveurs) s.close();
});
const tour = tourEnVoiture(), lent = tourEnVoiture(void 0, 14), sprint = courseStade(STADE[0]);
/** Un serveur sur `base`, à l'heure qu'on lui donne. */
async function serveur(base, surRender = false) {
  const horloge = { t: 1e9 }, montres = [], lb = ouvrirLeaderboard(base, (l) => montres.push(l), surRender, () => horloge.t);
  const s = serveurHttp((q, r) => lb.http(q, r));
  serveurs.push(s);
  await new Promise((res) => s.listen(0, res));
  return { lb, horloge, montres, url: `http://127.0.0.1:${s.address().port}` };
}
const memoire = () => {
  const m = /* @__PURE__ */ new Map();
  return { m, getItem: (k) => m.get(k) ?? null, setItem: (k, v) => void m.set(k, v), removeItem: (k) => void m.delete(k) };
};
let graine = 1;
/** Un téléphone ; `reseau.coupe` : hors ligne. */
function telephone(url, m = memoire()) {
  const reseau = { coupe: false }, vu = { demandes: [], codes: [], attentes: [] }, g = graine++;
  const e = creerEnvois({
    api: url,
    memoire: m,
    version: "essai",
    alea: (n) => Uint8Array.from({ length: n }, (_, i) => (i * 7 + g) % 256),
    aller: (u, o) => reseau.coupe ? Promise.reject(new Error("hors ligne")) : fetch(u, o),
    plusTard: (f) => vu.attentes.push(f),
    demander: (p) => vu.demandes.push(p),
    reserve: (n, c) => vu.codes.push([n, c])
  });
  return { e, m, reseau, vu };
}
const jusqua = async (f) => {
  for (let i = 0; i < 2e3 && !f(); i++) await new Promise((r) => setTimeout(r, 5));
  if (!f()) throw new Error("rien");
};
const poster = (url, corps, entetes = {}, chemin = "/leaderboard") => fetch(url + chemin, { method: "POST", headers: { "content-type": "application/json", ...entetes }, body: typeof corps === "string" ? corps : JSON.stringify(corps) });
const depot = (o = {}) => ({ e: "tour", n: "Paul", s: tour.s, tr: tour.tr, k: "a".repeat(32), v: "essai", ...o });
describe("solo", () => {
  it("pas de pseudo : la carte le demande ; hors ligne le temps attend sur le téléphone, puis part et se confirme ; le code est donné une fois", async () => {
    const s = await serveur(baseMemoire()), t = telephone(s.url);
    t.m.setItem("obelisque.absolus", '[["tour","Ancien",12]]');
    const u = telephone(s.url, t.m);
    expect(u.m.getItem("obelisque.absolus")).toBeNull();
    await u.e.ouvrir();
    u.reseau.coupe = true;
    u.e.noter("tour", tour.s, tour.tr);
    expect(u.vu.demandes).toEqual([null]);
    u.e.nommer("Paul");
    await jusqua(() => u.vu.attentes.length > 0);
    expect(u.m.getItem("obelisque.envois")).toContain("tour");
    expect(s.lb.lignes()).toEqual([]);
    const v = telephone(s.url, t.m);
    await v.e.ouvrir();
    await jusqua(() => v.vu.codes.length > 0);
    expect(v.m.getItem("obelisque.envois")).toBe("{}");
    expect(v.e.absolu("tour")).toEqual({ nom: "Paul", t: tour.s });
    expect(v.vu.codes).toEqual([["Paul", expect.stringMatching(/^[A-Z2-9]{4}-[A-Z2-9]{4}$/)]]);
    v.e.noter("sprint", sprint.s, sprint.tr);
    await jusqua(() => (s.lb.lignes()?.length ?? 0) === 2);
    expect(v.vu.codes.length).toBe(1);
  });
  it("sans serveur (artefact) : ni envoi, ni carte, ni record absolu", () => {
    const vu = [], e = creerEnvois({ api: null, memoire: memoire(), version: "", alea: (n) => new Uint8Array(n), aller: () => {
      throw new Error("jamais");
    }, plusTard: () => vu.push(1), demander: () => vu.push(2), reserve: () => vu.push(3) });
    void e.ouvrir();
    expect(e.noter("tour", tour.s, tour.tr)).toBe(false);
    expect(e.absolu("tour")).toBeNull();
    expect(vu).toEqual([]);
  });
  it("serveur d'avant (pas de route) : le temps reste en attente, rien ne casse", async () => {
    const vieux = serveurHttp(() => false);
    serveurs.push(vieux);
    await new Promise((res) => vieux.listen(0, res));
    const t = telephone(`http://127.0.0.1:${vieux.address().port}`);
    t.m.setItem("obelisque.name", "Paul");
    await t.e.ouvrir();
    t.e.noter("tour", tour.s, tour.tr);
    await jusqua(() => t.vu.attentes.length > 0);
    expect(t.m.getItem("obelisque.envois")).toContain("tour");
  });
});
describe("pseudo réservé", () => {
  it("pris par un autre téléphone, jumeaux compris ; rendu par le code ; essais limités ; le multi le refuse à qui n'a pas la clé", async () => {
    const s = await serveur(baseMemoire()), a = telephone(s.url), b = telephone(s.url);
    a.e.nommer("Paul");
    await a.e.ouvrir();
    a.e.noter("tour", lent.s, lent.tr);
    await jusqua(() => a.vu.codes.length > 0);
    b.e.nommer("pàul");
    await b.e.ouvrir();
    b.e.noter("tour", tour.s, tour.tr);
    await jusqua(() => b.vu.demandes.length > 0);
    expect(b.vu.demandes).toEqual(["pàul"]);
    expect(b.m.getItem("obelisque.envois")).toContain("tour");
    expect(s.lb.lignes()).toEqual([["tour", "Paul", lent.s]]);
    expect(s.lb.admis("P-AUL", b.e.cle())).toBe(false);
    expect(s.lb.admis("Paul", void 0)).toBe(false);
    expect(s.lb.admis("Paul", a.e.cle())).toBe(true);
    expect(s.lb.admis("Anna", b.e.cle())).toBe(true);
    expect(await b.e.reprendre("Paul", "AAAA-AAAA")).toBe("code");
    expect(await b.e.reprendre("Paul", a.vu.codes[0][1].toLowerCase())).toBe("ok");
    await jusqua(() => b.m.getItem("obelisque.envois") === "{}");
    expect(s.lb.lignes()).toEqual([["tour", "Paul", tour.s]]);
    expect(s.lb.admis("Paul", a.e.cle())).toBe(false);
    const etats = [];
    for (let i = 0; i < 30; i++) {
      s.horloge.t += 12e4;
      etats.push((await poster(s.url, { n: "Paul", code: "BBBB-BBBB", k: "x".repeat(32) }, {}, "/pseudo")).status);
    }
    expect(etats.filter((x) => x === 429).length).toBeGreaterThan(8);
    expect(etats.slice(0, 6)).toEqual(Array(6).fill(403));
  });
});
describe("ce que le serveur refuse", () => {
  it("pseudo, temps, trace, taille, forme", async () => {
    const s = await serveur(baseMemoire());
    for (const [quoi, etat] of [[depot({ n: "<b>" }), 422], [depot({ s: 1 }), 422], [depot({ e: "toString" }), 422], [depot({ k: "court" }), 422], [depot({ tr: "AAA" }), 422], [depot({ s: tour.s - 2 }), 422], ["pas du json", 422], ["x".repeat(4e4), 413]]) {
      s.horloge.t += 1e4;
      const r = await poster(s.url, quoi).then((x) => x.status, () => 413);
      expect(r, JSON.stringify(quoi).slice(0, 60)).toBe(etat);
    }
    expect(s.lb.lignes() ?? []).toEqual([]);
  });
  it("une trace déjà envoyée par un autre, ou redonnée avec un autre temps", async () => {
    const s = await serveur(baseMemoire());
    expect((await poster(s.url, depot())).status).toBe(200);
    expect((await poster(s.url, depot())).status).toBe(200);
    for (const q of [depot({ n: "Zoé", k: "b".repeat(32) }), depot({ s: tour.s - 0.02 })]) {
      const r = await poster(s.url, q);
      expect([r.status, await r.json()]).toEqual([422, { why: "doublon" }]);
    }
  });
  it("origine : sur Render la page publique seule, préflight compris ; cadence par adresse", async () => {
    for (const [o, r, ok] of [["https://guillim.github.io", true, true], ["http://guillim.github.io", true, false], ["http://localhost:5173", true, false], [void 0, true, false], ["https://ailleurs.example", false, false], ["http://localhost:5173", false, true], [void 0, false, true]]) expect(origineTemps(o, r), `${o} ${r}`).toBe(ok);
    const s = await serveur(baseMemoire(), true), page = { origin: "https://guillim.github.io" };
    const oui = await fetch(s.url + "/leaderboard", { method: "OPTIONS", headers: page }), non = await fetch(s.url + "/leaderboard", { method: "OPTIONS", headers: { origin: "http://localhost" } });
    expect([oui.status, oui.headers.get("access-control-allow-origin"), non.status]).toEqual([204, page.origin, 403]);
    expect((await poster(s.url, depot(), { origin: "https://copie.example" })).status).toBe(403);
    expect((await poster(s.url, depot(), page)).status).toBe(200);
    const ip = { ...page, "cf-connecting-ip": "203.0.113.7" }, etats = [];
    for (let i = 0; i < 14; i++) etats.push((await poster(s.url, depot(), ip)).status);
    expect(etats.slice(0, 12)).toEqual(Array(12).fill(200));
    expect(etats[13]).toBe(429);
  });
});
/** Ce que toute base doit tenir : redémarrage, annulation d'un temps, panne puis retour. */
async function tient(ouvre, annuler) {
  let panne = false;
  const vraie = ouvre(), fragile = new Proxy(vraie, { get: (b, k) => (...a) => panne && k !== "fermer" ? Promise.reject(Object.assign(new Error("adresse secrète"), { code: "ECONNREFUSED" })) : b[k](...a) });
  const s = await serveur(fragile);
  expect((await poster(s.url, depot({ s: lent.s, tr: lent.tr }))).status).toBe(200);
  expect((await poster(s.url, depot())).status).toBe(200);
  expect((await poster(s.url, depot({ e: "sprint", n: "Anna", s: sprint.s, tr: sprint.tr, k: "b".repeat(32) }))).status).toBe(200);
  const plein = [["tour", "Paul", tour.s], ["sprint", "Anna", sprint.s]];
  expect(s.lb.lignes()).toEqual(plein);
  panne = true;
  expect((await poster(s.url, depot({ e: "sprint", s: sprint.s + 0, tr: courseStade(STADE[0], 8).tr }))).status).toBeGreaterThanOrEqual(422);
  s.horloge.t += 4e5;
  expect((await fetch(s.url + "/leaderboard")).status).toBe(200);
  panne = false;
  const neuf = await serveur(ouvre === baseMemoire ? vraie : ouvre());
  expect((await (await fetch(neuf.url + "/leaderboard")).json()).l).toEqual(plein);
  expect(neuf.lb.admis("Paul", "z".repeat(32))).toBe(false);
  await annuler("Paul", tour.s);
  neuf.horloge.t += 4e5;
  await neuf.lb.charger();
  expect(neuf.lb.lignes()).toEqual([["tour", "Paul", lent.s], ["sprint", "Anna", sprint.s]]);
  await neuf.lb.finir();
}
describe("base", () => {
  it("en mémoire : redémarrage du service, panne puis retour ; une panne au démarrage ne donne pas un tableau vide", async () => {
    const b = baseMemoire();
    let n = 0;
    const annule = [];
    const filtre = { ...b, charger: async () => {
      const d = await b.charger();
      return { ...d, temps: d.temps.map((t) => annule.includes(t.secondes) ? { ...t, secondes: lent.s } : t) };
    } };
    await tient(() => (n++, filtre), async (_p, s) => {
      annule.push(s);
    });
    const mort = await serveur({ ...baseMemoire(), charger: async () => {
      throw new Error("non");
    } });
    expect((await fetch(mort.url + "/leaderboard")).status).toBe(503);
    expect(mort.lb.lignes()).toBeNull();
    expect((await fetch(mort.url + "/health")).status).toBe(200);
    const illisible = await serveur(basePostgres("pas une adresse"));
    expect((await fetch(illisible.url + "/leaderboard")).status).toBe(503);
  });
  const pg = process.env.LEADERBOARD_PG;
  it.skipIf(!pg)("Postgres : tables créées, redémarrage, annulation en SQL, base injoignable", async () => {
    const { default: PG } = await import("../../server/node_modules/pg/lib/index.js");
    await tient(() => basePostgres(pg), async (p, s) => {
      const c = new PG.Client({ connectionString: pg });
      await c.connect();
      await c.query("update leaderboard set annule = true where pseudo = $1 and secondes = $2", [p, s]);
      await c.end();
    });
    const loin = await serveur(basePostgres(["postgres:", "//x", ":y", "@127.0.0.1:1/x"].join("")));
    expect((await fetch(loin.url + "/leaderboard")).status).toBe(503);
  });
});
