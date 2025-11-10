print("8. Leer un número entero de dos dígitos y \n determinar si sus dos dígitos son primos. \n")

while True:
    numero = int(input("Ingrese un numero de dos digitos Positivo: "))
    if numero > 9 and numero < 100:
        dig1 = numero // 10
        dig2 = numero % 10
        if((dig1 == 2 or dig1 or dig1 == 3 or dig1 == 5 or dig1 == 7) and (dig2 == 2 or dig2 == 3 or dig2 == 5 or dig2 == 7)):
            print(f"El #{numero} tiene dos digitos primo que es el {dig1} y {dig2}.\n")
        else:
            if(dig1 == 2 or dig1 or dig1 == 3 or dig1 == 5 or dig1 == 7):
                print(f"El #{numero} solo tiene un digito primo que es {dig1}.\n")
            if(dig2 == 2 or dig2 == 3 or dig2 == 5 or dig2 == 7):
                print(f"El #{numero} solo tiene un digito primo que es {dig2}.\n")
    else:
        print("Debes ingresar un numero de dos digitos Positivo , los primos no son Negativos.")