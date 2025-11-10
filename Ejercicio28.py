print("28. Leer un número entero menor que 50 y positivo y determinar si es un número primo.")

numero = int(input("Ingrese un numero menor que 50 positivo: "))
copia = numero

contPVPrimo = 0

if numero > 0 and numero < 51:
    for num in range(1,numero + 1):
        if numero % num == 0:
            contPVPrimo += 1
    if contPVPrimo == 2:
        print(f"El número #{copia} es un numero primo.")
    else:
        print(f"El número #{copia} NO es un numero primo.")    
else: 
    print("Error: El número debe ser menor a 50 y positivo.")    