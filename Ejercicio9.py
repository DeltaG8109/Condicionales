print("9. Leer un número entero de dos dígitos y \ndeterminar si un dígito es múltiplo del otro.\n")

numero = int(input("Ingrese un numero de dos digitos : \n"))

numero = abs(numero)

if numero > 9 and numero < 100:
    
    dig1 = numero // 10
    dig2 = numero % 10

    if(dig1 % dig2 == 0 and numero > 0):
        print(f"El {dig1} es multiplo de {dig2}.")
    else:
        print(f"El {dig1} NO es multiplo de {dig2}.")

    if(dig2 % dig1 == 0 and numero > 0):
        print(f"El {dig2} es multiplo de {dig1}. +")
    else:
        print(f"El {dig2} NO es multiplo de {dig1}.")

else:
    print("Debe ser un numero de Dos Digitos.")   

