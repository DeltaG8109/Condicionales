print("35. Leer un número entero de dos dígitos, guardar cada dígito en una variable diferente y luego mostrarlas en pantalla.")

numero = int(input("Ingrese un número entero de dos digitos: "))
copia = numero 

dig1 = 0
dig2 = 0

if numero > 9 and numero < 100:
    for dig in range(2):
        digito = numero % 10
        numero = numero // 10
        print(dig)
        print(digito)
        if dig == 0:
            dig2 = digito
        if dig == 1:    
            dig1 = digito
            
    print(f"Los digitos del número #{copia} son {dig1} y {dig2}.")        
else: 
    print("Error: El número debe ser de dos dígitos.")    