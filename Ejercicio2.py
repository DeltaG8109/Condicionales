print()
print("2. Leer un número entero y determinar si tiene 3 dígitos.")
print()
print("---------------------------------------------------------------------------------------")
print()

numero = int(input("Ingrese el numero entero: "))

if(numero > 99 and numero < 1000):
    print("El numero de de 3 Digitos.")
else:
    print("El numero NO es de 3 Digitos.")
