inventaire = {
    "stylos": 24,
    "cahiers": 15,
    "gommes": 10
}
print("Le nombre de Cahiers est",inventaire["cahiers"])
inventaire["marqueurs"] = 18
inventaire["stylos"] = 30
del inventaire["gommes"]
print(inventaire)