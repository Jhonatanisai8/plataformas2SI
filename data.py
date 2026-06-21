# -*- coding: utf-8 -*-
"""
SafeRoute AI: Datos Ficticios de Prueba
Sistemas Inteligentes

Este archivo contiene datos de ejemplo para sustentar la presentación
muestra las entradas y salidas del sistema.
"""

# 1. ESCENARIOS DE PRUEBA - VARIABLES AMBIENTALES

escenarios_ambientales = [
    {
        "id": 1,
        "nombre": "Caso Base - Sin Riesgo",
        "clima": "Despejado",
        "reporte": "Sin Reporte",
        "probabilidad_bloqueo_esperada": 0.05,
        "riesgo_activo": False,
        "descripcion": "Condiciones normales, calle despejada"
    },
    {
        "id": 2,
        "nombre": "Solo Alerta de Transito",
        "clima": "Despejado",
        "reporte": "Alerta Activa",
        "probabilidad_bloqueo_esperada": 0.40,
        "riesgo_activo": False,
        "descripcion": "Hay reporte de incidente pero el clima es favorable"
    },
    {
        "id": 3,
        "nombre": "Lluvia sin Reporte",
        "clima": "Lluvia Fuerte",
        "reporte": "Sin Reporte",
        "probabilidad_bloqueo_esperada": 0.70,
        "riesgo_activo": True,
        "descripcion": "Lluvia intensa incrementa riesgo de inundacion/bloqueo"
    },
    {
        "id": 4,
        "nombre": "Emergencia Maxima",
        "clima": "Lluvia Fuerte",
        "reporte": "Alerta Activa",
        "probabilidad_bloqueo_esperada": 0.95,
        "riesgo_activo": True,
        "descripcion": "Combinacion critica: lluvia + alerta activa"
    }
]

# 2. TABLA DE PROBABILIDAD CONDICIONAL (CPT)

tabla_probabilidad_condicional = {
    "encabezados": ["Clima", "Reporte Tránsito", "P(Bloqueo = True)", "Riesgo Activo"],
    "datos": [
        ["Despejado", "Sin Reporte", 0.05, "No"],
        ["Despejado", "Alerta Activa", 0.40, "No"],
        ["Lluvia Fuerte", "Sin Reporte", 0.70, "Si"],
        ["Lluvia Fuerte", "Alerta Activa", 0.95, "Si"]
    ],
    "descripcion": "Tabla de Probabilidad Condicional (CPT) de la Red Bayesiana"
}

# 3. CONFIGURACIONES DE GRID DE PRUEBA

configuraciones_grid = [
    {
        "id": 1,
        "nombre": "Grid Pequeño (5x5)",
        "tamano": 5,
        "inicio": (0, 0),
        "fin": (4, 4),
        "obstaculos": {(1, 2), (2, 2), (3, 1)},
        "descripcion": "Grid simple para pruebas basicas"
    },
    {
        "id": 2,
        "nombre": "Grid Mediano (10x10)",
        "tamano": 10,
        "inicio": (0, 0),
        "fin": (9, 9),
        "obstaculos": {(2, 2), (2, 3), (3, 3), (4, 3), (5, 7), (6, 7), (7, 7), (8, 2)},
        "descripcion": "Grid estandar con obstaculos dispersos"
    },
    {
        "id": 3,
        "nombre": "Grid Grande (15x15)",
        "tamano": 15,
        "inicio": (0, 0),
        "fin": (14, 14),
        "obstaculos": set(),
        "descripcion": "Grid grande sin obstaculos predefinidos"
    }
]

# 4. ZONAS BAYESIANAS (Corredor Central)

def generar_zonas_bayesianas_ejemplo(tamano):
    """
    Genera las zonas de incertidumbre (corredor central).
    Estas celdas tienen costo adicional cuando el riesgo esta activo.
    """
    zonas = set()
    medio = tamano // 2
    for f in range(tamano):
        zonas.add((f, medio))
        if medio - 1 >= 0:
            zonas.add((f, medio - 1))
    return zonas

# 5. EJEMPLOS DE SALIDAS ESPERADAS

resultados_esperados = [
    {
        "escenario": "Caso Base (Despejado, Sin Reporte)",
        "grid_tamano": 10,
        "inicio": (0, 0),
        "fin": (9, 9),
        "algoritmo": "A*",
        "camino_encontrado": True,
        "longitud_camino": 18,
        "costo_camino": 18,
        "nodos_explorados": 45,
        "tiempo_ms": 1.2,
        "riesgo_activo": False
    },
    {
        "escenario": "Emergencia Maxima (Lluvia + Alerta)",
        "grid_tamano": 10,
        "inicio": (0, 0),
        "fin": (9, 9),
        "algoritmo": "A*",
        "camino_encontrado": True,
        "longitud_camino": 22,
        "costo_camino": 42,
        "nodos_explorados": 68,
        "tiempo_ms": 1.5,
        "riesgo_activo": True,
        "nota": "A* rodea la zona de riesgo, incrementando pasos pero reduciendo costo total"
    },
    {
        "escenario": "Emergencia Maxima (Lluvia + Alerta)",
        "grid_tamano": 10,
        "inicio": (0, 0),
        "fin": (9, 9),
        "algoritmo": "BFS",
        "camino_encontrado": True,
        "longitud_camino": 18,
        "costo_camino": 62,
        "nodos_explorados": 85,
        "tiempo_ms": 1.8,
        "riesgo_activo": True,
        "nota": "BFS toma camino corto pero cruza zona de riesgo, acumula penalizacion"
    }
]

# 6. DATOS PARA GRAFICOS COMPARATIVOS

datos_comparacion_algoritmos = {
    "caso_riesgo_bajo": {
        "escenario": "Riesgo Bajo (P=0.05)",
        "A*": {"nodos_explorados": 45, "costo_camino": 18, "longitud_pasos": 18},
        "BFS": {"nodos_explorados": 52, "costo_camino": 18, "longitud_pasos": 18}
    },
    "caso_riesgo_alto": {
        "escenario": "Riesgo Alto (P=0.95)",
        "A*": {"nodos_explorados": 68, "costo_camino": 42, "longitud_pasos": 22},
        "BFS": {"nodos_explorados": 85, "costo_camino": 62, "longitud_pasos": 18}
    }
}

# 7. MAPA EJEMPLO VISUAL (Matriz 10x10)

# Leyenda: 0=libre, 1=obstaculo, 2=inicio, 3=destino, 4=zona_bayesiana
mapa_ejemplo = [
    [2, 0, 0, 0, 0, 4, 4, 0, 0, 0],  # Fila 0
    [0, 0, 0, 0, 0, 4, 4, 0, 0, 0],  # Fila 1
    [0, 0, 1, 1, 0, 4, 4, 0, 0, 0],  # Fila 2
    [0, 0, 0, 1, 0, 4, 4, 0, 0, 0],  # Fila 3
    [0, 0, 0, 1, 0, 4, 4, 0, 0, 0],  # Fila 4
    [0, 0, 0, 0, 0, 4, 4, 1, 0, 0],  # Fila 5
    [0, 0, 0, 0, 0, 4, 4, 1, 0, 0],  # Fila 6
    [0, 0, 0, 0, 0, 4, 4, 1, 0, 0],  # Fila 7
    [0, 0, 1, 0, 0, 4, 4, 0, 0, 0],  # Fila 8
    [0, 0, 0, 0, 0, 4, 4, 0, 0, 3],  # Fila 9
]

# 8. FUNCION PARA MOSTRAR DATOS EN PANTALLA

def mostrar_datos_sistema():
    """
    Retorna un diccionario con toda la data formateada para presentar.
    """
    return {
        "titulo": "SafeRoute AI - Datos de Entrada y Salida",
        "entradas": {
            "variables_ambientales": tabla_probabilidad_condicional,
            "configuraciones_grid": configuraciones_grid,
            "escenarios_prueba": escenarios_ambientales
        },
        "procesamiento": {
            "algoritmos": ["A* (A-Estrella) - Busqueda Informada", "BFS - Busqueda No Informada"],
            "funcion_evaluacion": "f(n) = g(n) + h(n)",
            "heuristica": "Distancia Manhattan",
            "penalizacion_riesgo": "+20 coste al cruzar zona bayesiana"
        },
        "salidas": {
            "resultados_ejemplo": resultados_esperados,
            "comparacion_algoritmos": datos_comparacion_algoritmos
        }
    }


if __name__ == "__main__":
    print("=" * 60)
    print("SafeRoute AI - Datos de Prueba")
    print("=" * 60)
    
    print("\n1. ESCENARIOS AMBIENTALES:")
    for esc in escenarios_ambientales:
        print(f"   - {esc['nombre']}: P(Bloqueo) = {esc['probabilidad_bloqueo_esperada']}")
    
    print("\n2. TABLA DE PROBABILIDAD CONDICIONAL:")
    for fila in tabla_probabilidad_condicional["datos"]:
        print(f"   {fila[0]} + {fila[1]} = {fila[2]}")
    
    print("\n3. RESULTADOS ESPERADOS:")
    for res in resultados_esperados:
        print(f"   {res['escenario']} - {res['algoritmo']}: Costo={res['costo_camino']}, Nodos={res['nodos_explorados']}")
    
    print("\n4. MAPA EJEMPLO (10x10):")
    for fila in mapa_ejemplo:
        print("   ", fila)
