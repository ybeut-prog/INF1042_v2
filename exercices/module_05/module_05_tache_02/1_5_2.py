while 1:
    texte = input("Entrez votre âge : ")
    try:
        age = int(texte)
    except ValueError:
        print("Erreur : l'âge doit être un nombre entier.")
    else:
        print(f"Vous avez {texte} ans.")
        break
