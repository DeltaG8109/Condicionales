print("46. Leer un número entero de 2 dígitos y si termina en 1 mostrar en pantalla su primer dígito, si termina en 2 mostrar en pantalla la suma de sus dígitos y si termina en 3 mostrar en pantalla el producto de sus dos dígitos.")

numero = int(input("Ingrese un número de dos digitos entero: "))
copia = numero

if numero > 9 and numero < 100:
    if numero % 10 == 1:
        pD = numero // 10
        print(f"El primer digito del {copia} es {pD}." )
    elif numero % 10 == 2:
         pD = numero // 10
         sD = numero % 10
         suma = pD + sD
         print(f"La suma de todos sus dígitos da como resultado {suma}")
    elif numero % 10 == 3:
        pD = numero // 10
        sD = numero % 10
        producto = pD * sD
        print(f"El producto de los digitos del {copia} es {producto}.")
    else:
        print("El número no termina ni en 1, ni en 2 ni en 3.")    