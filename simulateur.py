
def execution_sequentielle(taches):

    temps_total = 0

    print("\n===== EXECUTION SEQUENTIELLE =====")

    for tache in taches:

        debut = temps_total
        fin = debut + tache.duree

        print("Tache :", tache.nom)
        print("Debut :", debut, "cycles")
        print("Fin :", fin, "cycles")
        print("-------------------------")

        temps_total = fin

    print("Temps total :", temps_total, "cycles")

    return temps_total

from coeur import Coeur


def execution_parallele(taches, nb_coeurs):

    # Creation des coeurs
    coeurs = []

    for i in range(nb_coeurs):
        coeurs.append(Coeur(i + 1))

    print("\n===== EXECUTION PARALLELE =====")

    # Distribution des taches
    for tache in taches:

        # Chercher le coeur le moins occupe
        coeur = min(coeurs, key=lambda c: c.temps_occupe)

        # Calcul du debut et de la fin
        debut = coeur.temps_occupe
        fin = debut + tache.duree

        # Afficher l'affectation
        print("\nTache :", tache.nom)
        print("Coeur :", coeur.identifiant)
        print("Debut :", debut, "cycles")
        print("Fin :", fin, "cycles")

        # Ajouter la tache au coeur
        coeur.ajouter_tache(tache)

    # Calcul du temps total
    temps_total = max(c.temps_occupe for c in coeurs)

    print("\n===== BILAN DES COEURS =====")

    for coeur in coeurs:
        coeur.afficher()

    print("\nTemps total parallele :", temps_total, "cycles")

    return temps_total
