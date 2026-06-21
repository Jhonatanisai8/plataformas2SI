# -*- coding: utf-8 -*-
"""
Genera un archivo Excel con 20 registros ficticios para pruebas
"""
import pandas as pd
import random

random.seed(42)

datos = []
for i in range(1, 21):
    clima = random.choice(["Despejado", "Lluvia Fuerte"])
    reporte = random.choice(["Sin Reporte", "Alerta Activa"])
    
    if clima == "Lluvia Fuerte" and reporte == "Alerta Activa":
        prob = 0.95
    elif clima == "Lluvia Fuerte" and reporte == "Sin Reporte":
        prob = 0.70
    elif clima == "Despejado" and reporte == "Alerta Activa":
        prob = 0.40
    else:
        prob = 0.05
    
    datos.append({
        "ID": i,
        "Clima": clima,
        "Reporte_Transito": reporte,
        "Probabilidad_Bloqueo": prob,
        "Tamano_Grid": random.choice([8, 10, 12]),
        "Inicio_Fila": 0,
        "Inicio_Col": 0,
        "Destino_Fila": random.choice([7, 9, 11]),
        "Destino_Col": random.choice([7, 9, 11]),
        "Cantidad_Obstaculos": random.randint(5, 15)
    })

df = pd.DataFrame(datos)
df.to_excel("data_prueba.xlsx", index=False, sheet_name="Escenarios")
print(f"Archivo generado: data_prueba.xlsx ({len(datos)} registros)")
