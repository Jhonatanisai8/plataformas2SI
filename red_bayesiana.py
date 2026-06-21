# -*- coding: utf-8 -*-
"""
SafeRoute AI: Módulo de Red Bayesiana
Sistemas Inteligentes

Este módulo contiene la lógica para la inferencia probabilística exacta
de bloqueo de calles basada en el Clima (C) y Reportes de Emergencia (R).
"""

def calcular_probabilidad_bloqueo(clima: str, reporte: str) -> float:
    """
    Calcula P(Bloqueo = True | Clima, Reporte) según la Tabla de Probabilidad Condicional (TPC).
    
    Parámetros:
    - clima (str): Estado actual del Clima ("Despejado" o "Lluvia Fuerte")
    - reporte (str): Estado del Reporte de Tránsito ("Sin Reporte" o "Alerta Activa")
    
    Retorna:
    - float: Probabilidad calculada entre 0.0 y 1.0.
    """
    if clima == "Lluvia Fuerte" and reporte == "Alerta Activa":
        return 0.95
    elif clima == "Lluvia Fuerte" and reporte == "Sin Reporte":
        return 0.70
    elif clima == "Despejado" and reporte == "Alerta Activa":
        return 0.40
    elif clima == "Despejado" and reporte == "Sin Reporte":
        return 0.05
    return 0.05
