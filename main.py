#Pruebas de area triangulo y rectangulo
from clases.areas import Area, area_triangulo, area_rectangulo, area_circulo

def main():
    print("Calculadora de áreas")
    print("1. Triángulo")
    print("2. Rectángulo")
    print("3. Círculo")

    figura = input("Seleccione una opción (1-3): ")

    if figura == '1':
        base = float(input("Ingrese la base del triángulo: "))
        altura = float(input("Ingrese la altura del triángulo: "))
        area = area_triangulo(base, altura)
        print(f"El área del triángulo es: {area}")

    elif figura == '2':
        base = float(input("Ingrese la base del rectángulo: "))
        altura = float(input("Ingrese la altura del rectángulo: "))
        area = area_rectangulo(base, altura)
        print(f"El área del rectángulo es: {area}")

    elif figura == '3':
        radio = float(input("Ingrese el radio del círculo: "))
        area = area_circulo(radio)
        print(f"El área del círculo es: {area}")

if __name__ == "__main__":
    main()