print()
print("5. Leer un número entero de dos dígitos y determinar si ambos dígitos son pares.")
print()
print(
    "---------------------------------------------------------------------------------------"
)
print()

numero = int(input("Ingrese un numero entero de dos digitos: "))

if (numero > 9 and numero < 100):
    dig1 = numero // 10
    dig2 = numero % 10
    if (dig1 % 2 == 0) and (dig2 % 2 == 0):
        print("Ambos digitos son pares.")
    else:
        print("No ambos digitos son pares.")