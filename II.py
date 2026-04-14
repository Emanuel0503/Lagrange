import numpy as np
import matplotlib.pyplot as plt

# Datos
xi = np.array([200, 190, 180, 170, 160, 150, 140, 130, 120, 110, 100, 90, 80, 70, 60, 50, 40, 30, 20, 10, 0])
fi = np.array([19.9, 20.5, 18.8, 18.7, 19.5, 19.7, 20.4, 20.3, 20.6, 22.6, 23.2, 24.2, 25.3, 25.9, 26.1, 26.4, 27.2, 28.4, 29.8, 32.8, 37.8])

# Función de Lagrange
def lagrange2(x, x_points, y_points):
    n = len(x_points)
    P = 0
    for i in range(n):
        L = 1
        for j in range(n):
            if i != j:
                L *= (x - x_points[j]) / (x_points[i] - x_points[j])
        P += y_points[i] * L
    return P

# Índices
indices = [2, 5, 8, 11, 14, 17, 20]

x_interp = []
y_interp = []
errores = []
rela = []

for idx in indices:
    x_eval = xi[idx]
    y_real = fi[idx]

    # Selección de 3 puntos 
    if idx < 2:
        idxs = [0, 1, 2]
    elif idx > len(xi) - 3:
        idxs = [-3, -2, -1]
    else:
        idxs = [idx-2, idx-1, idx+1]

    x_pts = xi[idxs]
    y_pts = fi[idxs]


    y_aprox = lagrange2(x_eval, x_pts, y_pts)

    #Error verdadero
    error = abs(y_real - y_aprox)

    #Error relativo porcentual
    rel = (abs(error)/abs(y_real))*100

    x_interp.append(x_eval)
    y_interp.append(y_aprox)
    errores.append(error)
    rela.append(rel)

    print(f"Índice {idx}")
    print(f"x = {x_eval}")
    print(f"Valor real = {y_real}")
    print(f"Interpolado (grado 2) = {y_aprox}")
    print(f"Error (fi - interpolado) = {error}")
    print(f"Error relativo porcentual = {rel}\n")

promedio = sum(rela)/len(rela)
print(f"promedio = {promedio}\n")

er = np.array(errores)
desv = np.std(er)
print(f"Desviacion estandar = {desv}\n")

# Gráfica
def Grafico2():
    plt.figure()
    plt.plot(xi, fi, 'o-', label='Datos originales')
    plt.scatter(x_interp, y_interp, marker='x', s=100, label='Interpolaciones grado 2')

    plt.xlabel('xi')
    plt.ylabel('fi')
    plt.title('Interpolación de Lagrange grado 2')
    plt.legend()
    plt.grid()
    plt.show()

Grafico2()