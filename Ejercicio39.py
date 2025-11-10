print("39. Leer tres números enteros de tres dígitos y determinar si el penúltimo\n dígito de los tres números es igual.")

numeros = [0,0,0]

penDigitos = [0,0,0]

for num in range(3):
    numeros[num] = int(input(f"Ingrese el numero {num}: "))

    for penDig in range(1):
        digito = (numeros[num] // 10) % 10
        penDigitos[num] = digito
        print(penDigitos)


if(penDigitos[0] == penDigitos[1] == penDigitos[2]):
    print(f"Los penultimos digitos del numero #{numeros} son Iguales.")
else:
    print(f"Los penultimos digitos del numero #{numeros} NO son Iguales.")