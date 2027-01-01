import os, csv
import matplotlib.pyplot as plt
from tests_adjaratou import lancer_tests


def charger_resultats(fichier_csv='resultats_adjaratou.csv'):
    if not os.path.exists(fichier_csv):
        return lancer_tests(fichier_csv=fichier_csv)
    with open(fichier_csv, 'r', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def tracer_graphiques(fichier_csv='resultats_adjaratou.csv', out='graphiques_adjaratou.png'):
    lignes = charger_resultats(fichier_csv)
    jeux = {}
    for r in lignes:
        jeux.setdefault(r['jeu'], []).append(r)
    fig, axes = plt.subplots(2, len(jeux), figsize=(13, 7.2))
    for idx, (nom, rows) in enumerate(jeux.items()):
        ps = [int(r['p']) for r in rows]
        axes[0, idx].plot(ps, ps, ':', color='0.4', label='Ideal (S = p)')
        axes[0, idx].plot(ps, [float(r['s_cmc']) for r in rows], 'o-', color='black', label='CMC')
        axes[0, idx].plot(ps, [float(r['s_rr']) for r in rows], 's--', color='0.2', label='RR (q=2)')
        axes[1, idx].axhline(100, linestyle=':', color='0.4', label='Ideal (100%)')
        axes[1, idx].plot(ps, [float(r['e_cmc_pct']) for r in rows], 'o-', color='black', label='CMC')
        axes[1, idx].plot(ps, [float(r['e_rr_pct']) for r in rows], 's--', color='0.2', label='RR (q=2)')
    plt.savefig(out, dpi=180, bbox_inches='tight')
    plt.show()


if __name__ == '__main__':
    tracer_graphiques()