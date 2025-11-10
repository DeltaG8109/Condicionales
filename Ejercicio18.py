print("18. Leer un número entero de tres dígitos y determinar si algún dígito\n es múltiplo de los otros. \n")

numero = int(input("Ingrese un numero entero de 3 Digitos: "))

numeros = [0,0,0]

for num in range(3):
    digito = numero % 10
    numeros[num] = digito
    numero = numero // 10

if numeros[0] % numeros[1] == 0:
    print(f"El {numeros[0]} es multiplo de {numeros[1]}.")
else:
    print(f"El {numeros[0]} NO es multiplo de {numeros[1]}.")

if numeros[0] % numeros[2] == 0:
    print(f"El {numeros[0]} es multiplo de {numeros[2]}.")
else:
    print(f"El {numeros[0]} NO es multiplo de {numeros[2]}.")

if numeros[1] % numeros[0] == 0:
    print(f"El {numeros[1]} es multiplo de {numeros[0]}.")
else:
    print(f"El {numeros[1]} NO es multiplo de {numeros[0]}.")

if numeros[1] % numeros[2] == 0:
    print(f"El {numeros[1]} es multiplo de {numeros[2]}.")
else:
    print(f"El {numeros[1]} NO es multiplo de {numeros[2]}.")

if numeros[2] % numeros[0] == 0:
    print(f"El {numeros[2]} es multiplo de {numeros[0]}.")
else:
    print(f"El {numeros[2]} NO es multiplo de {numeros[0]}.")

if numeros[2] % numeros[1] == 0:
    print(f"El {numeros[2]} es multiplo de {numeros[1]}.")
else:
    print(f"El {numeros[2]} NO es multiplo de {numeros[1]}.")
