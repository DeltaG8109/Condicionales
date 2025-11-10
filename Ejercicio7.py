print("7. Leer un número entero de dos dígitos y determinar si es primo y además si es negativo.")
print("---------------------------------------------------------------------------------------")
contador = 0

numero = int(input("Ingrese un número entero de dos digitos: "))
numeroC = numero
if(numero > 9 and numero < 100 or numero < -9 and numero > -100 ):
    if(numero < 0):
        numero = abs(numero)
        for i in range(1, numero + 1):
            if numero % i == 0:
                contador = contador + 1
        if(contador == 2):
            print(f"El {numeroC} es primo y Negativo")
            print("Para este ejercicio es primo y negativo, pero en la vida Real NO EXISTEN NUMEROS PRIMOS NEGATIVOS")
    else:
        for i in range(1, numero + 1):
            if numero % i == 0:
                contador = contador + 1
        print(f"El {numero} es positivo")
        if(contador == 2):
            print(f"El {numero} es Primo")
        else:
            print(f"El {numero} NO es Primo")