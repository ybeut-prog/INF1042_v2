import math
class Forme:
    def __init__(self, longeur):
        self.longeur = longeur

    def aire(self):
        pass

    def perimetre(self):
        pass
class Triangle(Forme):
    def aire(self):
        return (math.sqrt(3) / 4) * (self.longeur ** 2)
    def perimetre(self):
        return self.longeur *3
class Pentagone(Forme):
    def aire(self):
        return (5 * self.longeur ** 2) / (4 * math.tan(math.pi / 5))
    def perimetre(self):
        return self.longeur *5
class Carre(Forme):
    def aire(self):
        return self.longeur ** 2
    def perimetre(self):
        return self.longeur *4
class Hexagone(Forme):
    def aire(self):
        return(3 * math.sqrt(3) / 2) * (self.longeur**2)
    def perimetre(self):
        return self.longeur *6
class Heptagone(Forme):
    def aire(self):
        return(7*self.longeur**2) / (4*math.tan(math.pi/7))
    def perimetre(self):
        return(self.longeur *7)
class Octagone(Forme):
    def aire(self):
        return(math.sqrt(2)+1)* 2 * (self.longeur ** 2)
    def perimetre(self):
        return self.longeur *8

formes = [Carre(3), Pentagone(3), Hexagone(3), Heptagone(3), Octagone(3),Triangle(3)]
for forme in formes:
  nom_classe = type(forme).__name__  # Récupère le nom exact de la classe
  print(f"Forme : {nom_classe}")
  print(f"  Périmètre : {forme.perimetre():.2f}")
  print(f"  Aire      : {forme.aire():.2f}")
  print("-" * 25)

