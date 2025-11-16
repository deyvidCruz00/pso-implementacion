"""
Excepciones personalizadas para el algoritmo PSO.

Este módulo define excepciones específicas para validar parámetros
y dimensiones en la implementación de Particle Swarm Optimization.
"""


class DimensionError(Exception):
    """Se lanza cuando las dimensiones no coinciden o son inválidas."""
    pass


class InvalidParameterError(Exception):
    """Se lanza cuando un parámetro del PSO no es válido."""
    pass
