produit = ("Clavier", 49.99, 12), ("Écran", 59.99, 12)
nom = []
prix =[]
quantite =[]
#organiser les objets
for type_de_produit in produit:
    nom.append(type_de_produit[0])
    prix.append(type_de_produit[1])
    quantite.append(type_de_produit[2])
#faire les phrases
for phrase_nombre in range(len(nom)):
    print(f"Le produit {nom[phrase_nombre]} coûte, {prix[phrase_nombre]} $ et il y en a, {quantite[phrase_nombre]} en stock.")