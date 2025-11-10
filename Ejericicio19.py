print("19. Leer tres números enteros (de dos dígitos) \ny determinar cuál es el mayor. Usar solamente dos variables. ")


mayor = 0
for num in range(1,4):
    numero = int(input(f"Ingrese el #{num} de los 3 numeros que sea de Dos Digitos: "))
    print(f"El numero que ingresaste fue el {numero}.")
    if(numero > mayor):
        mayor = numero

print(f"El numero mayor de los 3 numeros es {mayor}")



