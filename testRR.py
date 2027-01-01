from tache import Tache
from distribution import execution_round_robin

taches_6 = [
    Tache(1, "A", 8),
    Tache(2, "B", 7),
    Tache(3, "C", 6),
    Tache(4, "D", 5),
    Tache(5, "E", 4),
    Tache(6, "F", 3),
]

temps_rr = execution_round_robin(taches_6, 2, quantum=2)
print("Total (6 taches, 2 coeurs, quantum=2) :", temps_rr)