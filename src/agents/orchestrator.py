"""
Orchestrator Agent - Cerebro central del sistema
"""

import os
import json
from typing import Dict, List, Optional
from openai import AzureOpenAI
from dotenv import load_dotenv

from src.prompts.system_prompts import ORCHESTRATOR_PROMPT
from src.tools.order_tools import TOOLS_METADATA, TOOLS_MAP

# Cargar variables de entorno
load_dotenv()


class OrchestratorAgent:
    """
    Agent principal que coordina el análisis de pedidos excepcionales.
    
    En esta Iteración 1, es simple:
    - Recibe un pedido
    - Usa tools para obtener información
    - Decide quién debe aprobar
    
    En iteraciones futuras añadiremos:
    - Delegación a sub-agents
    - Sistema de memoria
    - Análisis contextual rico
    """
    
    def __init__(self):
        """Inicializa el cliente de Azure OpenAI"""
        self.client = AzureOpenAI(
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
        )
        self.deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        
        # Historial de conversación con el LLM
        self.messages = [
            {"role": "system", "content": ORCHESTRATOR_PROMPT}
        ]
    
    def analyze_order(self, order_id: str) -> Dict:
        """
        Analiza un pedido y determina el proceso de aprobación.
        
        Args:
            order_id: ID del pedido a analizar
            
        Returns:
            Dict con la decisión y recomendaciones
        """
        print(f"\n{'='*60}")
        print(f"🤖 ORCHESTRATOR: Analizando pedido {order_id}")
        print(f"{'='*60}\n")
        
        # Prompt inicial para el agente
        user_message = f"""
        Analiza el pedido {order_id} y determina quién debe aprobarlo.
        
        Pasos:
        1. Obtén los datos del pedido usando get_order_data
        2. Verifica el nivel de aprobación necesario con get_approval_level
        3. Proporciona una recomendación clara
        """
        
        self.messages.append({"role": "user", "content": user_message})
        
        # Loop de agentic behavior: el LLM puede llamar tools múltiples veces
        max_iterations = 5
        iteration = 0
        
        while iteration < max_iterations:
            iteration += 1
            print(f"🔄 Iteración {iteration}/{max_iterations}")
            
            # Llamar al LLM
            response = self.client.chat.completions.create(
                model=self.deployment,
                messages=self.messages,
                tools=TOOLS_METADATA,
                tool_choice="auto"  # El LLM decide si usar tools o responder
            )
            
            assistant_message = response.choices[0].message
            
            # ¿El LLM quiere usar tools?
            if assistant_message.tool_calls:
                # Añadir el mensaje del assistant al historial
                self.messages.append({
                    "role": "assistant",
                    "content": assistant_message.content,
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": tc.type,
                            "function": {
                                "name": tc.function.name,
                                "arguments": tc.function.arguments
                            }
                        }
                        for tc in assistant_message.tool_calls
                    ]
                })
                
                # Ejecutar cada tool que el LLM pidió
                for tool_call in assistant_message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)
                    
                    print(f"  🔧 Llamando tool: {function_name}({function_args})")
                    
                    # Ejecutar la tool
                    try:
                        function_to_call = TOOLS_MAP[function_name]
                        result = function_to_call(**function_args)
                        
                        print(f"  ✅ Resultado: {json.dumps(result, indent=2, ensure_ascii=False)}\n")
                        
                        # Añadir el resultado al historial
                        self.messages.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "name": function_name,
                            "content": json.dumps(result, ensure_ascii=False)
                        })
                    except Exception as e:
                        print(f"  ❌ Error ejecutando {function_name}: {e}\n")
                        self.messages.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "name": function_name,
                            "content": f"Error: {str(e)}"
                        })
                
                # Continuar el loop - el LLM procesará los resultados
                continue
            
            # Si no hay tool calls, el LLM ha terminado
            if assistant_message.content:
                print(f"\n{'='*60}")
                print("💡 RECOMENDACIÓN FINAL:")
                print(f"{'='*60}\n")
                print(assistant_message.content)
                print(f"\n{'='*60}\n")
                
                return {
                    "order_id": order_id,
                    "recommendation": assistant_message.content,
                    "iterations": iteration
                }
            
            # Si llegamos aquí sin content ni tool_calls, algo raro pasó
            break
        
        return {
            "order_id": order_id,
            "error": "Max iterations reached without conclusion",
            "iterations": iteration
        }
    
    def analyze_all_pending(self) -> List[Dict]:
        """
        Analiza todos los pedidos pendientes de aprobación.
        
        Returns:
            Lista de recomendaciones para cada pedido
        """
        print("\n" + "="*60)
        print("📋 ANALIZANDO TODOS LOS PEDIDOS PENDIENTES")
        print("="*60 + "\n")
        
        # Usar la tool para listar pedidos
        from src.tools.order_tools import list_pending_orders
        pending = list_pending_orders()
        
        print(f"Encontrados {len(pending)} pedidos pendientes:\n")
        for order in pending:
            print(f"  • {order['order_id']} - {order['client_name']} - {order['amount']}€")
        
        print("\n")
        
        results = []
        for order in pending:
            result = self.analyze_order(order['order_id'])
            results.append(result)
        
        return results