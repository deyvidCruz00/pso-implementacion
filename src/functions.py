"""
Funciones objetivo para optimización.

Este módulo contiene funciones benchmark estándar utilizadas
para validar algoritmos de optimización como PSO.
"""

import math


def sphere(x):
    """
    Función Sphere (convexa, unimodal).
    
    Mínimo global: f(0,...,0) = 0
    
    Args:
        x: Vector de variables de decisión
        
    Returns:
        Valor de la función evaluada en x
    """
    return sum(i**2 for i in x)


def rastrigin(x):
    """
    Función Rastrigin (multimodal, muchos mínimos locales).
    
    Mínimo global: f(0,...,0) = 0
    
    Args:
        x: Vector de variables de decisión
        
    Returns:
        Valor de la función evaluada en x
    """
    A = 10
    return A * len(x) + sum((i**2 - A * math.cos(2 * math.pi * i)) for i in x)


def rosenbrock(x):
    """
    Función Rosenbrock (valle estrecho, difícil convergencia).
    
    Mínimo global: f(1,...,1) = 0
    
    Args:
        x: Vector de variables de decisión
        
    Returns:
        Valor de la función evaluada en x
    """
    return sum(100 * (x[i+1] - x[i]**2)**2 + (1 - x[i])**2 for i in range(len(x) - 1))


def ackley(x):
    """
    Función Ackley (multimodal con estructura periódica).
    
    Mínimo global: f(0,...,0) = 0
    
    Args:
        x: Vector de variables de decisión
        
    Returns:
        Valor de la función evaluada en x
    """
    n = len(x)
    sum1 = sum(i**2 for i in x)
    sum2 = sum(math.cos(2 * math.pi * i) for i in x)
    
    return -20 * math.exp(-0.2 * math.sqrt(sum1 / n)) - math.exp(sum2 / n) + 20 + math.e
