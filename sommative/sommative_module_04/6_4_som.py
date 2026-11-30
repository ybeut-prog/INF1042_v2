achats = [
    ("Liam", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Speed Zone", "PlayStation", 49.99),
    ("Liam", "Pixel Quest", "Switch", 39.99),
    ("Noah", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Sky Builder", "PC", 29.99),
    ("Olivia", "Speed Zone", "Xbox", 54.99),
    ("Liam", "Sky Builder", "PC", 29.99),
    ("Noah", "Pixel Quest", "Switch", 39.99)
]
#1. Affiche tous les achats dans un format lisible.
print(*achats, sep="\n")
print("\n")

#2. Crée un ensemble contenant tous les titres de plateformes uniques.
plateformes_list = []
for k in range(len(achats)):
    plateformes_list.append((achats[k][2]))
set_plateformes=set(plateformes_list)
print("Plateformes unique:",set_plateformes)

#3. Crée un ensemble contenant toutes les jeux uniques.
jeux_list = []
for k in range(len(achats)):
    jeux_list.append((achats[k][1]))
set_jeux=set(jeux_list)
print("Jeux uniques:",set_jeux)
#4. Calcule le montant total dépensé par tous les clients et 5. Crée un dictionnaire qui indique combien d’argent chaque client a dépensé au total.
nom_list = []
for t in range(len(achats)):
    nom_list.append((achats[t][0]))
set_nom=set(nom_list)
montant = 0
montant_total = 0
prix ={}
for p in set_nom:
    montant = 0
    for t in range(len(nom_list)):
        if nom_list[t] == p:
            montant += achats[t][3]
    prix.update({p:montant})
    montant_total += montant
print("Le liste de prix par personne:", prix)
print("Totale:", round(montant_total,5))

#6. Détermine quel client a dépensé le plus d’argent.
high = 0
high_nom =[]
for number in prix.values():
    if number > high:
        high = number
for nom, n in prix.items():
    if high == n:
        high_nom.append(nom)
print(f"{high_nom}, avec le plus achats: {high}")

#7. Crée un dictionnaire qui indique combien de fois chaque jeu a été acheté.
dic_plat ={}
for l in set_plateformes:
    dic_plat.update({l : plateformes_list.count(l)})
print("Nombre achats sur le type de plateforme", dic_plat)
#8. Affiche seulement les achats faits sur PC.
print("\nTout les achats sur PC:")
for q in range(len(achats)):
    if achats[q][2] == "PC":
        print(achats[q])