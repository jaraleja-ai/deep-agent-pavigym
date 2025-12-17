"""
Demo de Deep Agent para Pavigym - Iteración 1
Análisis básico de pedidos sin anticipo del 25%
"""

from src.agents.orchestrator import OrchestratorAgent


def demo_single_order():
    """Demo: Analizar un pedido específico"""
    print("\n" + "🚀 "*30)
    print("DEMO ITERACIÓN 1: ANÁLISIS DE PEDIDO INDIVIDUAL")
    print("🚀 "*30 + "\n")
    
    agent = OrchestratorAgent()
    
    # Analizar el caso de "Deportes Municipal S.L."
    result = agent.analyze_order("45821")
    
    print("\n✅ Análisis completado")
    print(f"Iteraciones necesarias: {result['iterations']}")


def demo_all_orders():
    """Demo: Analizar todos los pedidos pendientes"""
    print("\n" + "🚀 "*30)
    print("DEMO ITERACIÓN 1: ANÁLISIS DE TODOS LOS PEDIDOS")
    print("🚀 "*30 + "\n")
    
    agent = OrchestratorAgent()
    results = agent.analyze_all_pending()
    
    print("\n" + "="*60)
    print("📊 RESUMEN")
    print("="*60)
    print(f"\nTotal de pedidos analizados: {len(results)}")
    print("\n✅ Demo completada")


if __name__ == "__main__":
    # Puedes elegir qué demo ejecutar:
    
    # Opción 1: Analizar un solo pedido (más detallado)
    demo_single_order()
    
    # Opción 2: Analizar todos los pedidos (comentar opción 1)
    # demo_all_orders()