"""
Script principal para ejecutar el algoritmo PSO.

Este script demuestra el uso básico del algoritmo PSO
con diferentes funciones objetivo.
"""

from pso import PSO
from functions import sphere, rastrigin, rosenbrock, ackley


def main():
    """Ejecuta ejemplos de PSO con diferentes funciones objetivo."""
    
    print("=" * 60)
    print("PARTICLE SWARM OPTIMIZATION (PSO)")
    print("=" * 60)
    print()
    
    # Configuración común
    config = {
        'dim': 2,
        'num_particulas': 30,
        'iteraciones': 100,
        'w': 0.7,
        'c1': 1.5,
        'c2': 1.5,
        'min_pos': -10,
        'max_pos': 10
    }
    
    # Lista de funciones a optimizar
    funciones = [
        ('Sphere', sphere),
        ('Rastrigin', rastrigin),
        ('Rosenbrock', rosenbrock),
        ('Ackley', ackley)
    ]
    
    # Ejecutar PSO para cada función
    for nombre, func in funciones:
        print(f"\n{'─' * 60}")
        print(f"Optimizando: {nombre}")
        print(f"{'─' * 60}")
        
        # Crear optimizador
        optimizer = PSO(func=func, **config)
        
        # Ejecutar optimización
        gbest, value, history = optimizer.run()
        
        # Mostrar resultados
        print(f"\nResultados:")
        print(f"  • Mejor posición: {[f'{x:.6f}' for x in gbest]}")
        print(f"  • Valor mínimo: {value:.6f}")
        print(f"  • Mejora total: {history[0]:.6f} → {history[-1]:.6f}")
        print(f"  • Convergencia: {((history[0] - history[-1]) / history[0] * 100):.2f}%")
    
    print("\n" + "=" * 60)
    print("Optimización completada")
    print("=" * 60)


if __name__ == "__main__":
    main()
