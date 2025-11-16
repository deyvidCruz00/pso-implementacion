# Particle Swarm Optimization (PSO) - Implementación Completa

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Descripción

Implementación profesional y modular del algoritmo **Particle Swarm Optimization (PSO)** según Kennedy & Eberhart (1995). Este proyecto incluye:

- Código modular y documentado
- Múltiples funciones benchmark
- Tests unitarios
- Visualización de convergencia
- Documentación técnica completa

##  Arquitectura del Proyecto

```
pso-implementacion/
│
├── src/
│   ├── main.py           # Script principal de ejecución
│   ├── pso.py            # Implementación del algoritmo PSO
│   ├── functions.py      # Funciones objetivo (benchmark)
│   ├── exceptions.py     # Excepciones personalizadas
│   └── visualizar.py     # Herramientas de visualización
│
├── tests/
│   ├── test_convergence.py  # Tests de convergencia
│   └── test_edges.py        # Tests de casos límite
│
├── docs/
│   ├── arquitectura.md        # Documentación de arquitectura
│   ├── requisitos.md          # Requisitos del sistema
│   ├── analisis-resultados.md # Análisis experimental
│   └── relacion-teoria.md     # Relación código-teoría
│
├── README.md
└── requirements.txt
```

## Instalación

### Prerrequisitos

- Python 3.10 o superior
- pip (gestor de paquetes de Python)

### Pasos de instalación

1. **Clonar el repositorio:**
   ```bash
   git clone <url-del-repositorio>
   cd pso-implementacion
   ```

2. **Crear entorno virtual (recomendado):**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

## Uso

### Ejecución básica

```bash
python src/main.py
```

### Ejemplo de uso programático

```python
from pso import PSO
from functions import sphere

# Configurar optimizador
optimizer = PSO(
    func=sphere,
    dim=2,
    num_particulas=30,
    iteraciones=100,
    w=0.7,
    c1=1.5,
    c2=1.5,
    min_pos=-10,
    max_pos=10
)

# Ejecutar optimización
gbest, value, history = optimizer.run()

print(f"Mejor posición: {gbest}")
print(f"Valor mínimo: {value}")
```

### Visualizar convergencia

```bash
python src/visualizar.py
```

## Tests

Ejecutar todos los tests:

```bash
pytest tests/
```

Ejecutar tests específicos:

```bash
pytest tests/test_convergence.py
pytest tests/test_edges.py
```

## Funciones Objetivo Implementadas

| Función | Características | Mínimo Global |
|---------|----------------|---------------|
| **Sphere** | Convexa, unimodal | f(0,...,0) = 0 |
| **Rastrigin** | Multimodal | f(0,...,0) = 0 |
| **Rosenbrock** | Valle estrecho | f(1,...,1) = 0 |
| **Ackley** | Multimodal periódica | f(0,...,0) = 0 |

## Parámetros del Algoritmo

| Parámetro | Descripción | Valor por defecto |
|-----------|-------------|-------------------|
| `dim` | Dimensiones del problema | 2 |
| `num_particulas` | Tamaño del enjambre | 30 |
| `iteraciones` | Número de iteraciones | 100 |
| `w` | Coeficiente de inercia | 0.7 |
| `c1` | Coeficiente cognitivo | 1.5 |
| `c2` | Coeficiente social | 1.5 |
| `min_pos` | Límite inferior | -10 |
| `max_pos` | Límite superior | 10 |

## Resultados Experimentales

Los resultados completos se encuentran en [`docs/analisis-resultados.md`](docs/analisis-resultados.md).

### Resumen de convergencia

- **Sphere**: Convergencia rápida y suave
- **Rastrigin**: Escapa de mínimos locales efectivamente
- **Rosenbrock**: Convergencia lenta pero estable
- **Ackley**: Buena exploración del espacio

## Documentación

- [Arquitectura del Sistema](docs/arquitectura.md)
- [Requisitos Técnicos](docs/requisitos.md)
- [Análisis de Resultados](docs/analisis-resultados.md)
- [Relación Teoría-Código](docs/relacion-teoria.md)

## Fundamento Teórico

PSO es un algoritmo de optimización bioinspirado basado en el comportamiento social de enjambres. Cada partícula:

1. **Memoria personal** (pbest): Recuerda su mejor posición
2. **Conocimiento social** (gbest): Conoce la mejor posición del enjambre
3. **Inercia**: Mantiene dirección previa de búsqueda

**Ecuación de velocidad:**

```
v(t+1) = w·v(t) + c1·r1·(pbest - x(t)) + c2·r2·(gbest - x(t))
```

**Ecuación de posición:**

```
x(t+1) = x(t) + v(t+1)
```

## Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

**Nota:** Este proyecto es una implementación académica con fines educativos.
