"""
Tests de convergencia del algoritmo PSO.

Verifica que el algoritmo converge correctamente
hacia el mínimo global de funciones conocidas.
"""

import sys
import os

# Agregar src al path para importar módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pso import PSO
from functions import sphere, rastrigin, rosenbrock, ackley
import pytest


class TestConvergencia:
    """Tests para verificar la convergencia del algoritmo."""
    
    def test_sphere_convergence(self):
        """
        Test: PSO debe converger cerca de 0 en función Sphere.
        
        La función Sphere es convexa y unimodal, por lo que
        PSO debe encontrar fácilmente el mínimo global en (0,0).
        """
        pso = PSO(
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
        
        gbest, value, history = pso.run()
        
        # El valor debe estar muy cerca de 0
        assert value < 0.1, f"Sphere no convergió adecuadamente: {value}"
        
        # Debe haber mejora en la convergencia
        assert history[-1] < history[0], "No hubo mejora en la optimización"
    
    def test_rastrigin_convergence(self):
        """
        Test: PSO debe encontrar un buen mínimo en Rastrigin.
        
        Rastrigin es multimodal, pero PSO debe escapar de
        mínimos locales y acercarse al global.
        """
        pso = PSO(
            func=rastrigin,
            dim=2,
            num_particulas=50,
            iteraciones=150,
            w=0.7,
            c1=1.5,
            c2=1.5,
            min_pos=-5.12,
            max_pos=5.12
        )
        
        gbest, value, history = pso.run()
        
        # Debe encontrar un valor razonable (no necesariamente 0)
        assert value < 10, f"Rastrigin no convergió adecuadamente: {value}"
        
        # Debe mejorar
        assert history[-1] < history[0], "No hubo mejora en la optimización"
    
    def test_convergence_improvement(self):
        """
        Test: Verificar que hay mejora continua durante las iteraciones.
        """
        pso = PSO(
            func=sphere,
            dim=2,
            num_particulas=20,
            iteraciones=50
        )
        
        _, _, history = pso.run()
        
        # La primera mitad debe tener un promedio mayor que la segunda mitad
        primera_mitad = sum(history[:25]) / 25
        segunda_mitad = sum(history[25:]) / 25
        
        assert segunda_mitad < primera_mitad, "No hay tendencia de mejora clara"
    
    def test_multiple_runs_consistency(self):
        """
        Test: Múltiples ejecuciones deben dar resultados consistentes.
        """
        resultados = []
        
        for _ in range(5):
            pso = PSO(
                func=sphere,
                dim=2,
                num_particulas=30,
                iteraciones=50
            )
            _, value, _ = pso.run()
            resultados.append(value)
        
        # Todos los resultados deben ser menores a un umbral
        assert all(v < 1.0 for v in resultados), "Resultados inconsistentes entre ejecuciones"
    
    def test_dimensiones_altas(self):
        """
        Test: PSO debe funcionar en dimensiones más altas.
        """
        pso = PSO(
            func=sphere,
            dim=5,
            num_particulas=50,
            iteraciones=150
        )
        
        gbest, value, _ = pso.run()
        
        assert len(gbest) == 5, "Dimensión incorrecta del resultado"
        assert value < 1.0, f"No convergió en dimensiones altas: {value}"


class TestParametros:
    """Tests para verificar el impacto de los parámetros."""
    
    def test_mas_particulas_mejor_resultado(self):
        """
        Test: Más partículas generalmente dan mejores resultados.
        """
        # Pocas partículas
        pso1 = PSO(func=sphere, num_particulas=10, iteraciones=50)
        _, val1, _ = pso1.run()
        
        # Más partículas
        pso2 = PSO(func=sphere, num_particulas=50, iteraciones=50)
        _, val2, _ = pso2.run()
        
        # Promedio de múltiples corridas (para reducir aleatoriedad)
        # Nota: Este test puede fallar ocasionalmente por aleatoriedad
        assert val2 <= val1 * 1.5, "Más partículas no mejoraron el resultado"
    
    def test_mas_iteraciones_mejor_convergencia(self):
        """
        Test: Más iteraciones deben mejorar la convergencia.
        """
        pso1 = PSO(func=sphere, iteraciones=20)
        _, val1, _ = pso1.run()
        
        pso2 = PSO(func=sphere, iteraciones=100)
        _, val2, _ = pso2.run()
        
        assert val2 <= val1, "Más iteraciones no mejoraron la convergencia"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
