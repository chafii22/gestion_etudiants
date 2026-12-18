def determiner_mention(moyenne):
    if moyenne >= 16:
        return "Très bien"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez bien"
    if moyenne >= 10:
        return "Passable"
    return "Insuffisant"


def calculer_moyenne(notes):
    if not notes:
        raise ValueError("La liste des notes est vide")
    return sum(notes) / len(notes)


def afficher_resultat(nom, notes):
    moyenne = calculer_moyenne(notes)
    print("Étudiant :", nom)
    print("Moyenne :", moyenne)
    print("Résultat :", "Admis" if moyenne >= 10 else "Non admis")
    print("Mention :", determiner_mention(moyenne))


def main():
    afficher_resultat("Ahmed", [14, 16, 12, 18])


if __name__ == "__main__":
    main()
