print("6. Leer un número entero de dos dígitos menor que 20 y determinar si es primo. ")
print(
    "---------------------------------------------------------------------------------------")

numero = int(input("Ingrese un número entero de dos dígitos menor que 20: "))

if (numero > 9 and numero < 20):
    print("El número ingresado es de dos dígitos menor que 20.")
else:
    print("El número ingresado no es un número de dos dígitos menor que 20.")