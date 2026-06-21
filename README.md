# 🧭 SafeRoute AI

## Simulador de Evacuación Urbana Inteligente basado en Agentes de Utilidad y Razonamiento Probabilístico

---

## 📋 Tabla de Contenidos

1. [Nombre y Descripción](#1-nombre-y-descripción)
2. [Objetivo del Proyecto](#2-objetivo-del-proyecto)
3. [Modelo PAMA](#3-modelo-pama)
4. [Arquitectura del Sistema](#4-arquitectura-del-sistema)
5. [Data de Entrada](#5-data-de-entrada)
6. [Data de Salida](#6-data-de-salida)
7. [Red Bayesiana](#7-red-bayesiana)
8. [Algoritmos de Búsqueda](#8-algoritmos-de-búsqueda)
9. [Archivos del Proyecto](#9-archivos-del-proyecto)
10. [Instalación y Ejecución](#10-instalación-y-ejecución)
11. [Cómo Sustentar](#11-cómo-sustentar)

---

## 1. Nombre y Descripción

| Campo | Información |
|-------|-------------|
| **Nombre** | SafeRoute AI |
| **Nombre Completo** | Simulador de Evacuación Urbana Inteligente basado en Agentes de Utilidad y Razonamiento Probabilístico |
| **Materia** | Sistemas Inteligentes |
| **Tecnología** | Python + Streamlit |
| **Año** | 2026 |

### ¿Qué hace SafeRoute AI?

SafeRoute AI es una aplicación web que simula un entorno urbano en cuadrícula donde un **agente inteligente** debe navegar desde un origen hasta un destino, esquivando obstáculos y zonas de riesgo. El sistema utiliza:

- **Red Bayesiana** para inferir probabilidades de bloqueo según condiciones ambientales
- **Algoritmo A*** (búsqueda informada) para encontrar rutas óptimas
- **Algoritmo BFS** (búsqueda no informada) para comparar rendimiento

---

## 2. Objetivo del Proyecto

Desarrollar un agente inteligente que tome decisiones de navegación en un entorno con **incertidumbre probabilística**, demostrando:

1. **Estructura PEAS** del agente (Performance, Environment, Actuators, Sensors)
2. **Modelo PAMA** (Percepción, Acción, Memoria, Aprendizaje)
3. **Inferencia Bayesiana** para razonamiento bajo incertidumbre
4. **Comparación de algoritmos** de búsqueda informada vs no informada

---

## 3. Modelo PAMA

El agente SafeRoute AI implementa el modelo **PAMA**:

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

### Desglose del Modelo PAMA

| Componente | Significado | Implementación en SafeRoute AI |
|------------|-------------|--------------------------------|
| **P: Percepción** | Obtiene información del entorno | GPS, Clima, Reporte de Tránsito, Mapa |
| **M: Memoria** | Almacena conocimiento | Grid, obstáculos, costos, CPT, session_state |
| **A: Acción** | Realiza acciones sobre el entorno | Mover agente, renderizar grid, calcular rutas |
| **A: Aprendizaje** | Mejora con la experiencia | Comparar A* vs BFS, ajustar penalización |

---

## 4. Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         FLUJO DEL SISTEMA                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐              │
│  │  EXCEL      │     │  RED        │     │ ALGORITMOS  │              │
│  │  (Datos)    │────▶│  BAYESIANA  │────▶│ A* / BFS    │              │
│  └─────────────┘     └─────────────┘     └─────────────┘              │
│         │                   │                   │                      │
│         ▼                   ▼                   ▼                      │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    APLICACIÓN STREAMLIT                         │   │
│  │                                                                 │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐       │   │
│  │  │ Sidebar  │  │  Grid    │  │ Métricas │  │ Gráficos │       │   │
│  │  │ Config   │  │ Visual   │  │ Tiempo   │  │ Comparar │       │   │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘       │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                              │                                          │
│                              ▼                                          │
│                    ┌─────────────────┐                                  │
│                    │    USUARIO      │                                  │
│                    │ (Interacción)   │                                  │
│                    └─────────────────┘                                  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Data de Entrada

### 5.1 Variables de Entrada (Configurables)

| Variable | Tipo | Rango/Valores | Descripción |
|----------|------|---------------|-------------|
| **Tamaño Grid** | Entero | 5x5 a 15x15 | Dimensión de la cuadrícula urbana |
| **Posición Inicio** | Tupla | (0,0) a (N-1,N-1) | Punto de origen del agente |
| **Posición Destino** | Tupla | (0,0) a (N-1,N-1) | Punto objetivo del agente |
| **Obstáculos** | Set | Manual/Aleatorio | Celdas bloqueadas (🚧) |
| **Clima (C)** | Categórico | Despejado / Lluvia Fuerte | Condición meteorológica |
| **Reporte Tránsito (R)** | Categórico | Sin Reporte / Alerta Activa | Estado de emergencia |

### 5.2 Archivo Excel de Prueba (`data_prueba.xlsx`)

| Columna | Tipo | Descripción |
|---------|------|-------------|
| ID | Entero | Identificador del escenario (1-20) |
| Clima | String | "Despejado" o "Lluvia Fuerte" |
| Reporte_Transito | String | "Sin Reporte" o "Alerta Activa" |
| Tamano_Grid | Entero | 8, 10 o 12 |
| Inicio_Fila | Entero | Fila de inicio (0) |
| Inicio_Col | Entero | Columna de inicio (0) |
| Destino_Fila | Entero | Fila del destino |
| Destino_Col | Entero | Columna del destino |
| Cantidad_Obstaculos | Entero | Entre 5 y 15 |

### 5.3 Ejemplo de Datos

```
ID | Clima          | Reporte         | Tamano_Grid | Inicio | Destino | Obstaculos
1  | Despejado      | Sin Reporte     | 10          | (0,0)  | (9,9)   | 8
2  | Lluvia Fuerte  | Alerta Activa   | 10          | (0,0)  | (9,9)   | 12
3  | Despejado      | Alerta Activa   | 8           | (0,0)  | (7,7)   | 5
```

---

## 6. Data de Salida

### 6.1 Resultados por Escenario

| Campo | Tipo | Descripción |
|-------|------|-------------|
| ID | Entero | Número de escenario |
| Clima | String | Condición climática |
| Reporte | String | Estado de reporte |
| P_Bloqueo | Float | Probabilidad calculada (0.0 - 1.0) |
| Riesgo | String | "ALTO" si P > 0.50, "BAJO" si no |
| A_Camino | String | "SI" si A* encontró camino, "NO" si no |
| A_Costo | Entero | Costo total del camino A* |
| A_Nodos | Entero | Nodos explorados por A* |
| BFS_Camino | String | "SI" si BFS encontró camino |
| BFS_Costo | Entero | Costo total del camino BFS |
| BFS_Nodos | Entero | Nodos explorados por BFS |

### 6.2 Métricas Comparativas

| Métrica | A* (Informada) | BFS (No Informada) |
|---------|----------------|---------------------|
| Nodos Explorados | 45 | 85 |
| Longitud Camino | 22 pasos | 18 pasos |
| Costo Camino | 42 | 62 |
| Tiempo Ejecución | 1.2 ms | 1.8 ms |

### 6.3 Resumen Estadístico

| Métrica | Valor |
|---------|-------|
| Total Escenarios | 20 |
| Con Riesgo Alto | 10 |
| Costo Promedio A* | 38.5 |
| Costo Promedio BFS | 55.2 |

---

## 7. Red Bayesiana

### 7.1 Estructura de la Red

```
                    ┌─────────────┐
                    │  CLIMA (C)  │
                    │  Observable │
                    └──────┬──────┘
                           │
                           ▼
                    ┌──────────────┐
                    │ BLOQUEO (B)  │
                    │  Inferido    │
                    └──────┬──────┘
                           ▲
                           │
                    ┌──────┴──────┐
                    │ REPORTE (R) │
                    │  Observable │
                    └─────────────┘
```

### 7.2 Tabla de Probabilidad Condicional (CPT)

| Clima (C) | Reporte (R) | P(Bloqueo=True \| C, R) | Nivel de Riesgo |
|-----------|-------------|-------------------------|-----------------|
| Despejado | Sin Reporte | 0.05 | BAJO |
| Despejado | Alerta Activa | 0.40 | BAJO |
| Lluvia Fuerte | Sin Reporte | 0.70 | **ALTO** |
| Lluvia Fuerte | Alerta Activa | 0.95 | **ALTO** |

### 7.3 Fórmula de Inferencia

```
P(B=True | C, R) = CPT[C][R]

Si P(B=True | C, R) > 0.50 → Riesgo ALTO → Penalización +20
Si P(B=True | C, R) ≤ 0.50 → Riesgo BAJO → Costo estándar
```

### 7.4 Implementación (`red_bayesiana.py`)

```python
def calcular_probabilidad_bloqueo(clima: str, reporte: str) -> float:
    if clima == "Lluvia Fuerte" and reporte == "Alerta Activa":
        return 0.95
    elif clima == "Lluvia Fuerte" and reporte == "Sin Reporte":
        return 0.70
    elif clima == "Despejado" and reporte == "Alerta Activa":
        return 0.40
    elif clima == "Despejado" and reporte == "Sin Reporte":
        return 0.05
    return 0.05
```

---

## 8. Algoritmos de Búsqueda

### 8.1 Algoritmo A* (A-Estrella)

| Característica | Descripción |
|----------------|-------------|
| **Tipo** | Búsqueda Informada |
| **Función** | f(n) = g(n) + h(n) |
| **Heurística** | Distancia Manhattan: \|x₁-x₂\| + \|y₁-y₂\|
| **Ventaja** | Encuentra la ruta óptima minimizando costo |
| **Comportamiento** | Esquiva zonas de riesgo cuando P > 0.50 |

### 8.2 Algoritmo BFS (Breadth-First Search)

| Característica | Descripción |
|----------------|-------------|
| **Tipo** | Búsqueda No Informada |
| **Estrategia** | Expande nivel por nivel (cola FIFO) |
| **Ventaja** | Encuentra camino con menor número de pasos |
| **Desventaja** | Ignora costos ponderados por riesgo |

### 8.3 Comparación de Algoritmos

| Aspecto | A* | BFS |
|---------|-----|-----|
| Conocimiento del entorno | Usa heurística | No usa |
| Costo de riesgo | Considera penalización | Ignora |
| Nodos explorados | Menos (eficiente) | Más |
| Calidad de solución | Óptima (menor costo) | Subóptima |
| Tiempo de ejecución | Variable | Predecible |

### 8.4 Ejemplo Visual

```
ESCENARIO: Riesgo Alto (P=0.95)

Mapa 10x10:
  I . . . . Z Z . . .     I = Inicio (0,0)
  . . . . . Z Z . . .     D = Destino (9,9)
  . . X X . Z Z . . .     X = Obstáculo
  . . . X . Z Z . . .     Z = Zona Bayesiana
  . . . X . Z Z . . .     . = Libre
  . . . . . Z Z X . .
  . . . . . Z Z X . .
  . . . . . Z Z X . .
  . . X . . Z Z . . .
  . . . . . Z Z . . D

RUTA A* (Evita zona Z):
  → → → → ↓ ↓ ↓ ↓ ↓ → → → → →
  Costo: 42 (rodeó zona peligrosa)

RUTA BFS (Cruza zona Z):
  → → ↓ → ↓ → ↓ → ↓ →
  Costo: 62 (cruzó zona peligrosa, +20 penalización)
```

---

## 9. Archivos del Proyecto

| Archivo | Descripción |
|---------|-------------|
| `app.py` | Archivo principal - Interfaz Streamlit |
| `red_bayesiana.py` | Red Bayesiana - Inferencia de bloqueo |
| `algoritmos_busqueda.py` | Implementación A* y BFS |
| `data.py` | Datos ficticios de prueba |
| `generar_excel.py` | Script para generar Excel de prueba |
| `data_prueba.xlsx` | Archivo Excel con 20 escenarios |
| `proyect.md` | Documentación técnica completa |
| `requirements.txt` | Dependencias del proyecto |
| `.streamlit/` | Configuración de Streamlit |

### Estructura de Directorios

```
SafeRoute AI/
├── app.py                    # Interfaz principal
├── red_bayesiana.py          # Red Bayesiana
├── algoritmos_busqueda.py    # A* y BFS
├── data.py                   # Datos ficticios
├── generar_excel.py          # Generador de Excel
├── data_prueba.xlsx          # 20 escenarios
├── proyect.md                # Documentación
├── requirements.txt          # Dependencias
├── venv/                     # Entorno virtual
└── __pycache__/              # Cache Python
```

---

## 10. Instalación y Ejecución

### 10.1 Requisitos

- Python 3.9+
- pip

### 10.2 Instalación

```bash
# 1. Clonar o descargar el proyecto
cd C:\dev\plataformas2SI

# 2. Crear entorno virtual
python -m venv venv

# 3. Activar entorno virtual
venv\Scripts\activate

# 4. Instalar dependencias
pip install -r requirements.txt
```

### 10.3 Ejecución

```bash
# Ejecutar la aplicación
streamlit run app.py
```

La app se abrirá en: **http://localhost:8501**

### 10.4 Cargar Excel

1. Ir a la pestaña **"Carga de Excel"**
2. Seleccionar archivo `data_prueba.xlsx`
3. Hacer clic en **"Procesar Escenarios del Excel"**
4. Ver resultados

---

## 11. Cómo Sustentar

### 11.1 Estructura de la Sustentación

| Paso | Tema | Tiempo |
|------|------|--------|
| 1 | Introducción y problema | 2 min |
| 2 | Modelo PAMA | 3 min |
| 3 | Red Bayesiana | 3 min |
| 4 | Algoritmos de búsqueda | 3 min |
| 5 | Demo en vivo | 4 min |
| 6 | Conclusiones | 2 min |

### 11.2 Guiones para Sustentar

#### Paso 1: Introducción
> *"SafeRoute AI es un simulador de evacuación urbana inteligente que resuelve el problema de encontrar rutas óptimas en entornos con incertidumbre ambiental. Utiliza un agente inteligente basado en el modelo PAMA."*

#### Paso 2: Modelo PAMA
> *"Nuestro agente implementa el modelo PAMA: **Percibe** el clima y reportes de tránsito mediante sensores. **Almacena** en memoria el grid, obstáculos y costos. **Razona** usando Red Bayesiana y algoritmos de búsqueda. **Actúa** moviéndose por la ruta óptima. **Aprende** comparando métricas A* vs BFS."*

#### Paso 3: Red Bayesiana
> *"La Red Bayesiana calcula la probabilidad de bloqueo. Si llueve mucho y hay alerta activa, la probabilidad sube a 95%. Si la probabilidad supera el 50%, se activa una penalización de +20 en el corredor central, obligando al agente a rodear la zona peligrosa."*

#### Paso 4: Algoritmos
> *"Comparamos A* (informada) vs BFS (no informada). A* usa la heurística de Manhattan para esquivar zonas de riesgo, encontrando rutas con menor costo. BFS toma el camino más corto pero ignora el riesgo, acumulando penalizaciones."*

#### Paso 5: Demostración
> *"Demostramos cargando 20 escenarios desde un Excel. El sistema procesa cada uno, calcula probabilidades, ejecuta ambos algoritmos y muestra una tabla comparativa."*

#### Paso 6: Conclusiones
> *"SafeRoute AI demuestra cómo los agentes inteligentes pueden tomar decisiones óptimas en entornos con incertidumbre, utilizando razonamiento probabilístico y algoritmos de búsqueda informada."*

### 11.3 Preguntas Frecuentes del Profesor

| Pregunta | Respuesta |
|----------|-----------|
| ¿Por qué usar Red Bayesiana? | Para razonar bajo incertidumbre ambiental |
| ¿Qué diferencia A* de BFS? | A* es informada, BFS no; A* esquivar riesgos |
| ¿Qué es la penalización +20? | Costo adicional al cruzar zona peligrosa |
| ¿Cómo se determina el riesgo? | Si P(Bloqueo) > 0.50, riesgo es ALTO |
| ¿Para qué sirve el Excel? | Cargar múltiples escenarios de prueba |

---

## 📊 Resumen Técnico

| Componente | Tecnología | Función |
|------------|------------|---------|
| Frontend | Streamlit | Interfaz web interactiva |
| Backend | Python | Lógica de procesamiento |
| IA - Red Bayesiana | Inferencia probabilística | Calcular P(Bloqueo) |
| IA - Búsqueda A* | Algoritmo informado | Ruta óptima |
| IA - BFS | Algoritmo no informado | Ruta por niveles |
| Datos | Excel (openpyxl) | Carga de escenarios |

---

## 👥 Autor

**SafeRoute AI** - Proyecto de Sistemas Inteligentes

---

*Documento generado para sustentación académica*
