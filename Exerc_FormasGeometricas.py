import math

# Classe base (Pai)
class Forma:
    def calcular_area(self):
        # Este método existe para ser substituído pelas filhas
        return 0

# Classe Quadrado
class Quadrado(Forma):
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado ** 2

# Classe Retângulo
class Retangulo(Forma):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura

# Classe Círculo
class Circulo(Forma):
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return math.pi * (self.raio ** 2)

# --- Demonstração ---

# Criamos uma lista com diferentes objetos
objetos_geometricos = [
    Quadrado(5),
    Retangulo(10, 2),
    Circulo(4)
]

print("Cálculo de Áreas:\n")

for item in objetos_geometricos:
    # O polimorfismo acontece aqui: 
    # Chamamos o MESMO método para tipos DIFERENTES de objetos.
    tipo = item.__class__.__name__
    area = item.calcular_area()
    
    print(f"A forma {tipo} possui área de: {area:.2f}")