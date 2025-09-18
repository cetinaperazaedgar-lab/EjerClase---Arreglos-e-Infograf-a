import random
import pandas as pd

alumnos = [[random.randint(50, 100) for _ in range(6)] for _ in range(500)]

columnas = [f"Materia {i+1}" for i in range(6)]
filas = [f"Alumno {i+1}" for i in range(500)]

tabla = pd.DataFrame(alumnos, index=filas, columns=columnas)

print(tabla)

calificacion = tabla.loc["Alumno 321", "Materia 5"]
print(f"\nCalificación del Alumno 321 en la Materia 5: {calificacion}")
