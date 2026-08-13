import tkinter as tk

frutes = ["Manzana", "Banana", "Cereza", "Durazno", "Uva"]
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]


print(frutes[1])
print(matriz[1][1])

frutes.insert(2, "Estructura de Datos")

print(frutes)

del matriz[2][2]
print(matriz)

indiceFrutes = frutes.index("Estructura de Datos")
print(indiceFrutes)

indiceMatriz = matriz[1].index(5)
print(indiceMatriz)

root = tk.Tk()
root.title("Arrays")
root.state("zoomed")

root.mainloop()