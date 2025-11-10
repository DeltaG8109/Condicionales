print("47. Leer dos números enteros de dos dígitos cada uno y si la diferencia entre los dos números es par mostrar en pantalla la suma de los dígitos de los números, si dicha diferencia es un número primo menor que 10 entonces mostrar en pantalla el producto de los dos números y si la diferencia entre ellos terminar en 4 mostrar en pantalla todos los dígitos por separado.")

numero1 = int(input("Ingrese el 1er número entero: "))
numero2 = int(input("Ingrese el 2do número entero: "))

diferencia = numero1 - numero2

contPrimo =0

for num in range(1,diferencia+1):
    if diferencia % num == 0:
        contPrimo += 1

if diferencia % 2 == 0:
    suma = numero1 + numero2
    print(f"La suma de los dos números es {suma}.")
elif contPrimo == 2 and diferencia < 10:
    producto = numero1 * numero2
    print(f"El producto de los dos números es {producto}.")
elif diferencia % 10 == 4:
    pDN1 = numero1 // 10
    sDN1 = numero1 % 10
    
    pDN2 = numero2 // 10
    sDN2 = numero2 % 10
    
    print(f"Los dígitos de {numero1} son: {pDN1} y {sDN1}.\nLos dígitos de {numero2} son: {pDN2} y {sDN2}.")
    