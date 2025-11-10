print("38. Leer tres números enteros y determinar si el último dígito de los tres números es igual. \n")

numero1 = int(input("Ingrese el 1er numero entero: "))

numero2 = int(input("Ingrese el 1er numero entero: "))

numero3 = int(input("Ingrese el 1er numero entero: "))

if numero1 > 99 and numero1 < 1000 or numero2 > 99 and numero2 < 1000 or numero3 > 99 and numero3 < 1000:
    ultimoDigN1 = numero1 % 10
    ultimoDigN2 = numero2 % 10
    ultimoDigN3 = numero3 % 10

    if ultimoDigN1 == ultimoDigN2 == ultimoDigN3:
        print("Los 3 Numeros tienen el ultimo digito igual.")
    else:
        print("Los 3 Numeros tienen el ultimo digito igual.")
else:
    print("Error: El numero debe ser de 3 Digitos.")
    

