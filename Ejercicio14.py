print("14. Leer dos números enteros de dos dígitos y determinar \na cuánto es igual la suma de todos los dígitos.\n")

numero1 = int(input("Ingrese el 1er numero entero de dos digitos: "))
numero2 = int(input("Ingrese el 2do numero entero de dos digitos: "))

dig1N1 = numero1 // 10
dig2N1 = numero1 % 10

dig1N2 = numero2 // 10
dig2N2 = numero2 % 10

sumaTDigitos = dig1N1 + dig2N1 + dig1N2 + dig2N2

print(f"La suma de de todo los digitos de los numeros {numero1} y {numero2} es de {sumaTDigitos}")