print("48. Leer un número entero y si es menor que 100 determinar si es primo.")

numero = int(input("Ingrese un número entero:"))

if numero < 100:
    countPrimo = 0
    for num in range(1,numero+1):
        if numero % num == 0:
            countPrimo += 1
    
    if countPrimo == 2:
        print("El número es primo.") 
    else:
        print("El número NO es primo.")           
else:
    print("El numero debe ser menor a 100.")    