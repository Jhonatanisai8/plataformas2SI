# -*- coding: utf-8 -*-
"""
SafeRoute AI: Módulo de Algoritmos de Búsqueda
Sistemas Inteligentes

Este módulo contiene la implementación de los algoritmos de búsqueda:
1. Búsqueda A* (Búsqueda Informada con heurística de Manhattan).
2. Búsqueda BFS (Búsqueda No Informada / en anchura).
"""

import heapq
from collections import deque

def heuristica_manhattan(nodo, destino):
    """
    Calcula la distancia de Manhattan entre dos celdas (nodos).
    """
    return abs(nodo[0] - destino[0]) + abs(nodo[1] - destino[1])

def busqueda_a_estrella(tamano_cuadricula, obstaculos, inicio, fin, zonas_bayesianas, costo_riesgo_activo):
    """
    Implementa el Algoritmo A* para encontrar la ruta óptima.
    Función de evaluación: f(n) = g(n) + h(n)
    
    Parámetros:
    - tamano_cuadricula (int): Dimensión N de la cuadrícula NxN.
    - obstaculos (set): Conjunto de tuplas (fila, columna) que representan celdas bloqueadas.
    - inicio (tuple): Coordenada de inicio (fila, columna).
    - fin (tuple): Coordenada de destino (fila, columna).
    - zonas_bayesianas (set): Celdas en la zona de incertidumbre (corredor central).
    - costo_riesgo_activo (bool): True si el riesgo inferido por la red bayesiana es alto (> 0.50).
    
    Retorna:
    - tuple: (camino, total_nodos_explorados, costo_camino, nodos_explorados_set)
    """
    # Cola de prioridad para A*: (f_score, g_score, nodo_actual, camino)
    cola_prioridad = []
    
    costo_g_inicio = 0
    costo_h_inicio = heuristica_manhattan(inicio, fin)
    heapq.heappush(cola_prioridad, (costo_g_inicio + costo_h_inicio, costo_g_inicio, inicio, [inicio]))
    
    explorados = set()
    costos_g = {inicio: 0}
    
    while cola_prioridad:
        f, g, actual, camino = heapq.heappop(cola_prioridad)
        
        if actual in explorados:
            continue
        explorados.add(actual)
        
        if actual == fin:
            return camino, len(explorados), g, explorados
            
        fila, col = actual
        # 4 movimientos cardinales: arriba, abajo, izquierda, derecha
        for d_fila, d_col in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            n_fila, n_col = fila + d_fila, col + d_col
            vecino = (n_fila, n_col)
            
            # Verificar límites y que no sea un obstáculo
            if 0 <= n_fila < tamano_cuadricula and 0 <= n_col < tamano_cuadricula and vecino not in obstaculos:
                # Calcular el costo de este paso
                costo_paso = 1
                if vecino in zonas_bayesianas and costo_riesgo_activo:
                    costo_paso = 21  # 1 base + 20 de penalización por riesgo
                
                nuevo_g = g + costo_paso
                
                if vecino not in costos_g or nuevo_g < costos_g[vecino]:
                    costos_g[vecino] = nuevo_g
                    nuevo_f = nuevo_g + heuristica_manhattan(vecino, fin)
                    heapq.heappush(cola_prioridad, (nuevo_f, nuevo_g, vecino, camino + [vecino]))
                    
    return None, len(explorados), float('inf'), explorados


def busqueda_bfs(tamano_cuadricula, obstaculos, inicio, fin, zonas_bayesianas, costo_riesgo_activo):
    """
    Implementa Búsqueda en Anchura (BFS), una búsqueda no informada (ciega).
    Expande nodos nivel por nivel usando una cola FIFO.
    
    Parámetros:
    - tamano_cuadricula (int): Dimensión N de la cuadrícula NxN.
    - obstaculos (set): Conjunto de tuplas (fila, columna) que representan celdas bloqueadas.
    - inicio (tuple): Coordenada de inicio (fila, columna).
    - fin (tuple): Coordenada de destino (fila, columna).
    - zonas_bayesianas (set): Celdas en la zona de incertidumbre (corredor central).
    - costo_riesgo_activo (bool): True si el riesgo inferido por la red bayesiana es alto (> 0.50).
    
    Retorna:
    - tuple: (camino, total_nodos_explorados, costo_camino, nodos_explorados_set)
    """
    # Cola FIFO: (nodo_actual, camino, costo_g)
    cola = deque([(inicio, [inicio], 0)])
    explorados = set()
    costos_g = {inicio: 0}
    
    while cola:
        actual, camino, g = cola.popleft()
        
        if actual in explorados:
            continue
        explorados.add(actual)
        
        if actual == fin:
            return camino, len(explorados), g, explorados
            
        fila, col = actual
        # 4 movimientos cardinales: arriba, abajo, izquierda, derecha
        for d_fila, d_col in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            n_fila, n_col = fila + d_fila, col + d_col
            vecino = (n_fila, n_col)
            
            # Verificar límites y que no sea un obstáculo
            if 0 <= n_fila < tamano_cuadricula and 0 <= n_col < tamano_cuadricula and vecino not in obstaculos:
                # Calcular el costo de este paso
                costo_paso = 1
                if vecino in zonas_bayesianas and costo_riesgo_activo:
                    costo_paso = 21  # 1 base + 20 de penalización por riesgo
                
                nuevo_g = g + costo_paso
                
                if vecino not in costos_g:
                    costos_g[vecino] = nuevo_g
                    cola.append((vecino, camino + [vecino], nuevo_g))
                    
    return None, len(explorados), float('inf'), explorados
