try:
    note_1 = float(input("donne note 1"))
    note_2 = float(input("donne note 2"))
    if note_1 < 0 or note_1 > 100 or note_2 < 0 or note_2 > 100:
        raise ("Erreur : la note doit être entre 0 et 100.")
except ValueError as e:
    if "Erreur :" in str(e):
        print(e)
    else:
        print("Erreur : veuillez entrer uniquement des valeurs numériques.")
else:
    moyenne = (note_1 + note_2) / 2
    print(f"La moyenne des deux notes est : {moyenne:.2f} / 100")
finally:
    print("Fin du programme.")


