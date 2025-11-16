# Relación entre Teoría y Código

## Fundamentos Teóricos de PSO

### Origen e Inspiración Biológica

**Particle Swarm Optimization (PSO)** fue propuesto por Kennedy y Eberhart en 1995, inspirado en el comportamiento social de bandadas de pájaros y cardúmenes de peces.

#### Principios Observados en la Naturaleza

1. **Cohesión**: Los individuos se mantienen cerca del grupo
2. **Alineación**: Siguen la dirección general del grupo
3. **Separación**: Evitan colisiones manteniendo distancia
4. **Comunicación**: Comparten información sobre recursos

### Metáfora Conceptual

```
Bandada de pájaros buscando comida:
  ├─ Cada pájaro = Partícula
  ├─ Posición del pájaro = Solución candidata
  ├─ Comida = Óptimo global
  ├─ Mejor lugar que cada pájaro ha visto = pbest
  └─ Mejor lugar que la bandada ha visto = gbest
```

---

## Modelo Matemático Original

### Ecuaciones Fundamentales (Kennedy & Eberhart, 1995)

#### 1. Actualización de Velocidad

$$v_i^{t+1} = w \cdot v_i^t + c_1 \cdot r_1 \cdot (pbest_i - x_i^t) + c_2 \cdot r_2 \cdot (gbest - x_i^t)$$

**Componentes**:
- $v_i^t$: Velocidad de la partícula $i$ en tiempo $t$
- $w$: Coeficiente de inercia
- $c_1$: Coeficiente cognitivo (confianza personal)
- $c_2$: Coeficiente social (confianza en el grupo)
- $r_1, r_2$: Números aleatorios en $[0, 1]$
- $pbest_i$: Mejor posición personal
- $gbest$: Mejor posición global
- $x_i^t$: Posición actual

#### 2. Actualización de Posición

$$x_i^{t+1} = x_i^t + v_i^{t+1}$$

---

## Implementación en Código

### Mapeo Teoría → Código

#### Ecuación de Velocidad

**Teoría**:
$$v_i^{t+1} = \underbrace{w \cdot v_i^t}_{\text{inercia}} + \underbrace{c_1 \cdot r_1 \cdot (pbest_i - x_i^t)}_{\text{componente cognitiva}} + \underbrace{c_2 \cdot r_2 \cdot (gbest - x_i^t)}_{\text{componente social}}$$

**Código** (`pso.py`, líneas 116-128):
```python
for d in range(self.dim):
    r1, r2 = random.random(), random.random()
    
    # Componente de inercia
    inercia = self.w * self.velocidades[i][d]
    
    # Componente cognitiva (atracción hacia pbest)
    cognitiva = self.c1 * r1 * (self.pbest[i][d] - self.particulas[i][d])
    
    # Componente social (atracción hacia gbest)
    social = self.c2 * r2 * (self.gbest[d] - self.particulas[i][d])
    
    # Ecuación completa de velocidad
    self.velocidades[i][d] = inercia + cognitiva + social
```

**Correspondencia**:
| Teoría | Código |
|--------|--------|
| $w$ | `self.w` |
| $v_i^t$ | `self.velocidades[i][d]` |
| $c_1$ | `self.c1` |
| $r_1$ | `r1 = random.random()` |
| $pbest_i$ | `self.pbest[i][d]` |
| $x_i^t$ | `self.particulas[i][d]` |
| $c_2$ | `self.c2` |
| $r_2$ | `r2 = random.random()` |
| $gbest$ | `self.gbest[d]` |

---

#### Ecuación de Posición

**Teoría**:
$$x_i^{t+1} = x_i^t + v_i^{t+1}$$

**Código** (`pso.py`, líneas 130-137):
```python
# Actualizar posición
for d in range(self.dim):
    self.particulas[i][d] += self.velocidades[i][d]
    
    # Aplicar límites (mejora práctica)
    if self.particulas[i][d] < self.min_pos:
        self.particulas[i][d] = self.min_pos
    elif self.particulas[i][d] > self.max_pos:
        self.particulas[i][d] = self.max_pos
```

**Nota**: La aplicación de límites no está en el modelo original, pero es una **mejora práctica** ampliamente adoptada.

---

## Interpretación de los Componentes

### 1. Componente de Inercia ($w \cdot v_i^t$)

#### Significado Teórico
- Representa la "memoria de movimiento" de la partícula
- Controla cuánto mantiene su dirección actual
- Balancea exploración vs. explotación

#### En el Código
```python
inercia = self.w * self.velocidades[i][d]
```

#### Valores Típicos
- **w = 0.9**: Alta exploración (inicio de búsqueda)
- **w = 0.4**: Alta explotación (refinamiento)
- **w decreciente**: Estrategia común (0.9 → 0.4)

#### Impacto
| w | Comportamiento |
|---|----------------|
| w > 1 | Inestable, puede diverger |
| w = 0.9 | Alta exploración |
| w = 0.7 | **Balanceado** (usado en nuestro código) |
| w = 0.4 | Alta explotación |
| w = 0 | Sin memoria, solo influencias externas |

---

### 2. Componente Cognitiva ($c_1 \cdot r_1 \cdot (pbest_i - x_i^t)$)

#### Significado Teórico
- Representa la "confianza en sí misma" de la partícula
- Atracción hacia su mejor posición histórica personal
- Promueve **exploración individual**

#### En el Código
```python
cognitiva = self.c1 * r1 * (self.pbest[i][d] - self.particulas[i][d])
```

#### Interpretación
- `(self.pbest[i][d] - self.particulas[i][d])`: Vector hacia pbest
- `r1`: Componente estocástica (0-1)
- `self.c1`: Peso de la influencia personal

#### Analogía
> "Recuerdo que encontré comida aquí antes, debería volver a explorar esta zona"

---

### 3. Componente Social ($c_2 \cdot r_2 \cdot (gbest - x_i^t)$)

#### Significado Teórico
- Representa la "confianza en el grupo" de la partícula
- Atracción hacia la mejor posición encontrada por el enjambre
- Promueve **convergencia colectiva**

#### En el Código
```python
social = self.c2 * r2 * (self.gbest[d] - self.particulas[i][d])
```

#### Interpretación
- `(self.gbest[d] - self.particulas[i][d])`: Vector hacia gbest
- `r2`: Componente estocástica (0-1)
- `self.c2`: Peso de la influencia social

#### Analogía
> "Otros encontraron comida allá, debería ir hacia ese lugar"

---

## Balance Cognitivo-Social

### Teoría de Kennedy

**Configuración clásica**: $c_1 = c_2 = 2.0$

#### Casos Especiales

1. **Solo componente cognitiva** ($c_1 > 0, c_2 = 0$):
   - Partículas independientes
   - Búsqueda local
   - Sin cooperación
   
2. **Solo componente social** ($c_1 = 0, c_2 > 0$):
   - Convergencia rápida
   - Riesgo de mínimos locales
   - Alta dependencia del grupo

3. **Balanceado** ($c_1 = c_2 = 1.5$):
   - Usado en nuestro código
   - Exploración y explotación equilibradas
   - Recomendado para mayoría de problemas

#### En Nuestro Código
```python
# Valores por defecto en __init__
def __init__(self, ..., c1=1.5, c2=1.5, ...):
```

---

## Algoritmo Completo: Teoría → Código

### Pseudocódigo Teórico

```
Para cada partícula i:
    Inicializar posición xi aleatoriamente
    Inicializar velocidad vi aleatoriamente
    pbesti ← xi
    
gbest ← mejor posición entre todas las partículas

Para cada iteración t:
    Para cada partícula i:
        Para cada dimensión d:
            vid ← w·vid + c1·r1·(pbestid - xid) + c2·r2·(gbestd - xid)
            xid ← xid + vid
        
        Si f(xi) < f(pbesti):
            pbesti ← xi
            
            Si f(xi) < f(gbest):
                gbest ← xi

Retornar gbest
```

### Implementación Real (`pso.py`)

```python
class PSO:
    def __init__(self, func, ...):
        # Inicialización
        for _ in range(num_particulas):
            pos = [random.uniform(min_pos, max_pos) for _ in range(dim)]
            vel = [random.uniform(-1, 1) for _ in range(dim)]
            
            self.particulas.append(pos)
            self.velocidades.append(vel)
            self.pbest.append(pos[:])
            self.pbest_val.append(func(pos))
        
        # gbest inicial
        idx = self.pbest_val.index(min(self.pbest_val))
        self.gbest = self.pbest[idx][:]
        self.gbest_val = self.pbest_val[idx]
    
    def run(self):
        for it in range(self.iteraciones):
            for i in range(self.num_particulas):
                # Actualizar velocidad (ecuación de PSO)
                for d in range(self.dim):
                    r1, r2 = random.random(), random.random()
                    self.velocidades[i][d] = (
                        self.w * self.velocidades[i][d]
                        + self.c1 * r1 * (self.pbest[i][d] - self.particulas[i][d])
                        + self.c2 * r2 * (self.gbest[d] - self.particulas[i][d])
                    )
                
                # Actualizar posición
                for d in range(self.dim):
                    self.particulas[i][d] += self.velocidades[i][d]
                
                # Evaluar fitness
                val = self.func(self.particulas[i])
                
                # Actualizar pbest y gbest
                if val < self.pbest_val[i]:
                    self.pbest[i] = self.particulas[i][:]
                    self.pbest_val[i] = val
                    
                    if val < self.gbest_val:
                        self.gbest = self.particulas[i][:]
                        self.gbest_val = val
        
        return self.gbest, self.gbest_val, history
```

---

## Funciones Benchmark: Teoría vs. Implementación

### Función Sphere

**Definición Matemática**:
$$f(\mathbf{x}) = \sum_{i=1}^{n} x_i^2$$

**Código**:
```python
def sphere(x):
    return sum(i**2 for i in x)
```

**Propiedades**:
- Convexa
- Unimodal
- Separable
- Diferenciable

**Por qué es importante**:
- Valida convergencia básica
- Referencia para comparación
- Fácil visualización (2D)

---

### Función Rastrigin

**Definición Matemática**:
$$f(\mathbf{x}) = 10n + \sum_{i=1}^{n}[x_i^2 - 10\cos(2\pi x_i)]$$

**Código**:
```python
def rastrigin(x):
    A = 10
    return A * len(x) + sum((i**2 - A * math.cos(2 * math.pi * i)) for i in x)
```

**Propiedades**:
- No convexa
- Multimodal (muchos mínimos locales)
- Separable
- Diferenciable

**Por qué es importante**:
- Prueba capacidad de escapar mínimos locales
- Desafío real para metaheurísticas
- Estándar en literatura

---

## Validaciones Teóricas en el Código

### 1. Validación de Parámetros

**Teoría**: Parámetros deben estar en rangos válidos

**Código** (`pso.py`, líneas 48-54):
```python
if dim <= 0:
    raise DimensionError("Las dimensiones deben ser mayores a 0")

if num_particulas < 1:
    raise InvalidParameterError("Debe existir al menos una partícula")

if iteraciones < 1:
    raise InvalidParameterError("Debe existir al menos una iteración")
```

**Justificación**:
- Evita casos degenerados
- Cumple con definición matemática
- Mejora usabilidad

---

### 2. Inicialización Aleatoria

**Teoría**: Cobertura uniforme del espacio de búsqueda

**Código**:
```python
pos = [random.uniform(min_pos, max_pos) for _ in range(dim)]
vel = [random.uniform(-1, 1) for _ in range(dim)]
```

**Justificación**:
- Distribución uniforme garantiza diversidad inicial
- Evita sesgo hacia regiones específicas
- Teorema del No Free Lunch: necesitamos explorar

---

### 3. Actualización de pbest/gbest

**Teoría**: Mantener mejores soluciones encontradas

**Código** (`pso.py`, líneas 143-151):
```python
if val < self.pbest_val[i]:
    self.pbest[i] = self.particulas[i][:]  # Copia profunda
    self.pbest_val[i] = val
    
    if val < self.gbest_val:
        self.gbest = self.particulas[i][:]  # Copia profunda
        self.gbest_val = val
```

**Detalles importantes**:
- `[:]`: Copia profunda (evita modificaciones accidentales)
- Comparación con `<` (minimización)
- Estructura anidada (eficiencia)

---

## Relación con Literatura Científica

### Paper Original: Kennedy & Eberhart (1995)

**Título**: "Particle Swarm Optimization"
**Conferencia**: IEEE International Conference on Neural Networks

#### Contribuciones Implementadas

| Concepto del Paper | Nuestra Implementación |
|--------------------|------------------------|
| Ecuación de velocidad | Líneas 116-128 |
| Ecuación de posición | Líneas 130-137 |
| pbest/gbest | Líneas 75-83, 143-151 |
| Inicialización aleatoria | Líneas 68-76 |
| Topología estrella (gbest) | (todas partículas ven gbest) |

---

### Mejoras Posteriores Incorporadas

#### 1. Coeficiente de Inercia (Shi & Eberhart, 1998)

**Aporte**: Introducción de $w$ en ecuación de velocidad

**Original (1995)**: 
$$v_{i}^{t+1} = v_i^t + c_1 r_1 (pbest_i - x_i^t) + c_2 r_2 (gbest - x_i^t)$$

**Mejorado (1998)**:
$$v_{i}^{t+1} = w \cdot v_i^t + c_1 r_1 (pbest_i - x_i^t) + c_2 r_2 (gbest - x_i^t)$$

**En nuestro código**:
```python
inercia = self.w * self.velocidades[i][d]  # ← Mejora de 1998
```

#### 2. Límites de Posición

**Práctica común**: Restringir partículas al espacio de búsqueda

**Código**:
```python
if self.particulas[i][d] < self.min_pos:
    self.particulas[i][d] = self.min_pos
elif self.particulas[i][d] > self.max_pos:
    self.particulas[i][d] = self.max_pos
```

**Justificación teórica**:
- Previene explosión numérica
- Respeta restricciones del problema
- Mejora convergencia práctica

---

## Conclusiones: ¿Por qué este código refleja la teoría?

### Fidelidad al Modelo Original

1. **Ecuaciones exactas**: Implementación literal de las fórmulas
2. **Estructura algorítmica**: Sigue pseudocódigo teórico
3. **Parámetros estándar**: Valores recomendados por literatura

### Mejoras Prácticas Justificadas

1. **Validación de entrada**: Previene errores
2. **Límites de posición**: Mejora convergencia
3. **Modularidad**: Facilita experimentación

### Trazabilidad

Cada línea de código se puede mapear a:
- Una ecuación matemática, o
- Una mejora documentada en literatura, o
- Una práctica de ingeniería de software justificada

### Reproducibilidad

El código permite:
- Replicar experimentos de papers
- Validar resultados teóricos
- Comparar con otras implementaciones

---

## Referencias Clave

1. **Kennedy, J., & Eberhart, R. (1995)**. Particle swarm optimization. *Proceedings of ICNN'95*.

2. **Shi, Y., & Eberhart, R. (1998)**. A modified particle swarm optimizer. *IEEE International Conference on Evolutionary Computation*.

3. **Clerc, M., & Kennedy, J. (2002)**. The particle swarm-explosion, stability, and convergence in a multidimensional complex space. *IEEE Transactions on Evolutionary Computation*.

4. **Poli, R., Kennedy, J., & Blackwell, T. (2007)**. Particle swarm optimization: An overview. *Swarm Intelligence*.

---

**Última actualización**: Noviembre 2025
