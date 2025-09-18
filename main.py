#Pruebas de area triangulo y rectangulo
from clases.areas import Area, area_triangulo, area_rectangulo

def main():
    print("Calculadora de áreas")
    print("1. Triángulo")
    print("2. Rectángulo")
    
    figura = input("Elige la opción 1 o 2: ")
    
    base = float(input("Ingresa la base: "))
    altura = float(input("Ingresa la altura: "))
    
    if figura == '1':
        area = area_triangulo(base, altura)
        print(f"El área del triángulo es: {area}")
    else:
        area = area_rectangulo(base, altura)
        print(f"El área del rectángulo es: {area}")

if __name__ == "__main__":
    main()