print("43. Leer dos números enteros y determinar si la diferencia entre los dos es un número divisor exacto de alguno de los dos números.")

numero1 = int(input("Ingrese el 1er número entero: ")) 
numero2 = int(input("Ingrese el 2do número entero: ")) 

diferencia = numero1 - numero2
if diferencia == 0:
    print("No se puede dividir entre o")
else:
    if numero1 % diferencia == 0:
        print(f"La diferencia que es {diferencia} entre {numero1} es exacta.")
    if numero2 % diferencia == 0:
        print(f"La diferencia que es {diferencia} entre {numero2} es exacta.")
    else: 
        print(f"Ninguno de los dos numeros siendo divisor {diferencia} da exacto.")    
     