#calculadora de areas rectangulo y triangulo 

class Area:
    pass

def area_triangulo(base, altura):
    return (base * altura) / 2

def area_rectangulo(base, altura):
    return base * altura

def area_circulo(radio):
    import math
    return math.pi * (radio ** 2)


    