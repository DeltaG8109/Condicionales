print("36. Leer un número entero de 4 dígitos y determinar si tiene más dígitos pares o impares.")

numero = int(input("Ingrese un número entero de 4 digitos: "))
copia = numero # 1254

contPares = 0 #1 2
contImpares = 0 #1 2

if numero > 999 and numero < 10000:
    for dig in range(4):
        digito = numero % 10 # 4 5 2 1
        numero = numero // 10 #125 12 1 0
        
        if digito % 2 == 0:
            contPares += 1
        else:
            contImpares += 1
        
            
    if contPares > contImpares:
        print(f"El número #{copia} tiene más digitos Pares que Impares.")
    if contImpares > contPares:
        print(f"El número #{copia} tiene más digitos Impares que Pares.")
    if contPares == contImpares:
        print("Tienen la misma cantidad de numeros pares e impares.")    
else:
    print("Error: El número debe ser de 4 digitos entero.")    