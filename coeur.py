
class Coeur:

    def __init__(self, identifiant):
        self.identifiant = identifiant
        self.file_taches = []
        self.temps_occupe = 0
        self.planning = []

    def ajouter_tache(self, tache):
        debut = self.temps_occupe
        fin = debut + tache.duree

        self.file_taches.append(tache)

        self.planning.append({
            "tache": tache,
            "debut": debut,
            "fin": fin
        })

        self.temps_occupe = fin

    def afficher(self):

        print("\nCoeur :", self.identifiant)

        if not self.planning:
            print("Aucune tache affectee.")

        for operation in self.planning:
            tache = operation["tache"]

            print("Tache :", tache.nom)
            print("Duree :", tache.duree, "cycles")
            print("Debut :", operation["debut"], "cycles")
            print("Fin :", operation["fin"], "cycles")

        print("Temps occupe :", self.temps_occupe, "cycles")
