print("33. Leer un número entero y determinar si termina en 7.")

numero = int(input("Ingrese un numero entero: "))

if numero % 10 == 7:
    print(f"El número #{numero} termina en 7.")
else:
    print(f"El número #{numero} NO termina en 7.")