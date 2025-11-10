from fractions import Fraction
import math

#Funciones

def solve_proportion(a,b,c):
    return (b*c)/a

def solve_for_x(a,b,c):
    return (c - b) / a

def factor_square_root(n):
    largest_square = 1
    for i in range(1,int(math.sqrt(n)) + 1):
        if n % (i * i) == 0:
            largest_square = i * i
    outside = int(math.sqrt(largest_square))
    inside = int(n / largest_square)
    if inside == 1:
        return f"{outside}"
    else:
        return f"{outside}√{inside}"
    
def decimal_to_fraction_and_percent(decimal):
    fraction = Fraction(decimal).limit_denominator()
    percent = decimal * 100
    return fraction, f"{percent:.2f}%"

def fraction_to_decimal_and_percent(numer, denom):
    decimal = numer / denom
    percent = decimal * 100
    return decimal, f"{percent:.2f}%"

def percent_to_decimal_and_fraction(percent):
    decimal = percent / 100
    fraction = Fraction(decimal).limit_denominator()
    return decimal, fraction

# Menú Interactivo

def show_menu():
    print("\n===== 🧮 Multi-Function Calculator =====")
    print("1. Resolver proporciones")
    print("2. Resolver para x (ecuación ax + b = c)")
    print("3. Factorizar raíces cuadradas")
    print("4. Convertir decimal -> fracción y porcentaje")
    print("5. Convertir fracción -> decimal y porcentaje")
    print("6. Convertir porcentaje -> decimal y fracción")
    print("0. Salir")
    print("===========================================")

def main():
    while True:
        show_menu()
        choice = input("Elige una opción: ")

        if choice == "1":
            print("\n--- Resolver proporción ---")
            a = float(input("Introduce a: "))
            b = float(input("Introduce b: "))
            c = float(input("Introduce c: "))
            x = solve_proportion(a,b,c)
            print(f"Resultado: x = {x}")

        elif choice == "2":
            print("\n--- Resolver para x (ax + b = c) ---")
            a = float(input("Introduce a: "))
            b = float(input("Introduce b: "))
            c = float(input("Introduce c: "))
            x = solve_for_x(a,b,c)
            print(f"Resultado: x = {x}")

        elif choice == "3":
            print("\n--- Factorizar raíz cuadrada ---")
            n = int(input("Introduce el número: "))
            print(f"Resultado: √{n} = {factor_square_root(n)}")

        elif choice == "4":
            print("\n--- Decimal -> Fracción y Porcentaje ---")
            d = float(input("Introduce el decimal: "))
            frac, perc = decimal_to_fraction_and_percent(d)
            print(f"Fracción: {frac}, Porcentaje: {perc}")

        elif choice == "5":
            print("\n--- Fracción -> Decimal y Porcentaje ---")
            num = float(input("Introduce el numerador: "))
            den = float(input("Introduce el denominador: "))
            dec, perc = fraction_to_decimal_and_percent(num, den)
            print(f"Decimal: {dec}, Porcentaje: {perc}")

        elif choice == "6":
            print("\n--- Porcentaje -> Decimal y Fracción ---")
            p = float(input("Introduce el porcentaje (sin %): "))
            dec, frac = percent_to_decimal_and_fraction(p)
            print(f"Decimal: {dec}, Fracción: {frac}")

        elif choice == "0":
            print("¡Hasta luego!")
            break

        else:
            print("❌ Opción no válida. Intenta otra vez.")

# Ejecución del programa
if __name__ == "__main__":
    main()