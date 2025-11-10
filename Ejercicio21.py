print("21. Leer tres números enteros de dos dígitos cada uno y determinar en cuál de ellos se encuentra el mayor dígito.")

numeros = [0,0,0]
digitosN1 = [0,0]
digitosN2 = [0,0]
digitosN3 = [0,0]

for num in range(1,4):
    numero = int(input(f"Ingrese el #{num}: "))
    
    for cD in range(2):
        digito = numero % 10
        
        if num == 1:
           digitosN1[cD] = digito
            
        if num == 2:
           digitosN2[cD] = digito
           
        if num == 3:
           digitosN3[cD] = digito
           
        
        numero = numero // 10  

mayorN1 = 0
mayorN1 = 0
mayorN1 = 0

if digitosN1[1] > digitosN1[0]:
    mayorN1 = digitosN1[1]
else:
    mayorN1 = digitosN1[0]
    

if digitosN2[1] > digitosN2[0]:
    mayorN2 = digitosN2[1]
else:
    mayorN2 = digitosN2[0]
    

if digitosN3[1] > digitosN3[0]:
    mayorN3 = digitosN3[1]
else:
    mayorN3 = digitosN3[0]        
    
mayorXTodos = 0
    
if mayorN1 > mayorN2:
    mayorXTodos = mayorN1
else: 
    mayorXTodos = mayorN2
    
if mayorN3 > mayorXTodos:
    mayorXTodos = mayorN3
    
print(f"El mayor de todos los digitos es {mayorXTodos}")
        
            
        