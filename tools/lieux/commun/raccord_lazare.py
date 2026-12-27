"""Raccord `havre` v13 → v14 pour ouvrir l'entrée centrale de `lazare` (travées 6, 7, 8, cour de Rome).

Le relevé brut OSM (`tools/map/data/havre.json`) n'étant pas présent hors ligne, ce script dérive
`havre-v14.txt` directement de `havre-v13.txt` en ne touchant aucun autre maillage ni aucune texture
(`facade` et `facade-m` restent identiques à l'octet pour `t402-raccord.test.mjs`) :
  - Sépare les vitrages des travées 6, 7, 8 (21 triangles à d = -0,75) et le reflet d'immeuble
    derrière la façade (2 triangles à d = 17,50) de `havre-verre` vers `loin-lazare-verre`,
    masqué par `lazare` (`remplace`) dès son ouverture.
  - Ajoute la barrière de porte `porte-lazare` (3 barrières de 3,5 m à bandes rouges et blanches,
    156 triangles, `vcFlat`), alignée sur l'axe des 3 baies à y_local = -0,45 m (dans l'aire de `havre`).
  - Passe la version à 14 et met à jour `tools/lieux/havre/fiche.json` et `empreinte.json`."""
import base64
import hashlib
import json
import math
import os
import struct
import zlib

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, '..', '..', '..'))
ZONES = os.path.join(RACINE, 'client', 'public', 'zones')
HAVRE_DIR = os.path.join(RACINE, 'tools', 'lieux', 'havre')

# Repère local de `lazare` (porte centrale, travée 7, nu extérieur d = -1,25)
LAZ_X, LAZ_Y, LAZ_CAP = -229.74, 1189.756, 126.54
PAS_BAIE = 75.1 / 15.0
BAIE_L = 3.5


def _deplan(buf, c):
    return np.frombuffer(buf, dtype=np.uint8).reshape(c, -1).T.copy().ravel().tobytes()


def _enplan(buf, c):
    return np.frombuffer(buf, dtype=np.uint8).reshape(-1, c).T.copy().ravel().tobytes()


def _srgb_to_lin(rgb):
    out = []
    for v in rgb:
        s = v / 255.0
        out.append(s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4)
    return out


def _jeu_pos(lx, ly, lz):
    """Repère local `lazare` → repère Three.js du jeu (x, z, -y)."""
    a = math.radians(LAZ_CAP - 90.0)
    ca, sa = math.cos(a), math.sin(a)
    gx = LAZ_X + lx * ca - ly * sa
    gy = LAZ_Y + lx * sa + ly * ca
    return (gx, lz, -gy)


def _jeu_nor(nx, ny, nz):
    a = math.radians(LAZ_CAP - 90.0)
    ca, sa = math.cos(a), math.sin(a)
    gx = nx * ca - ny * sa
    gy = nx * sa + ny * ca
    return (gx, nz, -gy)


def _construire_porte_lazare():
    """3 barrières de 3,5 m (travées 6, 7, 8) rouges et blanches, 156 triangles au total (`vcFlat`)."""
    pos, nor, col, idx = [], [], [], []
    rouge = _srgb_to_lin((196, 36, 32))
    blanc = _srgb_to_lin((242, 240, 234))
    acier = _srgb_to_lin((82, 88, 96))

    def quad(pts, n, c):
        k = len(pos) // 3
        tn = _jeu_nor(*n)
        for p in pts:
            pos.extend(_jeu_pos(*p))
            nor.extend(tn)
            col.extend(c)
        idx.extend([k, k + 1, k + 2, k, k + 2, k + 3])

    y_bar = 0.08
    for bi in (-1, 0, 1):
        xc = bi * PAS_BAIE
        x0, x1 = xc - BAIE_L / 2.0, xc + BAIE_L / 2.0
        # 2 poteaux d'acier (4 faces × 2 tris = 8 tris chacun → 16 tris par travée)
        for px in (x0 + 0.08, x1 - 0.08):
            pw, pd, z0, z1 = 0.045, 0.045, 0.0, 1.08
            quad([(px - pw, y_bar - pd, z0), (px + pw, y_bar - pd, z0), (px + pw, y_bar - pd, z1), (px - pw, y_bar - pd, z1)], (0, -1, 0), acier)
            quad([(px + pw, y_bar + pd, z0), (px - pw, y_bar + pd, z0), (px - pw, y_bar + pd, z1), (px + pw, y_bar + pd, z1)], (0, 1, 0), acier)
            quad([(px - pw, y_bar + pd, z0), (px - pw, y_bar - pd, z0), (px - pw, y_bar - pd, z1), (px - pw, y_bar + pd, z1)], (-1, 0, 0), acier)
            quad([(px + pw, y_bar - pd, z0), (px + pw, y_bar + pd, z0), (px + pw, y_bar + pd, z1), (px + pw, y_bar - pd, z1)], (1, 0, 0), acier)
        # Planche horizontale à 6 bandes alternées rouge/blanc (3 faces × 2 tris = 6 tris par bande → 36 tris par travée)
        z_b, z_t, hd = 0.72, 1.04, 0.05
        n_seg = 6
        for k in range(n_seg):
            sa = x0 + (x1 - x0) * k / n_seg
            sb = x0 + (x1 - x0) * (k + 1) / n_seg
            c = rouge if k % 2 == 0 else blanc
            quad([(sa, y_bar - hd, z_b), (sb, y_bar - hd, z_b), (sb, y_bar - hd, z_t), (sa, y_bar - hd, z_t)], (0, -1, 0), c)
            quad([(sb, y_bar + hd, z_b), (sa, y_bar + hd, z_b), (sa, y_bar + hd, z_t), (sb, y_bar + hd, z_t)], (0, 1, 0), c)
            quad([(sa, y_bar - hd, z_t), (sb, y_bar - hd, z_t), (sb, y_bar + hd, z_t), (sa, y_bar + hd, z_t)], (0, 0, 1), c)

    return {
        'position': np.asarray(pos, dtype=np.float32).reshape(-1, 3),
        'normal': np.asarray(nor, dtype=np.float32).reshape(-1, 3),
        'color': np.asarray(col, dtype=np.float32).reshape(-1, 3),
    }, np.asarray(idx, dtype=np.uint16)


def _extraire_sous_maille(att_map, idx, tri_mask):
    """Compacte une sous-maille ne conservant que les triangles où `tri_mask` est vrai."""
    tris = idx.reshape(-1, 3)[tri_mask]
    uniq, inv = np.unique(tris, return_inverse=True)
    new_att = {k: v[uniq].copy() for k, v in att_map.items()}
    return new_att, inv.astype(np.uint16)


def _ecrire_maille(buf, nom, mat, att_map, idx, ombre=0, ordre=0):
    """Ajoute une maille avec `plans=1` au tampon binaire (alignement 4 octets)."""
    while len(buf) % 4:
        buf.append(0)
    att_meta = {}
    for k, arr in att_map.items():
        while len(buf) % 4:
            buf.append(0)
        off = len(buf)
        flat = np.ascontiguousarray(arr, dtype=np.float32)
        c = flat.shape[1]
        buf.extend(_enplan(flat.tobytes(), 4 * c))
        att_meta[k] = [off, int(flat.size), int(c)]
    while len(buf) % 4:
        buf.append(0)
    ioff = len(buf)
    u32 = bool(len(idx) and int(idx.max()) >= 65536)
    idt = np.uint32 if u32 else np.uint16
    iarr = np.ascontiguousarray(idx, dtype=idt)
    buf.extend(_enplan(iarr.tobytes(), 4 if u32 else 2))
    return {
        'nom': nom,
        'mat': mat,
        'att': att_meta,
        'idx': [ioff, int(iarr.size)],
        'u32': u32,
        'tri': int(iarr.size // 3),
        'ombre': ombre,
        'ordre': ordre,
        'plans': 1,
    }


def main():
    src = os.path.join(ZONES, 'havre-v13.txt')
    dst = os.path.join(ZONES, 'havre-v14.txt')
    brut = open(src, 'rb').read()
    dec = zlib.decompress(base64.b64decode(brut)[4:])
    lj = struct.unpack('<I', dec[4:8])[0]
    doc = json.loads(dec[8:8 + lj])
    bin_orig = dec[8 + lj:]

    # Localiser et décoder `havre-verre`
    verre_idx_in_doc = next(i for i, m in enumerate(doc['mailles']) if m['nom'] == 'havre-verre')
    mv = doc['mailles'][verre_idx_in_doc]
    pl = mv.get('plans')
    att_v = {}
    for k, (off, cnt, stride) in mv['att'].items():
        rb = bin_orig[off:off + cnt * 4]
        if pl:
            rb = _deplan(rb, 4 * stride)
        att_v[k] = np.frombuffer(rb, dtype=np.float32).reshape(-1, stride)
    ioff, icnt = mv['idx']
    esz = 4 if mv.get('u32') else 2
    rib = bin_orig[ioff:ioff + icnt * esz]
    if pl:
        rib = _deplan(rib, esz)
    idx_v = np.frombuffer(rib, dtype=np.uint32 if mv.get('u32') else np.uint16)

    # Coordonnées dans le repère de la façade de la gare (s, d)
    pos = att_v['position']
    c0, b = math.radians(34.7), math.radians(1.84)
    dx, dy = pos[:, 0] + 43.0, -pos[:, 2] - 1063.0
    hx, hy, hz = dx * math.cos(c0) + dy * math.sin(c0), dy * math.cos(c0) - dx * math.sin(c0), pos[:, 1]
    sx, sy = hx - 0.5, hy - 214.4
    s = sx * math.cos(b) + sy * math.sin(b)
    dd = sy * math.cos(b) - sx * math.sin(b)

    s_b6_lo = -119.5 + 6 * PAS_BAIE - 0.15
    s_b8_hi = -119.5 + 9 * PAS_BAIE + 0.15
    tris_v = idx_v.reshape(-1, 3)
    move_mask = np.zeros(len(tris_v), dtype=bool)
    for t, (i0, i1, i2) in enumerate(tris_v):
        ss, ds, zs = s[[i0, i1, i2]], dd[[i0, i1, i2]], hz[[i0, i1, i2]]
        # Vitrages des travées 6, 7, 8 (d = -0,75)
        is_door_678 = (ss.min() > s_b6_lo and ss.max() < s_b8_hi and abs(ds.mean() + 0.75) < 0.15 and zs.max() < 6.0)
        # Grand miroir d'immeuble d'en face (d = 17,50), qui couperait l'intérieur de `lazare`
        is_mirror = (abs(ds.mean() - 17.50) < 0.25 and ss.min() < -80.0 and ss.max() > -80.0)
        if is_door_678 or is_mirror:
            move_mask[t] = True

    n_moved = int(move_mask.sum())
    assert n_moved == 23, f'attendu 23 triangles déplacés, trouvé {n_moved}'

    att_keep, idx_keep = _extraire_sous_maille(att_v, idx_v, ~move_mask)
    att_loin, idx_loin = _extraire_sous_maille(att_v, idx_v, move_mask)
    att_porte, idx_porte = _construire_porte_lazare()

    # Reconstruire proprement le binaire (on ajoute les nouveaux tableaux à la fin pour préserver tous les autres offsets à l'octet !)
    new_bin = bytearray(bin_orig)
    doc['mailles'][verre_idx_in_doc] = _ecrire_maille(new_bin, 'havre-verre', mv['mat'], att_keep, idx_keep, ombre=mv.get('ombre', 0), ordre=mv.get('ordre', 0))
    doc['mailles'].append(_ecrire_maille(new_bin, 'loin-lazare-verre', mv['mat'], att_loin, idx_loin, ombre=0, ordre=0))
    doc['mailles'].append(_ecrire_maille(new_bin, 'porte-lazare', 'vcFlat', att_porte, idx_porte, ombre=0, ordre=0))
    doc['version'] = 14

    jb = json.dumps(doc, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    while len(jb) % 4:
        jb += b' '
    corps = b'ZON1' + struct.pack('<I', len(jb)) + jb + bytes(new_bin)
    paquet = base64.b64encode(struct.pack('<I', len(corps)) + zlib.compress(corps, 9))
    open(dst, 'wb').write(paquet)

    # Mettre à jour fiche.json et empreinte.json de `havre`
    fiche_path = os.path.join(HAVRE_DIR, 'fiche.json')
    fiche = json.load(open(fiche_path, encoding='utf-8'))
    fiche['paquet']['version'] = 14
    open(fiche_path, 'w', encoding='utf-8').write(json.dumps(fiche, ensure_ascii=False, indent=2) + '\n')

    emp_path = os.path.join(HAVRE_DIR, 'empreinte.json')
    open(emp_path, 'w', encoding='utf-8').write(
        json.dumps({'paquet': fiche['paquet'], 'sha256': hashlib.sha256(paquet).hexdigest()}, ensure_ascii=False, indent=1) + '\n'
    )

    fixe_tri = sum(m['tri'] for m in doc['mailles'] if not m.get('modele'))
    print(f'écrit : {dst} ({len(paquet)} octets, {len(doc["mailles"])} maillages, fixe {fixe_tri} tri, déplacés {n_moved} tri, porte-lazare {idx_porte.size // 3} tri)')


if __name__ == '__main__':
    main()
