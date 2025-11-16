# Arquitectura del Sistema PSO

## Visión General

Este documento describe la arquitectura técnica de la implementación del algoritmo Particle Swarm Optimization (PSO).

## Diseño Arquitectónico

### Principios de Diseño

1. **Modularidad**: Separación clara de responsabilidades
2. **Reusabilidad**: Componentes independientes y reutilizables
3. **Extensibilidad**: Fácil agregar nuevas funciones objetivo
4. **Testabilidad**: Código diseñado para pruebas unitarias
5. **Documentación**: Código autodocumentado con docstrings

### Patrón Arquitectónico

Se utiliza una **arquitectura modular orientada a objetos** con los siguientes componentes:

```
┌─────────────────────────────────────────────────────┐
│                   main.py                           │
│           (Punto de entrada)                        │
└──────────────────┬──────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────┐
│                   pso.py                            │
│         (Clase PSO - Lógica principal)              │
│                                                     │
│  • __init__()    - Inicialización                   │
│  • run()         - Ejecución del algoritmo          │
│  • get_estado()  - Consulta de estado               │
└──────────────┬──────────────────────┬───────────────┘
               │                      │
               ▼                      ▼
┌──────────────────────┐   ┌──────────────────────────┐
│   functions.py       │   │   exceptions.py          │
│                      │   │                          │
│  • sphere()          │   │  • DimensionError        │
│  • rastrigin()       │   │  • InvalidParameterError │
│  • rosenbrock()      │   │                          │
│  • ackley()          │   │                          │
└──────────────────────┘   └──────────────────────────┘
```

## Módulos del Sistema

### 1. `pso.py` - Núcleo del Algoritmo

**Responsabilidad**: Implementar la lógica del algoritmo PSO.

**Clase Principal**: `PSO`

**Atributos**:
- `func`: Función objetivo a minimizar
- `dim`: Dimensiones del problema
- `num_particulas`: Tamaño del enjambre
- `iteraciones`: Número de iteraciones
- `w`, `c1`, `c2`: Parámetros del algoritmo
- `particulas`: Posiciones actuales
- `velocidades`: Velocidades actuales
- `pbest`: Mejores posiciones personales
- `gbest`: Mejor posición global

**Métodos**:
- `__init__(...)`: Inicializa el enjambre con posiciones y velocidades aleatorias
- `run()`: Ejecuta el ciclo principal del algoritmo
- `get_estado()`: Retorna el estado actual del sistema

**Complejidad Computacional**:
- Inicialización: O(n × d) donde n=partículas, d=dimensiones
- Iteración: O(n × d × i) donde i=iteraciones
- Espacio: O(n × d)

### 2. `functions.py` - Funciones Objetivo

**Responsabilidad**: Proveer funciones benchmark para optimización.

**Funciones Implementadas**:

| Función | Complejidad | Tipo |
|---------|-------------|------|
| `sphere(x)` | O(d) | Convexa, unimodal |
| `rastrigin(x)` | O(d) | Multimodal |
| `rosenbrock(x)` | O(d) | Valle estrecho |
| `ackley(x)` | O(d) | Multimodal periódica |

**Características**:
- Todas son funciones de minimización
- Aceptan vectores de cualquier dimensión
- Retornan valores escalares (float)

### 3. `exceptions.py` - Manejo de Errores

**Responsabilidad**: Definir excepciones personalizadas.

**Excepciones**:
- `DimensionError`: Dimensiones inválidas (≤0)
- `InvalidParameterError`: Parámetros fuera de rango

**Ventajas**:
- Errores más descriptivos
- Facilita debugging
- Mejora experiencia del usuario

### 4. `main.py` - Interfaz de Usuario

**Responsabilidad**: Proveer punto de entrada y ejemplos de uso.

**Funcionalidad**:
- Configuración de parámetros
- Ejecución de múltiples benchmarks
- Presentación de resultados

## Flujo de Ejecución

```
1. Inicio
   │
   ▼
2. Crear instancia PSO
   │
   ├─→ Validar parámetros (exceptions)
   ├─→ Inicializar partículas aleatoriamente
   ├─→ Calcular fitness inicial
   └─→ Establecer pbest y gbest iniciales
   │
   ▼
3. Bucle principal (iteraciones)
   │
   ├─→ Para cada partícula:
   │   │
   │   ├─→ Actualizar velocidad
   │   │   v = w*v + c1*r1*(pbest-x) + c2*r2*(gbest-x)
   │   │
   │   ├─→ Actualizar posición
   │   │   x = x + v
   │   │
   │   ├─→ Evaluar fitness
   │   │   f_val = func(x)
   │   │
   │   ├─→ Actualizar pbest si mejoró
   │   │
   │   └─→ Actualizar gbest si mejoró
   │
   ├─→ Guardar gbest en historial
   │
   └─→ Repetir hasta completar iteraciones
   │
   ▼
4. Retornar resultados
   │
   └─→ (gbest, gbest_val, history)
```

## Capa de Testing

### Estructura de Tests

```
tests/
├── test_convergence.py    # Tests de convergencia
│   ├── TestConvergencia
│   └── TestParametros
│
└── test_edges.py          # Tests de casos límite
    ├── TestExcepciones
    ├── TestCasosLimite
    ├── TestCoeficientes
    └── TestEstado
```

### Cobertura de Tests

- Validación de parámetros
- Convergencia en funciones conocidas
- Casos límite (1 partícula, 1 iteración, etc.)
- Manejo de excepciones
- Diferentes configuraciones de coeficientes

## Estructuras de Datos

### Representación de Partículas

```python
# Posición de una partícula (lista de floats)
particula = [x1, x2, ..., xd]  # d dimensiones

# Velocidad de una partícula
velocidad = [v1, v2, ..., vd]

# Enjambre completo
particulas = [
    [x1_1, x1_2, ..., x1_d],  # Partícula 1
    [x2_1, x2_2, ..., x2_d],  # Partícula 2
    ...
    [xn_1, xn_2, ..., xn_d]   # Partícula n
]
```

### Estado del Sistema

```python
estado = {
    'gbest': [x1, x2, ..., xd],      # Mejor posición global
    'gbest_val': float,               # Valor en gbest
    'num_particulas': int,            # Tamaño del enjambre
    'dim': int,                       # Dimensiones
    'particulas': List[List[float]],  # Posiciones actuales
    'pbest_promedio': float           # Promedio de pbest
}
```

## Decisiones de Diseño

### 1. ¿Por qué Listas en vez de NumPy?

**Decisión**: Usar listas de Python nativas

**Razones**:
- Sin dependencias externas adicionales
- Código más legible para principiantes
- Suficientemente eficiente para problemas pequeños/medianos
- Menos eficiente para problemas muy grandes (>1000 dimensiones)

**Mejora Futura**: Agregar soporte opcional para NumPy

### 2. ¿Por qué Clases en vez de Funciones?

**Decisión**: Implementar PSO como clase

**Razones**:
- Encapsula estado del sistema
- Permite múltiples instancias independientes
- Facilita extensión y herencia
- Mejor para debugging (acceso a estado interno)

### 3. ¿Por qué Validar en `__init__` en vez de `run`?

**Decisión**: Validar parámetros al crear instancia

**Razones**:
- Falla rápido (fail-fast principle)
- Evita desperdiciar cómputo
- Errores más claros para el usuario

### 4. ¿Por qué Retornar Historial?

**Decisión**: `run()` retorna `(gbest, value, history)`

**Razones**:
- Permite visualizar convergencia
- Útil para debugging
- Facilita análisis posterior
- No afecta rendimiento significativamente

## Extensibilidad

### Agregar Nueva Función Objetivo

```python
# En functions.py
def mi_funcion(x):
    """Descripción de la función."""
    # Implementar lógica
    return resultado

# En main.py
from functions import mi_funcion

optimizer = PSO(func=mi_funcion, ...)
```

### Modificar Ecuación de Velocidad

```python
# En pso.py, método run()
# Reemplazar:
self.velocidades[i][d] = (
    self.w * self.velocidades[i][d]
    + self.c1 * r1 * (self.pbest[i][d] - self.particulas[i][d])
    + self.c2 * r2 * (self.gbest[d] - self.particulas[i][d])
)

# Con variante deseada (e.g., PSO con constricción)
```

## Escalabilidad

### Límites Prácticos

| Parámetro | Rango Recomendado | Máximo Práctico |
|-----------|-------------------|-----------------|
| Dimensiones | 2-50 | 100-500 |
| Partículas | 20-100 | 1000 |
| Iteraciones | 50-500 | 10000 |

### Optimizaciones Futuras

1. **Paralelización**: Evaluación paralela de partículas
2. **Vectorización**: Usar NumPy para operaciones matriciales
3. **Caché**: Guardar evaluaciones de fitness
4. **GPU**: Implementar en CUDA/OpenCL

## Referencias

- Kennedy, J., & Eberhart, R. (1995). Particle swarm optimization.
- Shi, Y., & Eberhart, R. (1998). A modified particle swarm optimizer.
- Clerc, M., & Kennedy, J. (2002). The particle swarm - explosion, stability, and convergence.

---

**Última actualización**: Noviembre 2025
