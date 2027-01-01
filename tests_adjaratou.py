import csv
from tache import Tache
from simulateur import execution_sequentielle, execution_parallele
from distribution import execution_round_robin


def preparer_jeux_de_tests():
    jeu_petites = [Tache(i+1, f'T{i+1}', d) for i, d in enumerate([2,3,1,4,2,2,3,1,2,4,3,1])]
    jeu_egales = [Tache(i+1, f'E{i+1}', 10) for i in range(8)]
    jeu_inegales = [Tache(1,'Lourde_1',50), Tache(2,'Petite_1',5), Tache(3,'Petite_2',5),
                    Tache(4,'Moyenne_1',10), Tache(5,'Petite_3',4), Tache(6,'Petite_4',6)]
    return {'Beaucoup de petites tâches (12)': jeu_petites,
            'Tâches égales (8x10)': jeu_egales, 'Tâches très inégales (6)': jeu_inegales}


def lancer_tests(nb_coeurs_liste=(1,2,3,4), quantum=2, fichier_csv='resultats_adjaratou.csv'):
    jeux = preparer_jeux_de_tests()
    lignes_csv, anomalies = [], []
    for nom_jeu, taches in jeux.items():
        t_seq = execution_sequentielle(taches)
        print(f'=== {nom_jeu} | T_seq = {t_seq} cycles ===')
        for p in nb_coeurs_liste:
            t_cmc = execution_parallele(taches, p)
            s_cmc, e_cmc = t_seq / t_cmc, (t_seq / t_cmc) / p
            t_rr = execution_round_robin(taches, p, quantum=quantum)
            s_rr, e_rr = t_seq / t_rr, (t_seq / t_rr) / p
            print(f'p={p} | CMC: T={t_cmc} S={s_cmc:.2f} E={e_cmc*100:.1f}% | RR: T={t_rr} S={s_rr:.2f} E={e_rr*100:.1f}%')
            if s_cmc > p + 1e-9 or s_rr > p + 1e-9:
                anomalies.append(f'{nom_jeu} p={p}')
            lignes_csv.append({'jeu': nom_jeu, 't_seq': t_seq, 'p': p, 't_cmc': t_cmc,
                              's_cmc': round(s_cmc,4), 'e_cmc_pct': round(e_cmc*100,2),
                              't_rr': t_rr, 's_rr': round(s_rr,4), 'e_rr_pct': round(e_rr*100,2)})
    with open(fichier_csv, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(lignes_csv[0].keys()))
        writer.writeheader(); writer.writerows(lignes_csv)
    print('Verification terminee : aucune anomalie (S <= p).' if not anomalies else anomalies)


if __name__ == '__main__':
    lancer_tests()