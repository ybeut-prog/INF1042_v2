solde = 250.00
try:
    rmontant=float(input("Quel montant veux-tu retirer de ton banque?"))
    if rmontant <= 0:
        raise ValueError("Erreur : le montant doit être positif.")
    if rmontant > solde:
        raise ValueError("Erreur : fonds insuffisants.")
except ValueError as e:
    if "could not convert" in str(e):
        print("Erreur : veuillez entrer un nombre valide.")
    else:
        print(e)
else:
    solde -= rmontant
    print(f"Retrait réussi. Nouveau solde : {solde:.2f} $")
finally:
    print("Fin de la transaction.")