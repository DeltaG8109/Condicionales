print("50. Leer un número entero y si es múltiplo de 4 mostrar en pantalla su mitad, si \nes múltiplo de 5 mostrar en pantalla su cuadrado y si es múltiplo e 6 mostrar en \npantalla su primer dígito. Asumir que el número no es mayor que 100. \n")

numero = int(input("Ingrese un numero entero menor a 100: ")) 
if numero < 100:
    if numero % 4 == 0:
        print(f"La mitad del {numero} es {numero/2}.")
    if numero % 5 == 0:
        print(f"El cuadrado del {numero} es {numero**2}.")
    if numero % 6 == 0:
        if numero > 0 and numero < 10:    
            print(f"El primer digito de {numero} es {numero}.")
        elif numero > 9 and numero < 100:
            print(f"El primer digito de {numero} es {numero//10}.")    
else:
    print("Error: El numero debe ser menor a 100.")