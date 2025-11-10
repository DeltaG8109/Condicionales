print("24. Leer un número entero de tres dígitos y determinar cuántos dígitos pares tiene.")

numero = int(input("Ingrese un numero entero de 3 Dígitos: "))
copia = numero

digitosN = [0,0,0]

contPares = 0
if numero > 99 and numero < 1000:
    for dig in range(3):
       digito = numero % 10
       digitosN[dig] = digito 
       numero = numero // 10
       if(digito % 2 == 0):
          contPares = contPares + 1
          
else: 
    print("Debes ingresar un número de 3 digitos.")    
    
print(f"La cantidad de pares que hay en el #{copia} es de {contPares}.")    