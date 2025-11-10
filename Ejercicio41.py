print("41. Leer dos números enteros de dos dígitos y determinar si la diferencia entre los dos es un número primo. ")

numeros = [0,0]

for num in range(2):
    numero = int(input("Ingrese un numero entero de dos digitos: "))
    numeros[num] = numero

diferencia = numeros[0] - numeros[1] 

countPrimo = 0

for i in range(1,diferencia+1):
    if diferencia % i  == 0:
        countPrimo += 1 

if countPrimo == 2:
    print(f"La diferencia {diferencia} es un numero Primo.")
else:
    print(f"La diferencia {diferencia} NO es un numero Primo.")