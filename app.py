# -*- coding: utf-8 -*-
"""
SafeRoute AI: Simulador de Evacuación Urbana Inteligente
Sistemas Inteligentes - Proyecto del Curso

Este archivo implementa la interfaz de usuario web con Streamlit.
Importa la lógica del simulador:
1. Red Bayesiana para inferencia ambiental (de red_bayesiana.py).
2. Algoritmos de búsqueda A* y BFS (de algoritmos_busqueda.py).
"""

import streamlit as st
import numpy as np
import pandas as pd
import time
import random
from red_bayesiana import calcular_probabilidad_bloqueo
from algoritmos_busqueda import busqueda_a_estrella, busqueda_bfs
from data import (
    escenarios_ambientales, tabla_probabilidad_condicional,
    configuraciones_grid, generar_zonas_bayesianas_ejemplo,
    resultados_esperados, datos_comparacion_algoritmos,
    mapa_ejemplo
)

# ==========================================
# 1. CONFIGURACIÓN E INTERFAZ DE STREAMLIT
# ==========================================

# Configuración de página con tema premium oscuro
st.set_page_config(
    page_title="SafeRoute AI - Simulador de Evacuación",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inyección de estilos CSS premium
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Space+Grotesk:wght@400;600&display=swap');
    
    /* Configuración de Fuentes generales */
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    h1, h2, h3 {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        background: linear-gradient(45deg, #00f2fe, #4facfe, #00ff87);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    /* Efecto Glassmorphism en contenedores */
    .glass-card {
        background: rgba(17, 24, 39, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        backdrop-filter: blur(8px);
        margin-bottom: 20px;
    }
    
    .sidebar-card {
        background: rgba(31, 41, 55, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 15px;
    }
    
    /* Tarjetas de Métricas */
    .metric-container {
        display: flex;
        justify-content: space-between;
        gap: 15px;
        margin-bottom: 15px;
    }
    
    .metric-card {
        flex: 1;
        background: rgba(30, 41, 59, 0.8);
        border: 1px solid rgba(59, 130, 246, 0.2);
        border-radius: 12px;
        padding: 15px;
        text-align: center;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.15);
    }
    
    .metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #60a5fa;
        font-family: 'Space Grotesk', sans-serif;
    }
    
    .metric-label {
        font-size: 0.85rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 5px;
    }
    
    /* Estilos del Grid de la Simulación */
    .grid-container {
        display: grid;
        gap: 5px;
        background: rgba(15, 23, 42, 0.85);
        padding: 15px;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        max-width: 550px;
        margin: 0 auto;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
    }
    
    .grid-cell {
        aspect-ratio: 1;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.1rem;
        border-radius: 6px;
        transition: all 0.2s ease;
        position: relative;
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    .grid-cell:hover {
        transform: scale(1.08);
        z-index: 10;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.4);
    }
    
    /* Clases de Celda Especiales */
    .cell-start {
        background: linear-gradient(135deg, #059669 0%, #10b981 100%) !important;
        border: 1px solid #34d399 !important;
        box-shadow: 0 0 15px rgba(16, 185, 129, 0.5);
        color: white;
    }
    
    .cell-end {
        background: linear-gradient(135deg, #dc2626 0%, #ef4444 100%) !important;
        border: 1px solid #f87171 !important;
        box-shadow: 0 0 15px rgba(239, 68, 68, 0.5);
        color: white;
    }
    
    .cell-obstacle {
        background: #1e293b !important;
        border: 1px solid #334155 !important;
        color: #64748b;
    }
    
    .cell-bayesian-inactive {
        background: rgba(245, 158, 11, 0.08) !important;
        border: 1px dashed rgba(245, 158, 11, 0.4) !important;
    }
    
    .cell-bayesian-active {
        background: rgba(239, 68, 68, 0.15) !important;
        border: 2px solid rgba(239, 68, 68, 0.6) !important;
        box-shadow: inset 0 0 8px rgba(239, 68, 68, 0.3);
    }
    
    .cell-path {
        background: linear-gradient(135deg, #2563eb 0%, #3b82f6 100%) !important;
        border: 1px solid #60a5fa !important;
        box-shadow: 0 0 12px rgba(59, 130, 246, 0.6);
        color: white;
        z-index: 2;
    }
    
    .cell-explored {
        background: rgba(139, 92, 246, 0.08) !important;
        border: 1px dotted rgba(139, 92, 246, 0.4) !important;
    }
    
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. INICIALIZACIÓN DEL ESTADO DE SESIÓN (ESPAÑOL)
# ==========================================

# Variables persistentes
if "tamano_cuadricula" not in st.session_state:
    st.session_state.tamano_cuadricula = 10

if "pos_inicio" not in st.session_state:
    st.session_state.pos_inicio = (0, 0)

if "pos_fin" not in st.session_state:
    st.session_state.pos_fin = (st.session_state.tamano_cuadricula - 1, st.session_state.tamano_cuadricula - 1)

if "obstaculos" not in st.session_state:
    # Generar algunos obstáculos iniciales por defecto
    st.session_state.obstaculos = {(2, 2), (2, 3), (3, 3), (4, 3), (5, 7), (6, 7), (7, 7), (8, 2)}

# Asegurar límites si el tamaño de la cuadrícula cambia
def corregir_limites():
    tamano = st.session_state.tamano_cuadricula
    st.session_state.pos_inicio = (
        min(st.session_state.pos_inicio[0], tamano - 1),
        min(st.session_state.pos_inicio[1], tamano - 1)
    )
    st.session_state.pos_fin = (
        min(st.session_state.pos_fin[0], tamano - 1),
        min(st.session_state.pos_fin[1], tamano - 1)
    )
    # Filtrar obstáculos que queden fuera del nuevo tamaño
    st.session_state.obstaculos = {
        (f, c) for (f, c) in st.session_state.obstaculos if f < tamano and c < tamano
    }

# ==========================================
# 3. CONFIGURACIÓN DEL ENTORNO EN BARRA LATERAL
# ==========================================

st.sidebar.markdown("<h2 style='text-align: center; margin-bottom: 20px;'>SafeRoute AI</h2>", unsafe_allow_html=True)

# Tarjeta de Configuración
st.sidebar.markdown("<div class='sidebar-card'>", unsafe_allow_html=True)
st.sidebar.subheader("⚙️ Configuración del Grid")

# Configurar tamaño de la cuadrícula
deslizador_tamano = st.sidebar.slider(
    "Tamaño de Cuadrícula (NxN):", 
    min_value=5, 
    max_value=15, 
    value=st.session_state.tamano_cuadricula, 
    key="deslizador_tamano_input"
)
if deslizador_tamano != st.session_state.tamano_cuadricula:
    st.session_state.tamano_cuadricula = deslizador_tamano
    corregir_limites()

# Configurar posiciones de Inicio y Fin
col_inicio_f, col_inicio_c = st.sidebar.columns(2)
fila_inicio = col_inicio_f.selectbox("Inicio Fila (X):", list(range(st.session_state.tamano_cuadricula)), index=st.session_state.pos_inicio[0])
col_inicio = col_inicio_c.selectbox("Inicio Col (Y):", list(range(st.session_state.tamano_cuadricula)), index=st.session_state.pos_inicio[1])
st.session_state.pos_inicio = (fila_inicio, col_inicio)

col_fin_f, col_fin_c = st.sidebar.columns(2)
fila_fin = col_fin_f.selectbox("Destino Fila (X):", list(range(st.session_state.tamano_cuadricula)), index=st.session_state.pos_fin[0])
col_fin = col_fin_c.selectbox("Destino Col (Y):", list(range(st.session_state.tamano_cuadricula)), index=st.session_state.pos_fin[1])
st.session_state.pos_fin = (fila_fin, col_fin)

# Validar que inicio y fin no sean iguales
if st.session_state.pos_inicio == st.session_state.pos_fin:
    st.sidebar.error("⚠️ El punto de Inicio y Fin no pueden coincidir.")

# Configurar obstáculos aleatorios
densidad_obstaculos = st.sidebar.slider(
    "Densidad de Obstáculos:",
    min_value=0.0,
    max_value=0.4,
    value=0.20,
    step=0.05
)

# Botón para generar obstáculos aleatorios
if st.sidebar.button("🚧 Generar Obstáculos"):
    import random
    tamano = st.session_state.tamano_cuadricula
    celdas_posibles = [(f, c) for f in range(tamano) for c in range(tamano) 
                      if (f, c) != st.session_state.pos_inicio and (f, c) != st.session_state.pos_fin]
    cant_a_seleccionar = int(len(celdas_posibles) * densidad_obstaculos)
    seleccionadas = random.sample(celdas_posibles, min(cant_a_seleccionar, len(celdas_posibles)))
    st.session_state.obstaculos = set(seleccionadas)
    st.rerun()

# Alternar obstáculo manualmente
st.sidebar.markdown("---")
st.sidebar.write("✏️ **Editor Manual de Obstáculos**")
col_edit_f, col_edit_c = st.sidebar.columns(2)
edit_f = col_edit_f.selectbox("Fila:", list(range(st.session_state.tamano_cuadricula)), key="edit_f")
edit_c = col_edit_c.selectbox("Columna:", list(range(st.session_state.tamano_cuadricula)), key="edit_c")

if st.sidebar.button("Toggle Obstáculo"):
    objetivo = (edit_f, edit_c)
    if objetivo != st.session_state.pos_inicio and objetivo != st.session_state.pos_fin:
        if objetivo in st.session_state.obstaculos:
            st.session_state.obstaculos.remove(objetivo)
        else:
            st.session_state.obstaculos.add(objetivo)
        st.rerun()
    else:
        st.sidebar.warning("No puedes colocar un obstáculo en Inicio/Fin.")

st.sidebar.markdown("</div>", unsafe_allow_html=True)

# Configuración de variables Bayesianas
st.sidebar.markdown("<div class='sidebar-card'>", unsafe_allow_html=True)
st.sidebar.subheader("⛈️ Variables Ambientales")
clima_seleccionado = st.sidebar.selectbox("Clima (C):", ["Despejado", "Lluvia Fuerte"])
reporte_seleccionado = st.sidebar.selectbox("Reporte de Tránsito (R):", ["Sin Reporte", "Alerta Activa"])
st.sidebar.markdown("</div>", unsafe_allow_html=True)

# Configuración de visualización y algoritmo
st.sidebar.markdown("<div class='sidebar-card'>", unsafe_allow_html=True)
st.sidebar.subheader("🔍 Algoritmo de Búsqueda")
algoritmo_seleccionado = st.sidebar.radio("Algoritmo para mapa:", ["A* (A-Estrella)", "BFS"])
mostrar_explorados = st.sidebar.checkbox("Visualizar Nodos Explorados", value=True)
st.sidebar.markdown("</div>", unsafe_allow_html=True)


# ==========================================
# 4. PROCESAMIENTO Y CÁLCULOS (LÓGICA IMPORTADA)
# ==========================================

# Inferencia Bayesiana
prob_bloqueo = calcular_probabilidad_bloqueo(clima_seleccionado, reporte_seleccionado)
riesgo_activo = prob_bloqueo > 0.50

# Definir Zonas Bayesianas (Zonas de Incertidumbre)
# Creamos un corredor vertical en la columna del medio para simular la avenida principal
def generar_zonas_bayesianas(tamano):
    zonas = set()
    medio = tamano // 2
    for f in range(tamano):
        # Evitar tapar completamente el inicio/fin si están ahí
        if (f, medio) != st.session_state.pos_inicio and (f, medio) != st.session_state.pos_fin:
            zonas.add((f, medio))
        if medio - 1 >= 0 and (f, medio - 1) != st.session_state.pos_inicio and (f, medio - 1) != st.session_state.pos_fin:
            zonas.add((f, medio - 1))
    return zonas

zonas_bayesianas = generar_zonas_bayesianas(st.session_state.tamano_cuadricula)

# Ejecutar ambos algoritmos para hacer la comparación
t0 = time.perf_counter()
camino_a, nodos_a, costo_a, explorados_a = busqueda_a_estrella(
    st.session_state.tamano_cuadricula, st.session_state.obstaculos, 
    st.session_state.pos_inicio, st.session_state.pos_fin, 
    zonas_bayesianas, riesgo_activo
)
t_a = (time.perf_counter() - t0) * 1000  # ms

t0 = time.perf_counter()
camino_bfs, nodos_bfs, costo_bfs, explorados_bfs = busqueda_bfs(
    st.session_state.tamano_cuadricula, st.session_state.obstaculos, 
    st.session_state.pos_inicio, st.session_state.pos_fin, 
    zonas_bayesianas, riesgo_activo
)
t_bfs = (time.perf_counter() - t0) * 1000  # ms

# Seleccionar el resultado para pintar según la selección del usuario
if algoritmo_seleccionado == "A* (A-Estrella)":
    camino_activo = camino_a
    explorados_activo = explorados_a
    nodos_activo = nodos_a
    costo_activo = costo_a
    tiempo_activo = t_a
else:
    camino_activo = camino_bfs
    explorados_activo = explorados_bfs
    nodos_activo = nodos_bfs
    costo_activo = costo_bfs
    tiempo_activo = t_bfs


# ==========================================
# 5. PANTALLA PRINCIPAL
# ==========================================

# Título Principal
st.markdown("<h1>🧭 SafeRoute AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='font-size: 1.15rem; color: #94a3b8; margin-top: -15px;'>Simulador de Evacuación Urbana Inteligente basado en Agentes de Utilidad y Razonamiento Probabilístico</p>", unsafe_allow_html=True)

# Layout de dos columnas principales
col_izquierda, col_derecha = st.columns([7, 5])

with col_izquierda:
    # Sección del Mapa
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("🗺️ Mapa Urbano de Simulación")
    
    # Leyenda explicativa en Streamlit
    col_l1, col_l2, col_l3, col_l4, col_l5 = st.columns(5)
    col_l1.markdown("🤖 **Inicio**")
    col_l2.markdown("🏠 **Destino**")
    col_l3.markdown("🚧 **Obstáculo**")
    if riesgo_activo:
        col_l4.markdown("🚨 **Riesgo Alto (Bloqueo)**")
    else:
        col_l4.markdown("⚠️ **Riesgo Bajo**")
    col_l5.markdown("🔵 **Camino Óptimo**")

    # Renderizado del Grid en HTML/CSS
    grid_html = f"<div class='grid-container' style='grid-template-columns: repeat({st.session_state.tamano_cuadricula}, 1fr);'>"
    
    for f in range(st.session_state.tamano_cuadricula):
        for c in range(st.session_state.tamano_cuadricula):
            celda = (f, c)
            celda_clases = ["grid-cell"]
            contenido_celda = ""
            
            # Asignar clases y contenido según el estado de la celda
            if celda == st.session_state.pos_inicio:
                celda_clases.append("cell-start")
                contenido_celda = "🤖"
            elif celda == st.session_state.pos_fin:
                celda_clases.append("cell-end")
                contenido_celda = "🏠"
            elif celda in st.session_state.obstaculos:
                celda_clases.append("cell-obstacle")
                contenido_celda = "🚧"
            elif camino_activo and celda in camino_activo:
                celda_clases.append("cell-path")
                # Flechas direccionales si no es inicio ni fin
                if celda != st.session_state.pos_inicio and celda != st.session_state.pos_fin:
                    idx = camino_activo.index(celda)
                    siguiente_celda = camino_activo[idx + 1]
                    # Determinar dirección
                    df = siguiente_celda[0] - celda[0]
                    dc = siguiente_celda[1] - celda[1]
                    if df == -1: contenido_celda = "↑"
                    elif df == 1: contenido_celda = "↓"
                    elif dc == -1: contenido_celda = "←"
                    elif dc == 1: contenido_celda = "→"
            elif celda in zonas_bayesianas:
                if riesgo_activo:
                    celda_clases.append("cell-bayesian-active")
                    contenido_celda = "🚨"
                else:
                    celda_clases.append("cell-bayesian-inactive")
                    contenido_celda = "⚠️"
            elif mostrar_explorados and celda in explorados_activo:
                celda_clases.append("cell-explored")
                contenido_celda = "•"
                
            clase_str = " ".join(celda_clases)
            grid_html += f"<div class='{clase_str}' title='Celda ({f}, {c})'>{contenido_celda}</div>"
            
    grid_html += "</div>"
    st.markdown(grid_html, unsafe_allow_html=True)
    
    # Mensaje en caso de bloqueo completo
    if camino_activo is None:
        st.error("🚨 **Ruta Obstruida:** No existe ningún camino transitable entre el Inicio y el Destino. Cambia los obstáculos o reduce el riesgo de la zona bayesiana.")
    else:
        st.success(f"✔️ Ruta calculada con éxito usando **{algoritmo_seleccionado}**.")
        
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Estructura del Agente (PEAS)
    with st.expander("📖 Sustentación Teórica: Estructura del Agente (PEAS) y Algoritmos", expanded=False):
        st.markdown(r"""
        ### ESTRUCTURA PEAS DEL AGENTE EVACUADOR
        *   **Medida de Rendimiento (P):** El agente busca minimizar el coste del viaje. Cruzar una calle libre tiene un coste de $1$. Cruzar la avenida de incertidumbre tiene un coste de $1$ si no hay riesgo de bloqueo, pero de $21$ ($1$ base $+20$ penalización) si la Red Bayesiana infiere un alto riesgo ($P > 0.50$).
        *   **Entorno (E):** Cuadrícula de $NxN$ donde las celdas representan secciones de calles. Hay obstáculos fijos e intransitables (🚧) y un corredor central sometido a incertidumbre probabilística debido al clima y reportes.
        *   **Actuadores (A):** Motores o dirección física del agente para desplazarse hacia celdas vecinas (Arriba, Abajo, Izquierda, Derecha).
        *   **Sensores (S):** El agente percibe su posición actual mediante un sistema de posicionamiento (GPS), el mapa de distribución de obstáculos y los estados de los nodos sensores ambientales: Clima (C) y Reportes de Tránsito (R).
        
        ### DIFERENCIA METODOLÓGICA ENTRE ALGORITMOS
        *   **A\* (A-Estrella):** Es un método de búsqueda **informada**. Utiliza la función $f(n) = g(n) + h(n)$ para priorizar la exploración. La heurística $h(n)$ (Distancia Manhattan) estima de forma optimista la distancia restante, mientras que $g(n)$ rastrea el costo exacto del camino recorrido. Esto permite al agente esquivar proactivamente la zona de riesgo cuando $P(Bloqueo) > 0.50$, porque el costo de cruzarla (+20) supera el costo geométrico de rodearla.
        *   **BFS (Breadth-First Search):** Es un método de búsqueda **no informada**. Expande sistemáticamente todos los nodos en orden de distancia en pasos (nivel por nivel). Encuentra el camino con menor cantidad de celdas (menor número de pasos), pero ignora los costos ponderados por riesgo ambiental. Por lo tanto, BFS a menudo obligará al agente a cruzar la zona de alto peligro, acumulando una alta penalidad de costo y reduciendo la utilidad del agente.
        """)

with col_derecha:
    # Sección Bayesiana
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("⛈️ Inferencia en Red Bayesiana")
    
    # Renderizar el SVG interactivo de la Red Bayesiana
    # Colores dinámicos basados en la selección
    color_c = "#3b82f6" if clima_seleccionado == "Lluvia Fuerte" else "#94a3b8"
    color_r = "#f97316" if reporte_seleccionado == "Alerta Activa" else "#94a3b8"
    color_b = "#ef4444" if riesgo_activo else "#10b981"
    
    svg_net = f"""
    <div style="text-align: center; margin: 15px 0;">
        <svg width="100%" height="180" viewBox="0 0 300 180" style="max-width: 350px; margin: 0 auto; display: block;">
            <!-- Defs para sombras y marcadores -->
            <defs>
                <marker id="arrow" viewBox="0 0 10 10" refX="28" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                    <path d="M 0 0 L 10 5 L 0 10 z" fill="#94a3b8"/>
                </marker>
                <filter id="glow-c" x="-20%" y="-20%" width="140%" height="140%">
                    <feGaussianBlur stdDeviation="4" result="blur" />
                    <feComposite in="SourceGraphic" in2="blur" operator="over" />
                </filter>
            </defs>
            
            <!-- Nodo Clima -->
            <circle cx="70" cy="50" r="25" fill="#1e293b" stroke="{color_c}" stroke-width="3" style="filter: {'url(#glow-c)' if clima_seleccionado == 'Lluvia Fuerte' else 'none'};" />
            <text x="70" y="45" fill="#f8fafc" font-size="10" font-weight="bold" text-anchor="middle">Clima (C)</text>
            <text x="70" y="58" fill="#94a3b8" font-size="8" text-anchor="middle">{clima_seleccionado}</text>
            
            <!-- Nodo Reporte -->
            <circle cx="230" cy="50" r="25" fill="#1e293b" stroke="{color_r}" stroke-width="3" style="filter: {'url(#glow-c)' if reporte_seleccionado == 'Alerta Activa' else 'none'};" />
            <text x="230" y="45" fill="#f8fafc" font-size="10" font-weight="bold" text-anchor="middle">Reporte (R)</text>
            <text x="230" y="58" fill="#94a3b8" font-size="8" text-anchor="middle">{"Alerta" if reporte_seleccionado == "Alerta Activa" else "Sin Alerta"}</text>
            
            <!-- Nodo Bloqueo (Inferencia) -->
            <circle cx="150" cy="135" r="28" fill="#1e293b" stroke="{color_b}" stroke-width="4" style="filter: url(#glow-c);" />
            <text x="150" y="130" fill="#f8fafc" font-size="10" font-weight="bold" text-anchor="middle">Bloqueo (B)</text>
            <text x="150" y="143" fill="#f8fafc" font-size="9" font-weight="bold" text-anchor="middle">{int(prob_bloqueo * 100)}%</text>
            
            <!-- Flechas de Dependencia -->
            <line x1="70" y1="50" x2="150" y2="135" stroke="#64748b" stroke-width="2" marker-end="url(#arrow)" />
            <line x1="230" y1="50" x2="150" y2="135" stroke="#64748b" stroke-width="2" marker-end="url(#arrow)" />
        </svg>
    </div>
    """
    st.markdown(svg_net, unsafe_allow_html=True)
    
    # Explicación de la Inferencia Bayesiana
    st.markdown("<p style='text-align: center; font-size: 0.95rem; color: #cbd5e1;'><b>Inferencia de Bloqueo:</b></p>", unsafe_allow_html=True)
    if riesgo_activo:
        st.markdown(f"""
        <div style="background: rgba(239, 68, 68, 0.15); border: 1px solid rgba(239, 68, 68, 0.4); border-radius: 8px; padding: 12px; text-align: center; color: #fca5a5; font-size: 0.9rem;">
            🔴 <b>RIESGO ALTO CALCULADO (P = {prob_bloqueo:.2f})</b><br/>
            Las zonas de advertencia (corredor central) se consideran activamente <b>bloqueadas</b>. Costo por paso en la zona = <b>21</b> (Penalidad de +20 aplicada).
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style="background: rgba(16, 185, 129, 0.15); border: 1px solid rgba(16, 185, 129, 0.4); border-radius: 8px; padding: 12px; text-align: center; color: #6ee7b7; font-size: 0.9rem;">
            🟢 <b>RIESGO BAJO CALCULADO (P = {prob_bloqueo:.2f})</b><br/>
            Las calles de la zona central están transitables. Costo por paso en la zona = <b>1</b> (Costo estándar).
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Sección de Métricas Comparativas
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    st.subheader("📊 Comparación de Métricas en Tiempo Real")
    
    # Renderizar tarjetas de métricas del algoritmo seleccionado
    st.markdown(f"""
    <div class='metric-container'>
        <div class='metric-card'>
            <div class='metric-value'>{nodos_activo}</div>
            <div class='metric-label'>Nodos Explorados</div>
        </div>
        <div class='metric-card'>
            <div class='metric-value'>{costo_activo if camino_activo is not None else 'N/A'}</div>
            <div class='metric-label'>Costo del Camino</div>
        </div>
        <div class='metric-card'>
            <div class='metric-value'>{tiempo_activo:.2f} ms</div>
            <div class='metric-label'>Tiempo Ej.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Crear un DataFrame para comparar ambos algoritmos numéricamente
    datos_metricas = {
        "Métrica": ["Nodos Explorados", "Longitud del Camino (Pasos)", "Costo del Camino (Ponderado)", "Tiempo de Ejecución (ms)"],
        "Algoritmo A*": [
            nodos_a, 
            len(camino_a) if camino_a else "N/A", 
            costo_a if camino_a else "N/A", 
            round(t_a, 3)
        ],
        "Algoritmo BFS": [
            nodos_bfs, 
            len(camino_bfs) if camino_bfs else "N/A", 
            costo_bfs if camino_bfs else "N/A", 
            round(t_bfs, 3)
        ]
    }
    df_metricas = pd.DataFrame(datos_metricas)
    
    st.table(df_metricas.set_index("Métrica"))
    
    # Gráficos comparativos
    if camino_a and camino_bfs:
        st.markdown("<p style='font-size: 0.9rem; color: #94a3b8; margin-top: 15px;'><b>Comparación Visual de Eficiencia (Nodos Explorados)</b></p>", unsafe_allow_html=True)
        datos_grafico = pd.DataFrame({
            "Algoritmo": ["A* (Búsqueda Informada)", "BFS (Búsqueda No Informada)"],
            "Nodos Explorados": [nodos_a, nodos_bfs]
        })
        st.bar_chart(datos_grafico.set_index("Algoritmo"))
        
        st.markdown("<p style='font-size: 0.9rem; color: #94a3b8;'><b>Comparación de Costo de Camino Acumulado</b></p>", unsafe_allow_html=True)
        datos_grafico_costo = pd.DataFrame({
            "Algoritmo": ["A* (Evita Riesgos)", "BFS (Ignora Riesgos)"],
            "Costo": [costo_a, costo_bfs]
        })
        st.bar_chart(datos_grafico_costo.set_index("Algoritmo"))
        
    st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# 6. SECCION DE DATOS DE ENTRADA/SALIDA (SUSTENTO)
# ==========================================

st.markdown("---")
st.markdown("<h1 style='text-align: center;'>Datos de Entrada y Salida del Sistema</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94a3b8;'>Informacion documentada para sustentacion academica</p>", unsafe_allow_html=True)

tab_carga, tab_entradas, tab_cpt, tab_escenarios, tab_salidas, tab_mapa = st.tabs([
    "Carga de Excel", "Datos de Entrada", "Tabla CPT", "Escenarios de Prueba", "Salidas Esperadas", "Mapa Ejemplo"
])

with tab_carga:
    st.subheader("Cargar Archivo Excel con Escenarios")
    st.markdown("**Formato esperado:** Clima, Reporte_Transito, Tamano_Grid, Inicio_Fila, Inicio_Col, Destino_Fila, Destino_Col")
    
    archivo_cargado = st.file_uploader(
        "Selecciona un archivo Excel (.xlsx)",
        type=["xlsx"],
        key="uploader_excel"
    )
    
    if archivo_cargado is not None:
        try:
            df_carga = pd.read_excel(archivo_cargado)
            st.success(f"Archivo cargado correctamente: {len(df_carga)} registros")
            st.dataframe(df_carga, use_container_width=True)
            
            if st.button("Procesar Escenarios del Excel"):
                st.markdown("---")
                st.subheader("Resultados del Procesamiento")
                
                resultados = []
                for idx, row in df_carga.iterrows():
                    clima = row.get("Clima", "Despejado")
                    reporte = row.get("Reporte_Transito", "Sin Reporte")
                    tamano = int(row.get("Tamano_Grid", 10))
                    inicio = (int(row.get("Inicio_Fila", 0)), int(row.get("Inicio_Col", 0)))
                    fin = (int(row.get("Destino_Fila", tamano-1)), int(row.get("Destino_Col", tamano-1)))
                    
                    prob = calcular_probabilidad_bloqueo(clima, reporte)
                    riesgo = prob > 0.50
                    
                    medio = tamano // 2
                    zonas = {(f, medio) for f in range(tamano)}
                    if medio - 1 >= 0:
                        zonas.update({(f, medio - 1) for f in range(tamano)})
                    
                    cant_obs = int(row.get("Cantidad_Obstaculos", 8))
                    celdas_posibles = [(f, c) for f in range(tamano) for c in range(tamano) if (f, c) != inicio and (f, c) != fin]
                    obstaculos = set(random.sample(celdas_posibles, min(cant_obs, len(celdas_posibles))))
                    
                    camino_a, nodos_a, costo_a, _ = busqueda_a_estrella(tamano, obstaculos, inicio, fin, zonas, riesgo)
                    camino_bfs, nodos_bfs, costo_bfs, _ = busqueda_bfs(tamano, obstaculos, inicio, fin, zonas, riesgo)
                    
                    resultados.append({
                        "ID": row.get("ID", idx+1),
                        "Clima": clima,
                        "Reporte": reporte,
                        "P_Bloqueo": round(prob, 2),
                        "Riesgo": "ALTO" if riesgo else "BAJO",
                        "A_Camino": "SI" if camino_a else "NO",
                        "A_Costo": costo_a if camino_a else "N/A",
                        "A_Nodos": nodos_a,
                        "BFS_Camino": "SI" if camino_bfs else "NO",
                        "BFS_Costo": costo_bfs if camino_bfs else "N/A",
                        "BFS_Nodos": nodos_bfs
                    })
                
                df_resultados_carga = pd.DataFrame(resultados)
                st.dataframe(df_resultados_carga, use_container_width=True)
                
                st.markdown("**Resumen Estadistico:**")
                col1, col2, col3 = st.columns(3)
                col1.metric("Total Escenarios", len(resultados))
                col2.metric("Con Riesgo Alto", sum(1 for r in resultados if r["Riesgo"] == "ALTO"))
                col3.metric("Costo Promedio A*", round(df_resultados_carga["A_Costo"].apply(lambda x: x if x != "N/A" else 0).mean(), 1))
                
        except Exception as e:
            st.error(f"Error al leer el archivo: {e}")

with tab_entradas:
    st.subheader("Configuraciones del Sistema")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Variables de Entrada:**")
        st.dataframe(pd.DataFrame({
            "Variable": ["Tamano Grid", "Posicion Inicio", "Posicion Destino", 
                         "Obstaculos", "Clima (C)", "Reporte Transito (R)"],
            "Tipo": ["Entero (5-15)", "Tupla (fila, col)", "Tupla (fila, col)", 
                     "Set de tuplas", "Categorico", "Categorico"],
            "Valores": ["5x5 a 15x15", "(0,0) a (N-1,N-1)", "(0,0) a (N-1,N-1)", 
                        "Manual/Aleatorio", "Despejado / Lluvia Fuerte", "Sin Reporte / Alerta Activa"]
        }), use_container_width=True)
    
    with col2:
        st.markdown("**Configuracion Grid Actual:**")
        st.json({
            "tamano": st.session_state.tamano_cuadricula,
            "inicio": st.session_state.pos_inicio,
            "fin": st.session_state.pos_fin,
            "cantidad_obstaculos": len(st.session_state.obstaculos),
            "obstaculos_ejemplo": list(st.session_state.obstaculos)[:5]
        })

with tab_cpt:
    st.subheader("Tabla de Probabilidad Condicional (CPT)")
    st.markdown("**Red Bayesiana: P(Bloqueo | Clima, Reporte)**")
    
    df_cpt = pd.DataFrame(
        tabla_probabilidad_condicional["datos"],
        columns=tabla_probabilidad_condicional["encabezados"]
    )
    st.dataframe(df_cpt, use_container_width=True, hide_index=True)
    
    st.info("**Interpretacion:** La probabilidad de bloqueo varia segun la combinacion de clima y reporte. "
            "Si P(Bloqueo) > 0.50, se activa la penalizacion en el corredor central.")

with tab_escenarios:
    st.subheader("Escenarios de Prueba Definidos")
    
    for esc in escenarios_ambientales:
        with st.expander(f"Escenario {esc['id']}: {esc['nombre']}", expanded=False):
            col1, col2, col3 = st.columns(3)
            col1.metric("Clima", esc['clima'])
            col2.metric("Reporte", esc['reporte'])
            col3.metric("P(Bloqueo)", f"{esc['probabilidad_bloqueo_esperada']:.0%}")
            
            color = "RIESGO" if esc['riesgo_activo'] else "SEGURO"
            st.markdown(f"**Riesgo Activo:** {color}")
            st.caption(esc['descripcion'])

with tab_salidas:
    st.subheader("Resultados Esperados por Escenario")
    
    df_resultados = pd.DataFrame(resultados_esperados)
    st.dataframe(df_resultados, use_container_width=True, hide_index=True)
    
    st.markdown("**Comparacion A* vs BFS:**")
    st.json({
        "caso_riesgo_bajo": {
            "A*": datos_comparacion_algoritmos["caso_riesgo_bajo"]["A*"],
            "BFS": datos_comparacion_algoritmos["caso_riesgo_bajo"]["BFS"]
        },
        "caso_riesgo_alto": {
            "A*": datos_comparacion_algoritmos["caso_riesgo_alto"]["A*"],
            "BFS": datos_comparacion_algoritmos["caso_riesgo_alto"]["BFS"]
        }
    })

with tab_mapa:
    st.subheader("Mapa Ejemplo (Matriz 10x10)")
    st.markdown("**Leyenda:** 0=Libre, 1=Obstaculo, 2=Inicio, 3=Destino, 4=Zona Bayesiana")
    
    df_mapa = pd.DataFrame(mapa_ejemplo, index=[f"F{i}" for i in range(10)], columns=[f"C{i}" for i in range(10)])
    st.dataframe(df_mapa, use_container_width=True)
    
    st.markdown("**Zonas Bayesianas (Corredor Central):**")
    zonas = generar_zonas_bayesianas_ejemplo(st.session_state.tamano_cuadricula)
    st.write(f"Celdas de incertidumbre: {sorted(zonas)[:10]}... (total: {len(zonas)} celdas)")
