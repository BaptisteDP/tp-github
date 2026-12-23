taches = []

def ajouter_tache(titre):
    taches.append({"titre": titre, "faite": False})

def valider_tache(index):
    if 0 <= index < len(taches):
        taches[index]["faite"] = True

def afficher_taches():
    for i, t in enumerate(taches):
        etat = "OK" if t["faite"] else "A faire"
        print(f"{i}. [{etat}] {t["titre"]}")

def main():
    ajouter_tache("Faire le TP")
    valider_tache(0)
    afficher_taches()

if __name__ == "__main__":
    main()

print("Fin du programme.")
