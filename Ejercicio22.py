print("22.Leer un número entero de tres dígitos y determinar si el primer dígito es igual al último.")

numero = int(input("Ingrese un numero entero de 3 Digitos: "))

digitosN = [0,0,0]

if numero > 99 and numero < 1000:
    for dig in range(0,3):
        digito = numero % 10
        digitosN[dig] = digito
        numero = numero // 10
        
        
else:
    print("Debe ingresar un número de 3 digitos.")  

if digitosN[0] == digitosN[2]:
    print(f"El primer dígito y el ultimo son iguales y el dígito es {digitosN[0]}.") 
else:
    print("El primer dígito y el ultimo no son iguales.")                 