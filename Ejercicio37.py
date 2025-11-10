print("37. Leer dos números enteros y determinar cuál es múltiplo de cuál.")

numero1 = int(input("Ingrese el 1er número entero: "))
numero2 = int(input("Ingrese el 2do número entero: "))

if numero1 % numero2 == 0:
    print(f"El número #{numero1} es múltiplo del número #{numero2}.")
elif numero2 % numero1 == 0:
    print(f"El número #{numero2} es múltiplo del número #{numero1}.")
else:
    print("Ninguno es múltiplo del otro.")   
    