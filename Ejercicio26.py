print("26. Leer un número entero de cuatro dígitos y determinar a cuanto es igual la suma de sus dígitos.")

numero = int(input("Ingrese un numero entero de 4 digitos: "))
copia = numero 

sumaTDigitos = 0

if numero > 999 and numero < 10000:
    for dig in range(4):
       digito = numero % 10
       sumaTDigitos = sumaTDigitos + digito
       numero  = numero // 10
       
    print(f"La suma de todos los digitos del número #{copia} es de {sumaTDigitos}.")   
else:
    print("Error: Debe ingresar un número de 4 Digitos Entero.")
    
