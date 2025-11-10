print("34. Leer un número entero menor que mil y determinar cuántos dígitos tiene.")

numero = int(input("Ingrese un numero entero menor que mil: "))
copia = numero

contDigitos = 0

if numero < 1000:
    while numero > 0:
        contDigitos += 1 
        numero = numero // 10
         
    if contDigitos == 1:     
        print(f"El número #{copia} tiene {contDigitos} dígito.") 
    if contDigitos > 1:
        print(f"El número #{copia} tiene {contDigitos} dígitos.")       