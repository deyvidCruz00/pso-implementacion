# Requisitos del Sistema

## Requisitos Técnicos

### Requisitos de Software

#### Obligatorios

| Componente | Versión Mínima | Versión Recomendada |
|------------|----------------|---------------------|
| Python | 3.10 | 3.11+ |
| pip | 21.0 | Última |
| pytest | 7.4.0 | 8.0+ |
| matplotlib | 3.8.0 | Última |
| numpy | 1.26.0 | Última |

#### Opcionales

- **Git**: Para control de versiones
- **venv**: Para entornos virtuales aislados
- **Jupyter Notebook**: Para experimentación interactiva

### Requisitos de Hardware

#### Mínimos

- **CPU**: Procesador de 1 núcleo, 1.0 GHz
- **RAM**: 512 MB disponibles
- **Almacenamiento**: 100 MB libres

#### Recomendados

- **CPU**: Procesador multinúcleo, 2.0+ GHz
- **RAM**: 2 GB disponibles
- **Almacenamiento**: 500 MB libres

### Sistemas Operativos Soportados

- Windows 10/11
- macOS 10.15+
- Linux (Ubuntu 20.04+, Fedora, Debian, etc.)

## Dependencias de Python

### Dependencias Directas

```
matplotlib>=3.8.0    # Visualización de resultados
numpy>=1.26.0        # Operaciones numéricas (opcional)
pytest>=7.4.0        # Framework de testing
```

### Instalación de Dependencias

```bash
pip install -r requirements.txt
```

## Configuración del Entorno

### Opción 1: Entorno Virtual (Recomendado)

#### Windows (PowerShell)
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

#### Linux/macOS
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Opción 2: Instalación Global

```bash
pip install -r requirements.txt
```

**Advertencia**: La instalación global puede causar conflictos con otros proyectos.

### Opción 3: Conda

```bash
conda create -n pso-env python=3.11
conda activate pso-env
pip install -r requirements.txt
```

## Verificación de Instalación

### Verificar Python

```bash
python --version
# Debe mostrar: Python 3.10.x o superior
```

### Verificar Dependencias

```bash
pip list | grep -E "matplotlib|numpy|pytest"
```

### Ejecutar Tests

```bash
pytest tests/ -v
```

**Resultado esperado**: Todos los tests pasan sin errores.

## Requisitos Funcionales

### RF-01: Optimización Básica
El sistema debe poder optimizar funciones objetivo en espacios multidimensionales.

**Criterio de Aceptación**:
- Minimizar función Sphere en 2D con error < 0.1
- Tiempo de ejecución < 5 segundos para configuración estándar

### RF-02: Configuración de Parámetros
El sistema debe permitir configurar todos los parámetros del algoritmo.

**Parámetros configurables**:
- Dimensiones (1-1000)
- Número de partículas (1-10000)
- Iteraciones (1-100000)
- Coeficientes w, c1, c2
- Límites del espacio de búsqueda

### RF-03: Múltiples Funciones Objetivo
El sistema debe soportar diferentes funciones benchmark.

**Funciones requeridas**:
- Sphere
- Rastrigin
- Rosenbrock
- Ackley

### RF-04: Visualización de Resultados
El sistema debe generar gráficas de convergencia.

**Visualizaciones**:
- Convergencia vs. iteración
- Comparación entre funciones
- Trayectorias de partículas (2D)

### RF-05: Manejo de Errores
El sistema debe validar entrada y manejar errores gracefully.

**Validaciones**:
- Parámetros fuera de rango
- Dimensiones inválidas
- Funciones objetivo mal definidas

## Requisitos No Funcionales

### RNF-01: Rendimiento

**Criterios**:
- Configuración estándar (30 partículas, 100 iteraciones, 2D): < 2 segundos
- Configuración grande (100 partículas, 500 iteraciones, 10D): < 30 segundos

**Medición**:
```python
import time
start = time.time()
optimizer.run()
elapsed = time.time() - start
```

### RNF-02: Escalabilidad

El sistema debe funcionar eficientemente hasta:
- 1000 dimensiones
- 1000 partículas
- 10000 iteraciones

### RNF-03: Usabilidad

**Criterios**:
- Documentación completa (docstrings)
- Mensajes de error descriptivos
- Ejemplos de uso incluidos
- README con instrucciones claras

### RNF-04: Mantenibilidad

**Criterios**:
- Código modular (separación de responsabilidades)
- Cobertura de tests > 80%
- Convenciones PEP 8
- Comentarios en secciones complejas

### RNF-05: Portabilidad

**Criterios**:
- Compatible con Windows, macOS, Linux
- Sin dependencias de bibliotecas específicas del sistema
- Funciona en Python 3.10+

### RNF-06: Confiabilidad

**Criterios**:
- Tests unitarios pasan consistentemente
- Manejo apropiado de excepciones
- Resultados reproducibles (con semilla fija)

## Requisitos de Documentación

### Documentación del Código

- Docstrings en todas las funciones/clases
- Comentarios en lógica compleja
- Type hints (opcional pero recomendado)

**Ejemplo**:
```python
def sphere(x: List[float]) -> float:
    """
    Función Sphere para optimización.
    
    Args:
        x: Vector de variables de decisión
        
    Returns:
        Valor de la función evaluada en x
        
    Raises:
        ValueError: Si x está vacío
    """
    return sum(i**2 for i in x)
```

### Documentación Técnica

- README.md (visión general, instalación, uso)
- arquitectura.md (diseño del sistema)
- requisitos.md (este documento)
- analisis-resultados.md (experimentos)
- relacion-teoria.md (fundamentos)

## Requisitos de Testing

### Cobertura Mínima

- **Cobertura general**: > 80%
- **Módulos críticos** (pso.py): > 90%

### Tipos de Tests

1. **Tests Unitarios**
   - Funciones individuales
   - Métodos de clase
   - Casos límite

2. **Tests de Integración**
   - Flujo completo del algoritmo
   - Interacción entre módulos

3. **Tests de Regresión**
   - Verificar que cambios no rompan funcionalidad existente

### Ejecución de Tests

```bash
# Todos los tests
pytest tests/ -v

# Con cobertura
pytest tests/ --cov=src --cov-report=html

# Solo tests rápidos
pytest tests/ -m "not slow"
```

## Requisitos de Seguridad

### RS-01: Validación de Entrada

Todos los parámetros del usuario deben ser validados.

**Validaciones**:
- Tipos de datos correctos
- Rangos válidos
- No permitir inyección de código

### RS-02: Manejo Seguro de Archivos

Si se implementa lectura/escritura de archivos:
- Validar rutas
- Prevenir path traversal
- Limitar tamaño de archivos

## Requisitos de Calidad

### Métricas de Código

| Métrica | Objetivo |
|---------|----------|
| Cobertura de tests | > 80% |
| Complejidad ciclomática | < 10 por función |
| Líneas por función | < 50 |
| Duplicación de código | < 5% |

### Herramientas Recomendadas

```bash
# Análisis de código
pylint src/

# Formateo
black src/

# Type checking
mypy src/

# Complejidad
radon cc src/ -a
```

## Requisitos de Versión

### Control de Versiones

- **Sistema**: Git
- **Convención**: Semantic Versioning (X.Y.Z)
  - X: Cambios incompatibles
  - Y: Nueva funcionalidad compatible
  - Z: Correcciones de bugs

### Versionado de Python

El proyecto debe especificar versión mínima de Python:

```python
# setup.py o pyproject.toml
python_requires='>=3.10'
```

## Checklist de Instalación

Antes de usar el sistema, verificar:

- [ ] Python 3.10+ instalado
- [ ] pip actualizado
- [ ] Entorno virtual creado (recomendado)
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)
- [ ] Tests pasan exitosamente (`pytest tests/`)
- [ ] Script principal ejecuta sin errores (`python src/main.py`)

## Solución de Problemas

### Problema: ModuleNotFoundError

**Síntoma**: `ModuleNotFoundError: No module named 'pso'`

**Solución**:
```bash
# Asegurarse de estar en el directorio correcto
cd pso-implementacion

# Ejecutar desde src/
python src/main.py

# O agregar src/ al PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
```

### Problema: Tests fallan aleatoriamente

**Síntoma**: Tests de convergencia fallan ocasionalmente

**Solución**:
```python
# Usar semilla fija para reproducibilidad
import random
random.seed(42)
```

### Problema: Instalación de matplotlib falla

**Síntoma**: Error al instalar matplotlib

**Solución (Linux)**:
```bash
sudo apt-get install python3-tk
pip install matplotlib
```

---

**Última actualización**: Noviembre 2025
