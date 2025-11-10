print("12. Leer dos números enteros de dos dígitos y \ndeterminar si tienen dígitos comunes.")

numero1 = int(input("Ingrese un numero entero: "))
numero2 = int(input("Ingrese un numero entero: "))

if(numero1 > 9 and numero1 < 100 or numero2 > 9 and numero2 < 100):
    dig1N1 = numero1 // 10
    dig2N1 = numero1 % 10

    dig1N2 = numero2 // 10
    dig2N2 = numero2 % 10

    if(dig1N1 == dig1N2):
        print(f"El {dig1N1} del #{numero1} es igual al {dig1N2} del #{numero2}.")
    else:
        print(f"El {dig1N1} del #{numero1} NO es igual al {dig1N2} del #{numero2}.")

    if(dig1N1 == dig2N2):
        print(f"El {dig1N1} del #{numero1} es igual al {dig2N2} del #{numero2}.")
    else:
        print(f"El {dig1N1} del #{numero1} NO es igual al {dig2N2} del #{numero2}.")

    if(dig2N1 == dig1N2):
        print(f"El {dig2N1} del #{numero1} es igual al {dig1N2} del #{numero2}.")
    else:
        print(f"El {dig2N1} del #{numero1} NO es igual al {dig1N2} del #{numero2}.")

    if(dig2N1 == dig2N2):
        print(f"El {dig2N1} del #{numero1} es igual al {dig2N2} del #{numero2}.")
    else:
        print(f"El {dig2N1} del #{numero1} NO es igual al {dig2N2} del #{numero2}.")