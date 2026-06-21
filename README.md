# ESPECIFICACIONES TÉCNICAS (PYTHON): SIMULADOR DE EVACUACIÓN URBANA (SafeRoute AI)

## 1. CONTEXTO Y OBJETIVO DEL PROYECTO
El objetivo es desarrollar una aplicación web interactiva en Python utilizando **Streamlit** para el curso de Sistemas Inteligentes. La aplicación simulará un entorno urbano en cuadrícula (Grid) donde un Agente Inteligente debe navegar desde un origen hasta un destino aplicando:
1. **Agentes Inteligentes:** Estructura PEAS (Agente basado en utilidad).
2. **Métodos de Búsqueda:** Algoritmo $A^*$ (A-Estrella) con heurística Manhattan vs BFS.
3. **Redes Bayesianas:** Inferencia probabilística básica para determinar si una calle está bloqueada según variables del entorno.

---

## 2. STACK Y LIBRERÍAS REQUERIDAS
- **Python 3.9+**
- **Streamlit:** Para la interfaz de usuario web y renderizado del Grid.
- **Numpy:** Para el manejo eficiente de la matriz/grid bidimensional.
- **Pandas:** Para mostrar tablas de métricas comparativas.

---

## 3. LOGICA Y ALGORITMOS CORE (A PROGRAMAR)

### A. Módulo de Búsqueda (Algoritmos)
Se deben implementar dos funciones de búsqueda en el Grid que reciban la matriz, el inicio `(x, y)` y el fin `(x, y)`:
1. **Algoritmo $A^*$:** Utiliza la función de evaluación $f(n) = g(n) + h(n)$.
   - $h(n)$ es la Distancia Manhattan: $|x_1 - x_2| + |y_1 - y_2|$.
   - Si el agente pasa por una "Zona de Incertidumbre", el costo del paso $g(n)$ aumenta drásticamente si la Red Bayesiana infiere un alto riesgo.
2. **Algoritmo BFS (Breadth-First Search):** Búsqueda no informada para comparar el rendimiento en "Nodos explorados".

### B. Módulo de Red Bayesiana (Inferencia Condicional)
Se simulará una red de 3 nodos: **Clima (C)** -> **Bloqueo (B)** <- **Reporte (R)**.
- El usuario controlará los estados observables en la barra lateral: Clima (Lluvia Fuerte / Despejado) y Reporte (Alerta Activa / Sin Reporte).
- Se aplicará la Tabla de Probabilidad Condicional (TPC) implícita en una función de inferencia exacta:
  - $P(B = \text{True} \mid \text{Lluvia\_Fuerte}, \text{Alerta\_Activa}) = 0.95$
  - $P(B = \text{True} \mid \text{Lluvia\_Fuerte}, \text{Sin\_Reporte}) = 0.70$
  - $P(B = \text{True} \mid \text{Despejado}, \text{Alerta\_Activa}) = 0.40$
  - $P(B = \text{True} \mid \text{Despejado}, \text{Sin\_Reporte}) = 0.05$

Si la probabilidad calculada es $> 0.50$, las zonas de alerta en el mapa sumarán un costo extra de $+20$ en el algoritmo $A^*$, obligando al agente a buscar rutas alternativas más seguras.

---

## 4. MODELO PAMA (PERCEPCIÓN - ACCIÓN - MEMORIA - APRENDIZAJE)

### 4.1 Definición
El **Modelo PAMA** es la arquitectura del agente inteligente que define sus capacidades fundamentales: **P**ercepción, **A**cción, **M**emoria y **A**prendizaje. Este modelo estructura cómo el agente interactúa con el entorno urbano para tomar decisiones de navegación óptimas.

### 4.2 Estructura del Modelo PAMA

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        AGENTE INTELIGENTE SafeRoute AI                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                     P: PERCEPCIÓN                               │   │
│  │  "Obtiene información del entorno mediante sensores/entradas"  │   │
│  │                                                                 │   │
│  │  • Sensor GPS → Posición actual del agente (x, y)              │   │
│  │  • Sensor Clima → Estado meteorológico (Despejado/Lluvia)      │   │
│  │  • Sensor Tránsito → Reportes de emergencia (Activa/Sin)       │   │
│  │  • Sensor Mapa → Distribución de obstáculos y zonas            │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                              │                                          │
│                              ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                     M: MEMORIA                                  │   │
│  │  "Almacena conocimiento, experiencias o estados previos"       │   │
│  │                                                                 │   │
│  │  • Mapa del grid (obstáculos, zonas bayesianas)                │   │
│  │  • Posición inicio/destino                                     │   │
│  │  • Tabla CPT (conocimiento probabilístico)                     │   │
│  │  • Costos acumulados g(n) por cada nodo visitado              │   │
│  │  • Lista de nodos explorados                                   │   │
│  │  • Estado de sesión (Streamlit session_state)                  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                              │                                          │
│                              ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                  PROCESAMIENTO (RAZONAMIENTO)                   │   │
│  │                                                                 │   │
│  │  Red Bayesiana: P(Bloqueo | Clima, Reporte)                    │   │
│  │  A*: f(n) = g(n) + h(n)  [Búsqueda informada]                 │   │
│  │  BFS: Búsqueda por niveles [No informada]                      │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                              │                                          │
│                              ▼                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                     A: ACCIÓN                                   │   │
│  │  "Realiza acciones sobre el entorno mediante actuadores/salidas│   │
│  │                                                                 │   │
│  │  • Movimiento: Arriba, Abajo, Izquierda, Derecha               │   │
│  │  • Visualización: Renderiza grid y camino óptimo               │   │
│  │  • Decisión: Selecciona ruta según costo ponderado             │   │
│  │  • Salida: Tabla comparativa A* vs BFS                         │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 4.3 Desglose por Componente

#### P: PERCEPCIÓN (Inputs del Sistema)

| Sensor | Tipo de Dato | Fuente | Ejemplo |
|--------|--------------|--------|---------|
| GPS | Tupla (fila, col) | Posición del agente | (0, 0) |
| Clima | Categórico | Sensor ambiental | "Lluvia Fuerte" |
| Tránsito | Categórico | Reporte de emergencia | "Alerta Activa" |
| Mapa | Matriz NxN | Configuración del grid | Obstáculos y zonas |

#### M: MEMORIA (Almacenamiento)

| Elemento | Tipo | Propósito |
|----------|------|-----------|
| `session_state` | Dict | Estado persistente de la sesión |
| `obstaculos` | Set de tuplas | Celdas bloqueadas |
| `costos_g` | Dict | Costo acumulado por nodo |
| `explorados` | Set | Nodos ya visitados |
| `tabla CPT` | Dict | Conocimiento probabilístico |

#### A: ACCIÓN (Outputs del Sistema)

| Acción | Descripción |
|--------|-------------|
| Mover agente | Desplazar de (x,y) a (x',y') |
| Calcular ruta | Ejecutar A* o BFS |
| Renderizar grid | Mostrar mapa visual |
| Comparar métricas | Tabla A* vs BFS |

#### A: APRENDIZAJE (Mejora Continua)

| Tipo | Implementación |
|------|----------------|
| Exploración vs Explotación | A* explora nodos prometedores (heurística) |
| Penalización por riesgo | +20 costo学习 de experiencias previas |
| Comparación algoritmos | Métricas revelan qué algoritmo es mejor según el escenario |
| Ajuste de umbrales | P > 0.50 como punto de decisión |

### 4.4 Flujo Integrado PAMA

```
ENTORNO URBANO
      │
      ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│ PERCEPCIÓN  │───▶│   MEMORIA   │───▶│RAZONAMIENTO │───▶│   ACCIÓN    │
│             │    │             │    │             │    │             │
│ • GPS       │    │ • Grid      │    │ • Red Bayes │    │ • Mover     │
│ • Clima     │    │ • Costos    │    │ • A*        │    │ • Renderizar│
│ • Reporte   │    │ • Explorados│    │ • BFS       │    │ • Comparar  │
│ • Mapa      │    │ • CPT       │    │             │    │             │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
       │                  │                  │                  │
       └──────────────────┴──────────────────┴──────────────────┘
                                    │
                                    ▼
                          ┌─────────────────┐
                          │   APRENDIZAJE   │
                          │                 │
                          │ • Comparar A*   │
                          │   vs BFS        │
                          │ • Ajustar costo │
                          │ • Optimizar     │
                          └─────────────────┘
```

### 4.5 Ejemplo de Ejecución PAMA

| Paso | P | M | A | A |
|------|---|---|---|---|
| 1 | Detecta: Clima=Lluvia, Reporte=Activa | Almacena: grid 10x10, inicio=(0,0) | Calcula: P(Bloqueo)=0.95 | - |
| 2 | Detecta: obstáculos en (2,2),(3,3) | Actualiza: obstáculos en memoria | Decide: Riesgo ALTO, costo=21 | - |
| 3 | - | Almacena: nodos explorados | Ejecuta: A* evita zona central | Muestra: grid con ruta |
| 4 | - | Guarda: costo A*=42, BFS=62 | Compara: A* mejor que BFS | Renderiza: tabla comparativa |

### 4.6 Archivos del Modelo PAMA

| Archivo | Componente PAMA | Función |
|---------|-----------------|---------|
| `red_bayesiana.py` | Percepción + Razonamiento | Convierte clima/reporte en probabilidad |
| `algoritmos_busqueda.py` | Memoria + Razonamiento | Usa costos y explora nodos |
| `app.py` | Percepción + Acción | Interfaz visual y controles |
| `data.py` | Memoria | Datos ficticios de prueba |
| `data_prueba.xlsx` | Percepción (entrada) | Escenarios cargados por usuario |

---

## 5. DISEÑO DE LA INTERFAZ CON STREAMLIT (`app.py`)

El script final debe estructurar la pantalla de Streamlit en las siguientes secciones:
1. **Sidebar (Barra Lateral de Configuración):**
   - Selectores (`st.selectbox` o `st.checkbox`) para configurar el estado del Clima y los Reportes.
   - Selector del algoritmo a ejecutar: `A*` o `BFS`.
   - Botón para "Generar Obstáculos Aleatorios" en la matriz.
2. **Columna Central (Visualización del Mapa):**
   - Renderizar el Grid usando un mapa de calor o una tabla visualmente atractiva (puede ser mediante `st.dataframe` con estilos de color, o dibujando bloques HTML/Markdown responsivos).
   - El Grid debe reflejar visualmente: Libre (0), Obstáculo (1), Agente (Inicio), Destino (Fin), Zona Bayesiana (Alerta) y el Camino Óptimo calculado.
3. **Métricas en Tiempo Real (`st.columns`):**
   - Mostrar la probabilidad exacta calculada por la Red Bayesiana.
   - Mostrar el total de "Nodos Visitados/Explorados" por el algoritmo seleccionado para evidenciar la eficiencia.

---

## 5. INSTRUCCIONES PARA EL ASISTENTE DE CÓDIGO
1. Escribe todo el código en un único archivo ejecutable llamado `app.py`.
2. Asegúrate de documentar extensamente las secciones del código donde se aplican los conceptos teóricos de IA (PEAS, Heurística de Búsqueda e Inferencia Bayesiana) para facilitar la sustentación con el docente.
3. Maneja los estados del Grid de forma persistente utilizando el estado de sesión de Streamlit (`st.session_state`) para que los obstáculos y posiciones no se reinicien al mover los controles.
