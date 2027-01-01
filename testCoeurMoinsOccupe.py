from tache import Tache
from simulateur import execution_parallele

durees = [8, 7, 6, 5, 4, 3]
taches = [Tache(i + 1, nom, d)
          for i, (nom, d) in enumerate(zip("ABCDEF", durees))]

execution_parallele(taches, 2)