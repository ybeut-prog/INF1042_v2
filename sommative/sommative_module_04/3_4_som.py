liste_a = ["Batterie", "Basse", "Piano", "Basse", "Guitare", "Batterie"]
liste_b = ["Piano", "Voix", "Guitare", "Synthé", "Piano"]
A = set(liste_a)
B = set(liste_b)

print(f"Instrument unique de liste A sont {A}")
print(f"Instrument unique de liste B sont {B}")
print(f"Instrument présents dans les deux listes sont {A & B}")
print(f"Instrument présents dans une des listes de liste A et B sont {A ^ B}")
print(f"Instrument des listes sont {A | B}")
