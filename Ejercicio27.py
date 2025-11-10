print("27. Leer un número entero de cuatro dígitos y determinar cuántos dígitos pares tiene.")

numero = int(input("Ingrese un numero entero de cuatro digitos: "))
copia = numero

contDPares = 0

if numero > 999 and numero < 10000:
    digito = numero % 10
    numero = numero // 10
    if digito % 2 == 0:
        contDPares += 1
    print(f"La cantidad de pares que hay en el número #{copia} es de {contDPares}.")    
else:
    print("Error: El número debe ser de 4 digitos.")    