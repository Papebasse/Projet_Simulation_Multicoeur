def execution_round_robin(taches, nb_coeurs, quantum=2):
    
    file = [(t, t.duree, 0) for t in taches]
    libre = [0] * nb_coeurs  
    print("\n===== ROUND ROBIN (quantum =", quantum, ") =====")
    while file:
        c = libre.index(min(libre))  
        moment = max(libre[c], min(pret for _, _, pret in file))
        i = next(k for k, x in enumerate(file) if x[2] <= moment)
        tache, reste, _ = file.pop(i)

        duree = min(quantum, reste)
        fin = moment + duree
        libre[c] = fin
        print("Coeur", c + 1, ":", tache.nom, "de", moment, "a", fin)

        if reste > duree: 
            file.append((tache, reste - duree, fin))
            file.sort(key=lambda x: x[2])

    total = max(libre)
    print("Temps total :", total, "cycles")
    return total
