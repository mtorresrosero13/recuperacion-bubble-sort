cantidad = int(input("Cuantos numeros deseas ingresar?"))
numeros = []
for i in range(cantidad):
    numero = int(input(f"Ingrese el numero {i + 1}:"))
    numeros.append(numero)
print("\nLista original:", numeros)

#Algoritmo Bubble Sort
for i in range(cantidad):
    for x in range(0, cantidad - i - 1):
        if numeros[x] > numeros[x+1]:
            numeros[x], numeros[x+1] = numeros[x+1], numeros[x]
print("lista ordenada;", numeros)
