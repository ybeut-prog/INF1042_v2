DansEcole = [
  {"nom":"Ava","niveau":12,"activites":["programmation","robotique","mathématiques"]},
  {"nom":"Liam","niveau":12,"activites":["football","musique","informatique"]},
  {"nom":"Emma","niveau":11,"activites":["danse","lecture","sciences"]},
  {"nom":"Noah","niveau":9,"activites":["robotique","dessin","mathématiques"]}]
nom =[]
niveau = []
activites_list =[]
activites = []
n = 0
for personne in range(len(DansEcole)):
    etude = DansEcole[personne]
    niveau.append(etude.pop("niveau"))
    nom.append(etude.pop("nom"))
    for list in etude.values():
        for i in range(len(list)):
            activites_list.append(list[i])
    activites.append(etude.pop("activites"))

#Les noms des eleves
print("Noms des eleves:",*nom, sep=", ")
#tous les noms de 12
for i in niveau:
    if i == 12:
        print(nom[n], "est 12eme")
    n += 1

#le plus haut
high = len(activites[0])
high_index = 0
meme = []
meme_index = 0
noms_avec_ac_haut =[]
for k in activites:
    if len(k) > high:
        high_index = len(k)
    high_index += 1
    if len(k) == high:
        meme.append(meme_index)
    meme_index += 1
for t in meme:
    noms_avec_ac_haut.append(nom[t])

print("Le plus activites d'un eleve:", high, "Etudiants qui ont faits le plus activites:",*noms_avec_ac_haut,sep="\n")
print("Il y a",activites_list.count("robotique"),"eleves qui font robotique")