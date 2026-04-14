import numpy as np
import matplotlib.pyplot as plt

# Datos
xi = np.array([200, 190, 180, 170, 160, 150, 140, 130, 120, 110, 100, 90, 80, 70, 60, 50, 40, 30, 20, 10, 0])
fi = np.array([19.9, 20.5, 18.8, 18.7, 19.5, 19.7, 20.4, 20.3, 20.6, 22.6, 23.2, 24.2, 25.3, 25.9, 26.1, 26.4, 27.2, 28.4, 29.8, 32.8, 37.8])

# Función de Lagrange
def lagrange(x, x_points, y_points):
    P = 0
    n = len(x_points)
    for i in range(n):
        L = 1
        for j in range(n):
            if i != j:
                L *= (x - x_points[j]) / (x_points[i] - x_points[j])
        P += y_points[i] * L
    return P

# Índices a evaluar
indices = [4, 9, 14, 19]

# Diccionarios para guardar resultados
resultados = {
    "grado2": [],
    "grado3": [],
    "grado4": []
}

# --- Cálculo ---
for idx in indices:
    x_eval = xi[idx]
    y_real = fi[idx]

    # Grado 2 (3 puntos)
    if idx < 2:
        idxs2 = [0,1,2]
    elif idx > len(xi)-3:
        idxs2 = [-3,-2,-1]
    else:
        idxs2 = [idx-2, idx-1, idx+1]

    y2 = lagrange(x_eval, xi[idxs2], fi[idxs2])
    resultados["grado2"].append(y2)

    # Grado 3 (4 puntos)
    if idx < 2:
        idxs3 = [0,1,2,3]
    elif idx > len(xi)-3:
        idxs3 = [-4,-3,-2,-1]
    else:
        idxs3 = [idx-2, idx-1, idx+1, idx+2]

    y3 = lagrange(x_eval, xi[idxs3], fi[idxs3])
    resultados["grado3"].append(y3)

    # Grado 4 (5 puntos)
    if idx < 3:
        idxs4 = [0,1,2,3,4]
    elif idx > len(xi)-4:
        idxs4 = [-5,-4,-3,-2,-1]
    else:
        idxs4 = [idx-3, idx-2, idx-1, idx+1, idx+2]

    y4 = lagrange(x_eval, xi[idxs4], fi[idxs4])
    resultados["grado4"].append(y4)

    # Errores
    print(f"\nÍndice {idx}")
    print(f"x = {x_eval}, real = {y_real}")
    print(f"Error grado 2 = {y_real - y2}")
    print(f"Error grado 3 = {y_real - y3}")
    print(f"Error grado 4 = {y_real - y4}")

# --- Gráfica ---
plt.figure()

# Datos originales
plt.plot(xi, fi, 'o-', label='Datos originales')

# Interpolaciones
plt.scatter(xi[indices], resultados["grado2"], label='Grado 2', marker='x')
plt.scatter(xi[indices], resultados["grado3"], label='Grado 3', marker='s')
plt.scatter(xi[indices], resultados["grado4"], label='Grado 4', marker='^')

plt.xlabel('xi')
plt.ylabel('fi')
plt.title('Comparación interpolación Lagrange (grado 2, 3 y 4)')
plt.legend()
plt.grid()

plt.show()