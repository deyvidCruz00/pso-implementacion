"""
Ejemplo completo de uso del algoritmo PSO.

Este script demuestra diferentes casos de uso y configuraciones
del algoritmo implementado.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pso import PSO
from functions import sphere, rastrigin, rosenbrock, ackley


def ejemplo_basico():
    """Ejemplo 1: Uso básico del algoritmo."""
    print("\n" + "="*60)
    print("EJEMPLO 1: USO BÁSICO")
    print("="*60)
    
    # Crear optimizador
    pso = PSO(func=sphere, dim=2, num_particulas=30, iteraciones=100)
    
    # Ejecutar
    gbest, valor, history = pso.run()
    
    # Mostrar resultados
    print(f"\n✅ Optimización completada")
    print(f"   Función: Sphere")
    print(f"   Mejor posición: [{gbest[0]:.4f}, {gbest[1]:.4f}]")
    print(f"   Valor mínimo: {valor:.6f}")
    print(f"   Iteraciones: {len(history)}")
    print(f"   Mejora: {history[0]:.2f} → {history[-1]:.6f}")


def ejemplo_comparacion():
    """Ejemplo 2: Comparar múltiples funciones."""
    print("\n" + "="*60)
    print("EJEMPLO 2: COMPARACIÓN DE FUNCIONES")
    print("="*60)
    
    funciones = [
        ('Sphere', sphere),
        ('Rastrigin', rastrigin),
        ('Rosenbrock', rosenbrock),
        ('Ackley', ackley)
    ]
    
    config = {
        'dim': 2,
        'num_particulas': 30,
        'iteraciones': 100,
        'w': 0.7,
        'c1': 1.5,
        'c2': 1.5
    }
    
    print(f"\n{'Función':<15} {'Valor Final':<15} {'Convergencia':<15}")
    print("-" * 45)
    
    for nombre, func in funciones:
        pso = PSO(func=func, **config)
        gbest, valor, history = pso.run()
        convergencia = (history[0] - history[-1]) / history[0] * 100
        
        print(f"{nombre:<15} {valor:<15.6f} {convergencia:<15.2f}%")


def ejemplo_ajuste_parametros():
    """Ejemplo 3: Ajustar parámetros para función difícil."""
    print("\n" + "="*60)
    print("EJEMPLO 3: AJUSTE DE PARÁMETROS")
    print("="*60)
    
    print("\nOptimizando Rastrigin con diferentes configuraciones...\n")
    
    configuraciones = [
        {'nombre': 'Básica', 'num_particulas': 20, 'iteraciones': 50, 'w': 0.5},
        {'nombre': 'Media', 'num_particulas': 30, 'iteraciones': 100, 'w': 0.7},
        {'nombre': 'Intensiva', 'num_particulas': 50, 'iteraciones': 150, 'w': 0.8},
    ]
    
    print(f"{'Config':<15} {'Partículas':<12} {'Iters':<8} {'w':<6} {'Resultado':<12}")
    print("-" * 60)
    
    for config in configuraciones:
        pso = PSO(
            func=rastrigin,
            dim=2,
            num_particulas=config['num_particulas'],
            iteraciones=config['iteraciones'],
            w=config['w'],
            c1=1.5,
            c2=1.5,
            min_pos=-5.12,
            max_pos=5.12
        )
        
        _, valor, _ = pso.run()
        
        print(f"{config['nombre']:<15} {config['num_particulas']:<12} "
              f"{config['iteraciones']:<8} {config['w']:<6.1f} {valor:<12.6f}")


def ejemplo_dimensiones():
    """Ejemplo 4: Probar en diferentes dimensiones."""
    print("\n" + "="*60)
    print("EJEMPLO 4: ESCALABILIDAD EN DIMENSIONES")
    print("="*60)
    
    print("\nOptimizando Sphere en diferentes dimensiones...\n")
    
    dimensiones = [2, 5, 10, 20]
    
    print(f"{'Dimensiones':<12} {'Partículas':<12} {'Iteraciones':<12} {'Resultado':<12}")
    print("-" * 50)
    
    for dim in dimensiones:
        # Ajustar número de partículas según dimensión
        num_particulas = 20 + (dim * 2)
        iteraciones = 100 + (dim * 5)
        
        pso = PSO(
            func=sphere,
            dim=dim,
            num_particulas=num_particulas,
            iteraciones=iteraciones
        )
        
        _, valor, _ = pso.run()
        
        print(f"{dim:<12} {num_particulas:<12} {iteraciones:<12} {valor:<12.6f}")


def ejemplo_estado():
    """Ejemplo 5: Consultar estado del algoritmo."""
    print("\n" + "="*60)
    print("EJEMPLO 5: CONSULTAR ESTADO DEL ALGORITMO")
    print("="*60)
    
    pso = PSO(func=sphere, dim=3, num_particulas=10, iteraciones=50)
    
    print("\n📊 Estado Inicial:")
    estado_inicial = pso.get_estado()
    print(f"   Dimensiones: {estado_inicial['dim']}")
    print(f"   Partículas: {estado_inicial['num_particulas']}")
    print(f"   gbest inicial: {estado_inicial['gbest_val']:.6f}")
    
    # Ejecutar
    gbest, valor, _ = pso.run()
    
    print("\n📊 Estado Final:")
    estado_final = pso.get_estado()
    print(f"   gbest final: {estado_final['gbest_val']:.6f}")
    print(f"   pbest promedio: {estado_final['pbest_promedio']:.6f}")
    print(f"   Mejor posición: {[f'{x:.4f}' for x in estado_final['gbest']]}")
    
    mejora = (estado_inicial['gbest_val'] - estado_final['gbest_val'])
    print(f"\n✅ Mejora absoluta: {mejora:.6f}")


def ejemplo_validacion():
    """Ejemplo 6: Validación con manejo de excepciones."""
    print("\n" + "="*60)
    print("EJEMPLO 6: VALIDACIÓN Y MANEJO DE ERRORES")
    print("="*60)
    
    from exceptions import DimensionError, InvalidParameterError
    
    print("\n⚠️  Probando validaciones...")
    
    # Test 1: Dimensión inválida
    try:
        pso = PSO(func=sphere, dim=0)
        print("❌ ERROR: Debería lanzar excepción")
    except DimensionError as e:
        print(f"✅ DimensionError capturado: {e}")
    
    # Test 2: Partículas inválidas
    try:
        pso = PSO(func=sphere, num_particulas=0)
        print("❌ ERROR: Debería lanzar excepción")
    except InvalidParameterError as e:
        print(f"✅ InvalidParameterError capturado: {e}")
    
    # Test 3: Iteraciones inválidas
    try:
        pso = PSO(func=sphere, iteraciones=-10)
        print("❌ ERROR: Debería lanzar excepción")
    except InvalidParameterError as e:
        print(f"✅ InvalidParameterError capturado: {e}")
    
    # Test 4: Configuración válida
    try:
        pso = PSO(func=sphere, dim=2, num_particulas=20, iteraciones=50)
        print("✅ Configuración válida aceptada")
    except Exception as e:
        print(f"❌ ERROR inesperado: {e}")


def ejemplo_reproducibilidad():
    """Ejemplo 7: Reproducibilidad con semilla."""
    print("\n" + "="*60)
    print("EJEMPLO 7: REPRODUCIBILIDAD")
    print("="*60)
    
    import random
    
    print("\n🔄 Ejecutando 2 veces con misma semilla...\n")
    
    resultados = []
    
    for i in range(2):
        random.seed(42)  # Semilla fija
        pso = PSO(func=sphere, dim=2, iteraciones=50)
        _, valor, _ = pso.run()
        resultados.append(valor)
        print(f"   Ejecución {i+1}: {valor:.10f}")
    
    if abs(resultados[0] - resultados[1]) < 1e-10:
        print("\n✅ Resultados idénticos - Reproducibilidad confirmada")
    else:
        print(f"\n⚠️  Diferencia: {abs(resultados[0] - resultados[1])}")


def main():
    """Ejecutar todos los ejemplos."""
    print("\n" + "🔥"*30)
    print("EJEMPLOS COMPLETOS DE USO - PSO")
    print("🔥"*30)
    
    try:
        ejemplo_basico()
        ejemplo_comparacion()
        ejemplo_ajuste_parametros()
        ejemplo_dimensiones()
        ejemplo_estado()
        ejemplo_validacion()
        ejemplo_reproducibilidad()
        
        print("\n" + "="*60)
        print("✅ TODOS LOS EJEMPLOS COMPLETADOS EXITOSAMENTE")
        print("="*60)
        print("\n💡 Tips:")
        print("   - Ajusta 'w' para balancear exploración/explotación")
        print("   - Usa más partículas para problemas difíciles")
        print("   - Aumenta iteraciones si no converge")
        print("   - Funciones multimodales necesitan más recursos")
        print()
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
