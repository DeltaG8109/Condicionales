print("10. Leer un número entero de dos dígitos y \ndeterminar si los dos dígitos son iguales. ")

numero = int(input("Ingrese un numero entero de dos digitos: "))

if numero > 9 and numero < 100:
    dig1 = numero // 10
    dig2 = numero % 10
    if(dig1 == dig2):
        print(f"El #{numero} sus digitos {dig1} y {dig2} son Iguales.")
    else:
        print(f"Los digitos {dig1} y {dig2} del #{numero} son Diferentes.")
else:
    print("El numero debe ser de dos digitos.")
