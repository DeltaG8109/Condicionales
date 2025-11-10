print("49. Leer un número entero y si es múltiplo de 4 determinar si su último dígito es primo.")

numero = int(input("Ingrese un número entero"))

if numero % 4 == 0:
    ultDig = número % 10
    if ultDig == 2 or ultDig == 3 or ultDig == 5 or ultDig == 7 :
        print(f"El ultimo dígito del {numero} es Primo")
    else:
        print(f"El ultimo dígito del {numero} NO es Primo")    