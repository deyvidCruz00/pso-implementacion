"""
Tests de casos límite y manejo de excepciones.

Verifica que el algoritmo maneja correctamente
situaciones especiales y errores.
"""

import sys
import os

# Agregar src al path para importar módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pso import PSO
from functions import sphere
from exceptions import DimensionError, InvalidParameterError
import pytest


class TestExcepciones:
    """Tests para validar el manejo de excepciones."""
    
    def test_dimension_cero(self):
        """Test: Dimensión 0 debe lanzar DimensionError."""
        with pytest.raises(DimensionError):
            PSO(func=sphere, dim=0)
    
    def test_dimension_negativa(self):
        """Test: Dimensión negativa debe lanzar DimensionError."""
        with pytest.raises(DimensionError):
            PSO(func=sphere, dim=-5)
    
    def test_sin_particulas(self):
        """Test: Cero partículas debe lanzar InvalidParameterError."""
        with pytest.raises(InvalidParameterError):
            PSO(func=sphere, num_particulas=0)
    
    def test_particulas_negativas(self):
        """Test: Partículas negativas debe lanzar InvalidParameterError."""
        with pytest.raises(InvalidParameterError):
            PSO(func=sphere, num_particulas=-10)
    
    def test_iteraciones_cero(self):
        """Test: Cero iteraciones debe lanzar InvalidParameterError."""
        with pytest.raises(InvalidParameterError):
            PSO(func=sphere, iteraciones=0)
    
    def test_iteraciones_negativas(self):
        """Test: Iteraciones negativas debe lanzar InvalidParameterError."""
        with pytest.raises(InvalidParameterError):
            PSO(func=sphere, iteraciones=-50)


class TestCasosLimite:
    """Tests para casos límite válidos pero extremos."""
    
    def test_una_sola_particula(self):
        """
        Test: PSO debe funcionar con solo 1 partícula.
        
        Aunque no es óptimo, el algoritmo debe ejecutarse.
        """
        pso = PSO(func=sphere, num_particulas=1, iteraciones=50)
        gbest, value, history = pso.run()
        
        assert gbest is not None
        assert value is not None
        assert len(history) == 50
    
    def test_una_sola_iteracion(self):
        """
        Test: PSO debe funcionar con solo 1 iteración.
        """
        pso = PSO(func=sphere, iteraciones=1)
        gbest, value, history = pso.run()
        
        assert len(history) == 1
        assert value is not None
    
    def test_dimension_uno(self):
        """
        Test: PSO debe funcionar en 1 dimensión.
        """
        pso = PSO(func=sphere, dim=1, iteraciones=50)
        gbest, value, _ = pso.run()
        
        assert len(gbest) == 1
        assert value < 0.5  # Debe converger bien en 1D
    
    def test_dimension_alta(self):
        """
        Test: PSO debe funcionar en muchas dimensiones.
        """
        pso = PSO(func=sphere, dim=20, num_particulas=100, iteraciones=200)
        gbest, value, _ = pso.run()
        
        assert len(gbest) == 20
        assert value is not None
    
    def test_limites_estrechos(self):
        """
        Test: PSO debe funcionar con espacio de búsqueda muy pequeño.
        """
        pso = PSO(
            func=sphere,
            min_pos=-0.1,
            max_pos=0.1,
            iteraciones=50
        )
        gbest, value, _ = pso.run()
        
        # Todas las dimensiones deben estar dentro de los límites
        assert all(-0.1 <= x <= 0.1 for x in gbest)
    
    def test_limites_amplios(self):
        """
        Test: PSO debe funcionar con espacio de búsqueda muy grande.
        """
        pso = PSO(
            func=sphere,
            min_pos=-1000,
            max_pos=1000,
            num_particulas=50,
            iteraciones=200
        )
        gbest, value, _ = pso.run()
        
        assert value is not None
        # Debe converger aunque sea en espacio grande
        assert value < 100


class TestCoeficientes:
    """Tests para validar diferentes configuraciones de coeficientes."""
    
    def test_sin_inercia(self):
        """
        Test: PSO sin inercia (w=0) debe funcionar.
        """
        pso = PSO(func=sphere, w=0, iteraciones=50)
        _, value, _ = pso.run()
        
        assert value < 1.0  # Aún debe converger
    
    def test_inercia_alta(self):
        """
        Test: PSO con inercia alta debe funcionar.
        """
        pso = PSO(func=sphere, w=1.5, iteraciones=100)
        gbest, value, _ = pso.run()
        
        assert value is not None
    
    def test_sin_componente_cognitiva(self):
        """
        Test: PSO sin componente cognitiva (c1=0).
        """
        pso = PSO(func=sphere, c1=0, c2=2.0, iteraciones=100)
        _, value, _ = pso.run()
        
        assert value is not None
    
    def test_sin_componente_social(self):
        """
        Test: PSO sin componente social (c2=0).
        """
        pso = PSO(func=sphere, c1=2.0, c2=0, iteraciones=100)
        _, value, _ = pso.run()
        
        assert value is not None


class TestEstado:
    """Tests para verificar el estado interno del algoritmo."""
    
    def test_get_estado(self):
        """
        Test: Método get_estado debe retornar información correcta.
        """
        pso = PSO(func=sphere, dim=3, num_particulas=10)
        estado = pso.get_estado()
        
        assert 'gbest' in estado
        assert 'gbest_val' in estado
        assert 'num_particulas' in estado
        assert estado['num_particulas'] == 10
        assert estado['dim'] == 3
    
    def test_posiciones_dentro_limites(self):
        """
        Test: Las posiciones finales deben estar (mayormente) dentro de límites.
        """
        pso = PSO(func=sphere, min_pos=-5, max_pos=5)
        pso.run()
        
        estado = pso.get_estado()
        particulas = estado['particulas']
        
        # Al menos el 80% de las posiciones deben estar en límites
        dentro = sum(
            1 for p in particulas
            if all(-6 <= x <= 6 for x in p)  # Pequeño margen
        )
        
        assert dentro >= len(particulas) * 0.8


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
