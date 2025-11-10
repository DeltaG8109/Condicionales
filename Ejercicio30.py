print("30.Leer un número entero de cuatro dígitos y determinar si el segundo dígito es igual al penúltimo")

numero = int(input("Ingrese un numero entero de cuatro digitos entero: "))
copia = numero

if numero > 999 and numero < 10000:
    dig2 = (numero // 100) % 10
    dig4 = (numero // 10) % 10
    
    if dig2 == dig4:
        print(f"El segundo dígito es igual al penultimo dígito del numero #{copia}.")
    else:
        print(f"El segundo dígito NO es igual al penulti dígito del numero #{copia}.")  
else: 
    print("Error: El numero debe ser de 4 digitos y positivo.")    