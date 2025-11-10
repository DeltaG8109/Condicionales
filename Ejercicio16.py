print("16. Leer un número entero de tres dígitos y determinar si \nal menos dos de sus tres dígitos son Iguales.\n")

numero = int(input("Ingrese un numero de 3 digitos: "))
copiaN = numero
numeros = [0,0,0];
for num in range(0,3):
    digito = numero % 10
    numeros[num] = digito
    numero = numero // 10

if(numeros[0] == numeros[1] == numeros[2]):
    print(f"Los tres numeros son iguales.Serian estos {numeros[0]} {numeros[1]} {numeros[2]}.")
else:
    print(f"Los digitos del #{numero} no son iguales.")
