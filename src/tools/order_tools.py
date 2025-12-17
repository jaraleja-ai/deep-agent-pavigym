"""
Tools (herramientas) que los agentes pueden usar para obtener información
"""

import json
from pathlib import Path
from typing import Dict, Optional


def get_order_data(order_id: str) -> Dict:
    """
    Obtiene los datos de un pedido por su ID.
    
    Esta es una tool básica que simula acceso a AX 2012.
    En producción, esto haría una query real a la base de datos o API.
    
    Args:
        order_id: ID del pedido a buscar
        
    Returns:
        Dict con información completa del pedido
        
    Raises:
        ValueError: Si el pedido no existe
    """
    # Leer datos mock
    data_path = Path(__file__).parent.parent.parent / "data" / "mock_orders.json"
    
    with open(data_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Buscar el pedido
    for order in data['orders']:
        if order['order_id'] == order_id:
            return order
    
    raise ValueError(f"Pedido {order_id} no encontrado")


def list_pending_orders() -> list[Dict]:
    """
    Lista todos los pedidos pendientes que requieren aprobación.
    
    Returns:
        Lista de pedidos con anticipo menor al 25%
    """
    data_path = Path(__file__).parent.parent.parent / "data" / "mock_orders.json"
    
    with open(data_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Filtrar pedidos que necesitan aprobación
    pending = [
        order for order in data['orders']
        if order['advance_payment_percent'] < order['required_advance_percent']
        and order['status'] == 'pending'
    ]
    
    return pending


def get_approval_level(amount: float) -> str:
    """
    Determina el nivel de aprobación necesario según el importe.
    
    Args:
        amount: Importe del pedido en euros
        
    Returns:
        Código del aprobador: 'EG', 'APC/PT', o 'JM'
    """
    if amount <= 10000:
        return "EG"
    elif amount <= 20000:
        return "APC/PT"
    else:
        return "JM"


# Metadata de las tools para function calling
# Esto es lo que el LLM ve cuando decide qué tool usar

TOOLS_METADATA = [
    {
        "type": "function",
        "function": {
            "name": "get_order_data",
            "description": "Obtiene información detallada de un pedido específico por su ID",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "El ID del pedido a consultar (ej: '45821')"
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_pending_orders",
            "description": "Lista todos los pedidos pendientes que requieren aprobación por falta de anticipo",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_approval_level",
            "description": "Determina quién debe aprobar un pedido según su importe",
            "parameters": {
                "type": "object",
                "properties": {
                    "amount": {
                        "type": "number",
                        "description": "Importe del pedido en euros"
                    }
                },
                "required": ["amount"]
            }
        }
    }
]


# Mapping para ejecutar las tools
TOOLS_MAP = {
    "get_order_data": get_order_data,
    "list_pending_orders": list_pending_orders,
    "get_approval_level": get_approval_level
}