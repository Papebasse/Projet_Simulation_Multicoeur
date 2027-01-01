
class Tache:

    def __init__(self, identifiant, nom, duree):
        self.identifiant = identifiant
        self.nom = nom
        self.duree = duree

    def afficher(self):
        print("Identifiant :", self.identifiant)
        print("Nom :", self.nom)
        print("Durée :", self.duree, "cycles")
