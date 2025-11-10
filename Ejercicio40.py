print("40. Leer dos números enteros y si la diferencia entre los dos es menor o igual a 10 entonces mostrar en pantalla todos los enteros comprendidos entre el menor y el mayor de los números leídos.")

numero1 = int(input("Ingrese el 1er numero entero: ")) 
numero2 = int(input("Ingrese el 2do Numero entero: "))

diferencia = numero1 - numero2

print(f"Numeros de Diferencia: {diferencia} Numeros.")

if diferencia <= 10:
    for i in range(diferencia):
        numero2 += 1
        print(f"{numero2} \n")

