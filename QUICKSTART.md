# 🚀 Guía Rápida de Inicio

Esta guía te ayudará a poner en marcha el proyecto PSO en minutos.

## ⚡ Inicio Rápido (Quick Start)

### 1. Verificar Python
```powershell
python --version
```
**Requerido**: Python 3.10 o superior

### 2. Instalar Dependencias
```powershell
pip install -r requirements.txt
```

### 3. Ejecutar Script Principal
```powershell
python src/main.py
```

### 4. Ejecutar Tests
```powershell
pytest tests/ -v
```

### 5. Generar Visualizaciones
```powershell
python src/visualizar.py
```

---

## 📋 Checklist Pre-Ejecución

- [ ] Python 3.10+ instalado
- [ ] Navegado a la carpeta `pso-implementacion`
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)
- [ ] No hay errores en la instalación

---

## 🎯 Ejemplos de Uso

### Ejemplo 1: Optimización Básica

```python
from src.pso import PSO
from src.functions import sphere

# Configurar PSO
optimizer = PSO(
    func=sphere,
    dim=2,
    num_particulas=30,
    iteraciones=100
)

# Ejecutar
gbest, valor, history = optimizer.run()

# Resultados
print(f"Óptimo encontrado: {gbest}")
print(f"Valor: {valor}")
```

### Ejemplo 2: Comparar Funciones

```python
from src.pso import PSO
from src.functions import sphere, rastrigin

funciones = [sphere, rastrigin]

for func in funciones:
    pso = PSO(func=func, dim=2)
    gbest, val, _ = pso.run()
    print(f"{func.__name__}: {val:.6f}")
```

### Ejemplo 3: Ajustar Parámetros

```python
from src.pso import PSO
from src.functions import rosenbrock

# Configuración personalizada para función difícil
pso = PSO(
    func=rosenbrock,
    dim=2,
    num_particulas=50,    # Más partículas
    iteraciones=200,      # Más iteraciones
    w=0.8,                # Mayor exploración
    c1=1.8,
    c2=1.8
)

gbest, val, _ = pso.run()
print(f"Rosenbrock optimizado: {val:.6f}")
```

---

## 🧪 Ejecutar Tests Específicos

### Todos los Tests
```powershell
pytest tests/ -v
```

### Solo Tests de Convergencia
```powershell
pytest tests/test_convergence.py -v
```

### Solo Tests de Casos Límite
```powershell
pytest tests/test_edges.py -v
```

### Con Cobertura
```powershell
pytest tests/ --cov=src --cov-report=html
```

---

## 📊 Generar Visualizaciones

### Todas las Visualizaciones
```powershell
python src/visualizar.py
```

### Visualización Específica (Interactivo)
```python
from src.visualizar import graficar_convergencia
from src.pso import PSO
from src.functions import sphere

pso = PSO(func=sphere, iteraciones=100)
_, _, history = pso.run()

graficar_convergencia(history, "Mi Convergencia")
```

---

## 🔧 Solución de Problemas Comunes

### Error: "No module named 'matplotlib'"
```powershell
pip install matplotlib
```

### Error: "No module named 'pso'"
```powershell
# Ejecutar desde la raíz del proyecto
cd pso-implementacion
python src/main.py
```

### Tests Fallan Aleatoriamente
```python
# Agregar semilla fija al inicio del test
import random
random.seed(42)
```

### Gráficas no se Muestran
```python
# Al final del script
import matplotlib.pyplot as plt
plt.show()  # Asegúrate de tener esta línea
```

---

## 📁 Estructura de Archivos (Recordatorio)

```
pso-implementacion/
├── src/
│   ├── main.py          ← Script principal
│   ├── pso.py           ← Algoritmo PSO
│   ├── functions.py     ← Funciones benchmark
│   ├── exceptions.py    ← Excepciones
│   └── visualizar.py    ← Visualizaciones
├── tests/
│   ├── test_convergence.py
│   └── test_edges.py
├── docs/
│   ├── arquitectura.md
│   ├── requisitos.md
│   ├── analisis-resultados.md
│   ├── relacion-teoria.md
│   └── guia-commits.md
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

---

## 💡 Consejos para Experimentación

### Probar Diferentes Configuraciones
```python
configuraciones = [
    {'w': 0.4, 'c1': 2.0, 'c2': 2.0},  # Alta explotación
    {'w': 0.7, 'c1': 1.5, 'c2': 1.5},  # Balanceado
    {'w': 0.9, 'c1': 1.0, 'c2': 1.0},  # Alta exploración
]

for config in configuraciones:
    pso = PSO(func=sphere, **config)
    _, val, _ = pso.run()
    print(f"w={config['w']}: {val:.6f}")
```

### Guardar Resultados
```python
import json

resultados = {
    'gbest': gbest,
    'valor': valor,
    'history': history,
    'configuracion': {
        'w': 0.7,
        'c1': 1.5,
        'c2': 1.5
    }
}

with open('resultados.json', 'w') as f:
    json.dump(resultados, f, indent=2)
```

---

## 🎓 Para Presentación Académica

### Generar Evidencias

1. **Ejecutar todos los tests**
   ```powershell
   pytest tests/ -v > resultados_tests.txt
   ```

2. **Generar todas las visualizaciones**
   ```powershell
   python src/visualizar.py
   ```

3. **Capturar salida del programa**
   ```powershell
   python src/main.py > resultados_ejecucion.txt
   ```

4. **Revisar documentación**
   - Leer todos los `.md` en `docs/`
   - Verificar que README esté completo

---

## 📞 Soporte

Si encuentras problemas:

1. **Verifica instalación**: `pip list | grep -E "matplotlib|numpy|pytest"`
2. **Revisa Python**: `python --version`
3. **Consulta documentación**: Lee `docs/requisitos.md`
4. **Revisa tests**: Ejecuta tests para ver qué falla

---

## ✅ Checklist Final para Entrega

- [ ] Código ejecuta sin errores
- [ ] Tests pasan correctamente
- [ ] Visualizaciones se generan
- [ ] Documentación completa
- [ ] README actualizado
- [ ] Git inicializado con commits significativos
- [ ] Resultados experimentales documentados

---

**¡Éxito con tu proyecto PSO!** 🎉

---

**Última actualización**: Noviembre 2025
