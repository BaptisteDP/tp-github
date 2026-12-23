taches = []

def ajouter_tache(titre):
    taches.append({"titre": titre, "faite": False})

def afficher_taches():
    for i, t in enumerate(taches):
        etat = "OK" if t["faite"] else "A faire"
        print(f"{i}. [{etat}] {t["titre"]}")
