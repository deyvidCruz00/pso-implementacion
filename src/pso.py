"""
Implementación del algoritmo Particle Swarm Optimization (PSO).

Este módulo implementa el algoritmo PSO según Kennedy & Eberhart (1995),
incluyendo las componentes cognitiva y social del comportamiento de partículas.
"""

import random
from exceptions import DimensionError, InvalidParameterError


class PSO:
    """
    Clase principal del algoritmo PSO.
    
    Attributes:
        func: Función objetivo a minimizar
        dim: Número de dimensiones del espacio de búsqueda
        num_particulas: Número de partículas en el enjambre
        iteraciones: Número máximo de iteraciones
        w: Coeficiente de inercia
        c1: Coeficiente cognitivo (atracción hacia pbest)
        c2: Coeficiente social (atracción hacia gbest)
        min_pos: Límite inferior del espacio de búsqueda
        max_pos: Límite superior del espacio de búsqueda
    """
    
    def __init__(self, func, dim=2, num_particulas=30, iteraciones=100,
                 w=0.7, c1=1.5, c2=1.5, min_pos=-10, max_pos=10):
        """
        Inicializa el optimizador PSO.
        
        Args:
            func: Función objetivo a minimizar
            dim: Dimensiones del problema (default: 2)
            num_particulas: Tamaño del enjambre (default: 30)
            iteraciones: Número de iteraciones (default: 100)
            w: Inercia (default: 0.7)
            c1: Coeficiente cognitivo (default: 1.5)
            c2: Coeficiente social (default: 1.5)
            min_pos: Límite inferior (default: -10)
            max_pos: Límite superior (default: 10)
            
        Raises:
            DimensionError: Si dim <= 0
            InvalidParameterError: Si num_particulas < 1
        """
        # Validaciones
        if dim <= 0:
            raise DimensionError("Las dimensiones deben ser mayores a 0")
        
        if num_particulas < 1:
            raise InvalidParameterError("Debe existir al menos una partícula")
        
        if iteraciones < 1:
            raise InvalidParameterError("Debe existir al menos una iteración")
        
        # Parámetros del algoritmo
        self.func = func
        self.dim = dim
        self.num_particulas = num_particulas
        self.iteraciones = iteraciones
        self.w = w
        self.c1 = c1
        self.c2 = c2
        self.min_pos = min_pos
        self.max_pos = max_pos
        
        # Inicialización de estructuras
        self.particulas = []
        self.velocidades = []
        self.pbest = []  # Mejor posición personal
        self.pbest_val = []  # Mejor valor personal
        
        # Inicializar cada partícula
        for _ in range(num_particulas):
            # Posición aleatoria dentro de los límites
            pos = [random.uniform(min_pos, max_pos) for _ in range(dim)]
            # Velocidad inicial aleatoria pequeña
            vel = [random.uniform(-1, 1) for _ in range(dim)]
            
            self.particulas.append(pos)
            self.velocidades.append(vel)
            self.pbest.append(pos[:])  # Copia de la posición inicial
            self.pbest_val.append(func(pos))
        
        # Inicializar mejor global (gbest)
        idx = self.pbest_val.index(min(self.pbest_val))
        self.gbest = self.pbest[idx][:]
        self.gbest_val = self.pbest_val[idx]
    
    def run(self):
        """
        Ejecuta el algoritmo PSO.
        
        Returns:
            tuple: (gbest, gbest_val, history)
                - gbest: Mejor posición encontrada
                - gbest_val: Valor de la función en gbest
                - history: Lista con gbest_val en cada iteración
        """
        history = []
        
        for it in range(self.iteraciones):
            for i in range(self.num_particulas):
                
                # Actualizar velocidad según ecuación de PSO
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
                
                # Actualizar posición
                for d in range(self.dim):
                    self.particulas[i][d] += self.velocidades[i][d]
                    
                    # Aplicar límites (opcional pero recomendado)
                    if self.particulas[i][d] < self.min_pos:
                        self.particulas[i][d] = self.min_pos
                    elif self.particulas[i][d] > self.max_pos:
                        self.particulas[i][d] = self.max_pos
                
                # Evaluar fitness
                val = self.func(self.particulas[i])
                
                # Actualizar pbest si se encontró mejor solución personal
                if val < self.pbest_val[i]:
                    self.pbest[i] = self.particulas[i][:]
                    self.pbest_val[i] = val
                    
                    # Actualizar gbest si se encontró mejor solución global
                    if val < self.gbest_val:
                        self.gbest = self.particulas[i][:]
                        self.gbest_val = val
            
            # Registrar progreso
            history.append(self.gbest_val)
        
        return self.gbest, self.gbest_val, history
    
    def get_estado(self):
        """
        Retorna el estado actual del enjambre.
        
        Returns:
            dict: Información sobre el estado actual
        """
        return {
            'gbest': self.gbest,
            'gbest_val': self.gbest_val,
            'num_particulas': self.num_particulas,
            'dim': self.dim,
            'particulas': self.particulas,
            'pbest_promedio': sum(self.pbest_val) / len(self.pbest_val)
        }
