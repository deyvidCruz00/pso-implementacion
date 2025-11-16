"""
Script de visualización para resultados de PSO.

Este módulo proporciona herramientas para visualizar:
- Convergencia del algoritmo
- Comparación entre funciones
- Trayectorias de partículas (2D)
- Análisis de parámetros
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
from pso import PSO
from functions import sphere, rastrigin, rosenbrock, ackley


def graficar_convergencia(history, titulo="Convergencia PSO", guardar=None):
    """
    Grafica la convergencia del algoritmo.
    
    Args:
        history: Lista de valores gbest por iteración
        titulo: Título de la gráfica
        guardar: Ruta para guardar la imagen (opcional)
    """
    plt.figure(figsize=(10, 6))
    plt.plot(history, linewidth=2, color='#2E86AB')
    plt.xlabel('Iteración', fontsize=12)
    plt.ylabel('Mejor Valor (gbest)', fontsize=12)
    plt.title(titulo, fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    if guardar:
        plt.savefig(guardar, dpi=300, bbox_inches='tight')
        print(f"✅ Gráfica guardada en: {guardar}")
    
    plt.show()


def comparar_funciones(funciones, config, guardar=None):
    """
    Compara convergencia de múltiples funciones.
    
    Args:
        funciones: Lista de tuplas (nombre, función)
        config: Diccionario con configuración de PSO
        guardar: Ruta para guardar la imagen (opcional)
    """
    plt.figure(figsize=(12, 8))
    
    colores = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D']
    
    for idx, (nombre, func) in enumerate(funciones):
        pso = PSO(func=func, **config)
        _, _, history = pso.run()
        
        plt.plot(history, label=nombre, linewidth=2, 
                color=colores[idx % len(colores)])
    
    plt.xlabel('Iteración', fontsize=12)
    plt.ylabel('Mejor Valor (gbest)', fontsize=12)
    plt.title('Comparación de Convergencia por Función', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.yscale('log')  # Escala logarítmica para mejor visualización
    plt.tight_layout()
    
    if guardar:
        plt.savefig(guardar, dpi=300, bbox_inches='tight')
        print(f"✅ Comparación guardada en: {guardar}")
    
    plt.show()


def graficar_superficie_2d(func, gbest, min_pos=-10, max_pos=10, 
                          num_points=100, guardar=None):
    """
    Grafica la superficie de una función 2D y el óptimo encontrado.
    
    Args:
        func: Función objetivo
        gbest: Mejor posición encontrada [x, y]
        min_pos: Límite inferior
        max_pos: Límite superior
        num_points: Resolución de la malla
        guardar: Ruta para guardar la imagen (opcional)
    """
    # Crear malla
    x = np.linspace(min_pos, max_pos, num_points)
    y = np.linspace(min_pos, max_pos, num_points)
    X, Y = np.meshgrid(x, y)
    
    # Evaluar función
    Z = np.zeros_like(X)
    for i in range(num_points):
        for j in range(num_points):
            Z[i, j] = func([X[i, j], Y[i, j]])
    
    # Crear figura
    fig = plt.figure(figsize=(14, 6))
    
    # Subplot 1: Contorno
    ax1 = fig.add_subplot(121)
    contour = ax1.contourf(X, Y, Z, levels=30, cmap='viridis')
    ax1.plot(gbest[0], gbest[1], 'r*', markersize=20, label='Óptimo encontrado')
    ax1.plot(0, 0, 'wx', markersize=15, label='Óptimo teórico', markeredgewidth=2)
    ax1.set_xlabel('x₁', fontsize=12)
    ax1.set_ylabel('x₂', fontsize=12)
    ax1.set_title('Mapa de Contorno', fontsize=13, fontweight='bold')
    ax1.legend()
    plt.colorbar(contour, ax=ax1)
    
    # Subplot 2: Superficie 3D
    ax2 = fig.add_subplot(122, projection='3d')
    surf = ax2.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
    ax2.scatter([gbest[0]], [gbest[1]], [func(gbest)], 
               color='red', s=100, label='Óptimo encontrado')
    ax2.set_xlabel('x₁', fontsize=11)
    ax2.set_ylabel('x₂', fontsize=11)
    ax2.set_zlabel('f(x)', fontsize=11)
    ax2.set_title('Superficie 3D', fontsize=13, fontweight='bold')
    plt.colorbar(surf, ax=ax2, shrink=0.5)
    
    plt.tight_layout()
    
    if guardar:
        plt.savefig(guardar, dpi=300, bbox_inches='tight')
        print(f"✅ Superficie guardada en: {guardar}")
    
    plt.show()


def analisis_parametros(func, param_name, param_values, config_base, guardar=None):
    """
    Analiza el impacto de un parámetro en la convergencia.
    
    Args:
        func: Función objetivo
        param_name: Nombre del parámetro a variar
        param_values: Lista de valores a probar
        config_base: Configuración base
        guardar: Ruta para guardar la imagen (opcional)
    """
    plt.figure(figsize=(12, 8))
    
    resultados = []
    
    for valor in param_values:
        config = config_base.copy()
        config[param_name] = valor
        
        pso = PSO(func=func, **config)
        _, valor_final, history = pso.run()
        
        plt.plot(history, label=f'{param_name}={valor}', linewidth=2, alpha=0.8)
        resultados.append(valor_final)
    
    plt.xlabel('Iteración', fontsize=12)
    plt.ylabel('Mejor Valor (gbest)', fontsize=12)
    plt.title(f'Impacto de {param_name} en Convergencia', 
             fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.yscale('log')
    plt.tight_layout()
    
    if guardar:
        plt.savefig(guardar, dpi=300, bbox_inches='tight')
        print(f"✅ Análisis de parámetros guardado en: {guardar}")
    
    plt.show()
    
    # Imprimir resumen
    print(f"\n{'='*50}")
    print(f"Análisis de {param_name}")
    print(f"{'='*50}")
    for valor, resultado in zip(param_values, resultados):
        print(f"{param_name} = {valor:6.2f} → Valor final: {resultado:.6f}")
    print(f"{'='*50}\n")


def dashboard_completo(guardar=None):
    """
    Crea un dashboard completo con múltiples visualizaciones.
    
    Args:
        guardar: Ruta para guardar la imagen (opcional)
    """
    # Configuración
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
    
    funciones = [
        ('Sphere', sphere),
        ('Rastrigin', rastrigin),
        ('Rosenbrock', rosenbrock),
        ('Ackley', ackley)
    ]
    
    # Crear figura con subplots
    fig = plt.figure(figsize=(16, 10))
    gs = GridSpec(2, 2, figure=fig)
    
    colores = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D']
    
    for idx, (nombre, func) in enumerate(funciones):
        ax = fig.add_subplot(gs[idx // 2, idx % 2])
        
        # Ejecutar PSO
        pso = PSO(func=func, **config)
        gbest, valor_final, history = pso.run()
        
        # Graficar convergencia
        ax.plot(history, linewidth=2, color=colores[idx])
        ax.set_xlabel('Iteración', fontsize=10)
        ax.set_ylabel('gbest', fontsize=10)
        ax.set_title(f'{nombre}\nValor final: {valor_final:.6f}', 
                    fontsize=12, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.set_yscale('log')
    
    plt.suptitle('Dashboard PSO - Comparación de Funciones Benchmark', 
                 fontsize=16, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    if guardar:
        plt.savefig(guardar, dpi=300, bbox_inches='tight')
        print(f"✅ Dashboard guardado en: {guardar}")
    
    plt.show()


def main():
    """Función principal para demostraciones."""
    
    print("=" * 60)
    print("VISUALIZACIÓN DE RESULTADOS PSO")
    print("=" * 60)
    print()
    
    # Configuración estándar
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
    
    # 1. Convergencia simple
    print("1️⃣  Generando gráfica de convergencia...")
    pso = PSO(func=sphere, **config)
    gbest, valor, history = pso.run()
    graficar_convergencia(history, "Convergencia en Función Sphere")
    
    # 2. Comparación de funciones
    print("\n2️⃣  Comparando funciones...")
    funciones = [
        ('Sphere', sphere),
        ('Rastrigin', rastrigin),
        ('Rosenbrock', rosenbrock),
        ('Ackley', ackley)
    ]
    comparar_funciones(funciones, config)
    
    # 3. Superficie 2D
    print("\n3️⃣  Graficando superficie 2D...")
    pso_sphere = PSO(func=sphere, **config)
    gbest_sphere, _, _ = pso_sphere.run()
    graficar_superficie_2d(sphere, gbest_sphere)
    
    # 4. Análisis de parámetros
    print("\n4️⃣  Analizando impacto de inercia (w)...")
    config_analisis = config.copy()
    config_analisis['iteraciones'] = 80
    analisis_parametros(
        sphere, 
        'w', 
        [0.3, 0.5, 0.7, 0.9],
        config_analisis
    )
    
    # 5. Dashboard completo
    print("\n5️⃣  Generando dashboard completo...")
    dashboard_completo()
    
    print("\n" + "=" * 60)
    print("✅ Visualizaciones completadas")
    print("=" * 60)


if __name__ == "__main__":
    main()
