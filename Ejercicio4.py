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
    suma = dig1 + dig2
    print("La suma de sus digitos es:", suma)
else:
    print("EL numero ingresado no es de dos digitos.")
