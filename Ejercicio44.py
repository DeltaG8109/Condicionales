print("44.Leer un número entero de 4 dígitos y determinar si el primer dígito es múltiplo de alguno de los otros dígitos.")

numero4Dig = int(input("Ingrese un número de 4 digitos: "))

digitos = []

for dig in range(4):
    digito = numero4Dig % 10
    digitos.append(digito)
    numero4Dig = numero4Dig // 10
    
digitos.reverse()

for multi in range(1,4):
    if digitos[multi] % digitos[0] == 0:
        print(f"El digito que es {digitos[multi]} es múltiplo de el primer digito es {digitos[0]}.")  
    else:
        print(f"El digito {digitos[multi]} NO es múltiplo del primer digito que es {digitos[0]}.")