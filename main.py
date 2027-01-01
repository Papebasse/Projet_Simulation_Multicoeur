
from tache import Tache
from simulateur import execution_sequentielle, execution_parallele
from distribution import execution_round_robin



# Creation des taches
t1 = Tache(1, "Calcul", 10)
t2 = Tache(2, "Lecture", 5)
t3 = Tache(3, "Traitement", 8)

liste_taches = [t1, t2, t3]


# Menu de selection
print("===== SIMULATEUR MULTICOEUR =====")
print("1. Un coeur")
print("2. Deux coeurs")
print("3. Trois coeurs")
print("4. Quatre coeurs")

choix = int(input("Choisissez le nombre de coeurs (1-4) : "))


# Verification du choix
if choix < 1 or choix > 4:
    print("Erreur : choisissez un nombre entre 1 et 4.")

else:

    # Execution sequentielle
    temps_seq = execution_sequentielle(liste_taches)

    # Execution parallele
    temps_para = execution_parallele(liste_taches, choix)

    # Comparaison des resultats
    print("\n===== COMPARAISON =====")
    print("Temps sequentiel :", temps_seq, "cycles")
    print("Temps parallele :", temps_para, "cycles")


execution_round_robin([t1, t2, t3], choix, quantum=2)