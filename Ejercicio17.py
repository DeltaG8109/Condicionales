print("17. Leer un número entero de tres dígitos y \ndeterminar en qué posición está el mayor dígito.\n")

numero = int(input("Ingrese un numero entero de 3 digitos: "))

numeros = [0,0,0]
mayor = 0
for num in range(3):
    digito = numero % 10
    numeros[num] = digito
    numero = numero // 10

if numeros[0] > numeros[1]:
    mayor= numeros[0]
if numeros[1] > numeros[2]:
    mayor = numeros[0]

print(f"El numero mayor es {numeros[1]}.")