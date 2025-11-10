print("15. Leer un número entero de tres dígitos y determinar \na cuánto es igual la suma de sus dígitos. ")

numero = int(input("Ingrese un numero entero de 3 digitos: "))
copiaN = numero
suma = 0

if numero > 99 and numero < 1000:
    for num in range(0,3):
        digito = numero % 10
        suma = suma + digito
        numero = numero // 10
else:
    print("EL numero debe ser de 3 digitos.")

print(f"La suma de los digitos del #{copiaN} es de {suma}.")