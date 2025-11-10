print("23. Leer un número entero de tres dígitos y determinar cuántos dígitos primos tiene.")

numero = int(input("Ingrese un numero entero de 3 Digitos: "))
copia = numero

numeros = [0,0,0]

contPrimos = 0


if numero > 99 and numero < 1000:
    for num in range(3):
        digito = numero % 10
        numeros[num] = digito
        numero = numero // 10
        if digito == 2 or digito == 3 or digito == 5 or digito == 7:
            contPrimos += 1
        
else:
    print("El numero debe ser de 3 digitos.")   
    
print(f"La cantidad de digitos primos que tiene el #{copia} es de {contPrimos}.")    