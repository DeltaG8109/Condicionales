print("29.Leer un número entero de cinco dígitos y determinar si es un número capicúo. Ej. 15651, 59895.")

numero = int(input("Ingrese un numero entero de cinco digitos: ")) 
copia = numero 

sumaC = 0
if numero > 9999 and numero < 100000:
    
    for dig in range(5):
        digito = numero % 10
        numero = numero // 10
        sumaC = (sumaC + digito) * 10
        print(sumaC)
        if numero == 0:  
            sumaC = sumaC // 10 
    if sumaC == copia:
        print("El número es capicuo.")    
    else:
        print("El número NO es capicuo.")    
else: 
    print("Error: El numero debe de ser de 5 digitos positivo.")    