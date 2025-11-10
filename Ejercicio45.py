print("45. Leer un número entero de 2 dígitos y si es par mostrar en pantalla la suma de sus dígitos, si es múltiplo de 5 y menor que 30 mostrar en pantalla el primer dígito.")

numero = int(input("Ingrese un número entero de dos digitos: "))
copia = numero

suma = 0
digitos = []
if numero > 9 and numero < 100:
    for dig in range(2):
        digito = numero % 10
        digitos.append(digito)
        suma += digito
        numero = numero // 10
    
    digitos.reverse()
    
    if copia % 2 == 0:
        print(f"La suma de todos sus digitos es {suma}.")
    elif copia % 5 == 0 and copia < 30:
        print(f"El primer digito es {digitos[0]}.")
              
else:
    print("Error: El número debe ser de 2 dígitos.")