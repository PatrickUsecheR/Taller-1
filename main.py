frutes = ["Manzana", "Banana", "Cereza", "Durazno", "Uva"]

matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(f'El segundo elemento de frutes es: {frutes[1]}')
print(f'El elemento en la posicion [1][1] de matriz es: {matriz[1][1]}')

frutes.insert(2, "Estructura de Datos")

print(f'Despues de agregar "Estructura de Datos" el array es: {frutes}')

del matriz[2][2]
print(f'Despues de eliminar el elemento en la posicion [2][2] de matriz es: {matriz}')

indiceFrutes = frutes.index("Estructura de Datos")
print(f'El indice de "Estructura de Datos" en frutes es: {indiceFrutes}')

indiceMatriz = matriz[1].index(5)
print(f'El indice de 5 en la fila 1 de matriz es: {indiceMatriz}')
