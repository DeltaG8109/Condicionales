print("20. Leer tres números enteros y mostrarlos ascendentemente. ")

ascendente = [0,0,0]

for num in range(1,4):
    numero = int(input(f"Ingrese el #{num} entero: "))

    if numero > ascendente[0]:
        ascendente[0] = numero
    if numero > ascendente[1]:
        ascendente[0] = ascendente[1]
        ascendente[1] = numero
    if numero > ascendente[2]:
        ascendente[1] = ascendente[2]
        ascendente[2] = numero
        
        

print(f"Los numero ascendentemente son asi {ascendente[0]} , {ascendente[1]}, {ascendente[2]}.")