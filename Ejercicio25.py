print("25.Leer un número entero de tres dígitos y determinar si alguno de sus dígitos es igual a la suma de los otros dos.")

numero = int(input("Ingrese un número entero de 3 digitos: "))
copia = numero

numeros = [0,0,0]

if numero > 99 and numero < 1000:
    for dig in range(3):
        digito = numero % 10
        numeros[dig] = digito
        numero = numero // 10

if numeros[2] + numeros[1] == numeros[0]:
    print(f"Los digitos {numeros[2]} + {numeros[1]} es igual a {numeros[0]}")
if numeros[2] + numeros [0] == numeros[1]:
    print(f"Los digitos {numeros[2]} + {numeros[0]} es igual a {numeros[1]}")
if numeros[0] + numeros [1] == numeros[2]:        
    print(f"Los digitos {numeros[0]} + {numeros[1]} es igual a {numeros[2]}")