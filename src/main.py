def calculer_moyenne(notes):
    if not notes:
        raise ValueError("La liste des notes est vide")
    return sum(notes) / len(notes)


def afficher_resultat(nom, notes):
    moyenne = calculer_moyenne(notes)
    print("Étudiant :", nom)
    print("Moyenne :", moyenne)
    print("Résultat :", "Admis" if moyenne >= 10 else "Non admis")


def main():
    afficher_resultat("Ahmed", [14, 16, 12, 18])


if __name__ == "__main__":
    main()
