# Azure OpenAI - Guía de Configuración y Verificación

## Resumen

Se ha creado una estructura completa y bien organizada para verificar y diagnosticar la conexión con Azure OpenAI, siguiendo las mejores prácticas de desarrollo Python.

## Estructura Creada

```
deep-agent-pavigy/
├── src/
│   ├── config/
│   │   ├── __init__.py
│   │   └── azure_config.py          # Gestión de configuración Azure
│   └── utils/
│       ├── __init__.py
│       └── health_check.py          # Lógica de verificación del modelo
├── scripts/
│   ├── README.md                     # Documentación de scripts
│   ├── verify_azure_model.py        # Script principal de verificación
│   ├── diagnose_azure_config.py     # Diagnóstico detallado
│   └── test_api_versions.py         # Prueba de versiones de API
├── tests/
│   ├── __init__.py
│   └── test_azure_connection.py     # Tests automatizados con pytest
└── .env                              # Configuración (ya existente)
```

## Uso Rápido

### Verificación Estándar

```bash
python scripts/verify_azure_model.py
```

Este es el script principal que debes usar regularmente para verificar que tu modelo de Azure OpenAI funciona correctamente.

### Diagnóstico de Problemas

Si algo falla, usa el script de diagnóstico:

```bash
python scripts/diagnose_azure_config.py
```

### Encontrar Versión de API Compatible

Si cambias de deployment o tienes problemas de conectividad:

```bash
python scripts/test_api_versions.py
```

## Configuración (.env)

Tu archivo `.env` debe contener:

```env
# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT=https://copilot-llm-resource.cognitiveservices.azure.com/
AZURE_OPENAI_API_KEY=tu-api-key-aqui
AZURE_OPENAI_DEPLOYMENT_NAME=copilot-chat-gpt-4o
AZURE_OPENAI_API_VERSION=2024-12-01-preview
```

**Nota:** El endpoint puede ser la URL completa o solo la URL base. Los scripts automáticamente extraen la base si es necesario.

## Módulos Reutilizables

### `src/config/azure_config.py`

Módulo para cargar y validar la configuración de Azure OpenAI.

```python
from src.config import load_azure_config

# Cargar configuración desde .env
config = load_azure_config()

print(f"Endpoint: {config.endpoint}")
print(f"Deployment: {config.deployment_name}")
print(f"API Key (masked): {config.masked_api_key}")
```

**Características:**
- Validación automática de variables requeridas
- Enmascaramiento seguro de API keys para logging
- Errores claros si falta configuración

### `src/utils/health_check.py`

Utilidad para verificar la salud del modelo de Azure OpenAI.

```python
from src.config import load_azure_config
from src.utils import check_azure_model_health

config = load_azure_config()
result = check_azure_model_health(config)

if result.success:
    print(f"[OK] Model: {result.model}")
    print(f"Response time: {result.response_time_ms:.2f}ms")
    print(f"Response: {result.response_text}")
else:
    print(f"[ERROR] {result.error_message}")
```

**Características:**
- Medición automática de tiempo de respuesta
- Manejo robusto de errores
- Resultados estructurados fáciles de usar
- Timeout configurable

## Tests Automatizados

Ejecutar todos los tests:

```bash
pytest tests/test_azure_connection.py -v
```

Ejecutar un test específico:

```bash
pytest tests/test_azure_connection.py::TestAzureHealthCheck::test_health_check_success -v
```

Los tests verifican:
- Carga correcta de configuración
- Validación de parámetros
- Conexión exitosa con Azure
- Enmascaramiento de API keys

## Mejores Prácticas Implementadas

### 1. Separación de Responsabilidades
- `config/`: Gestión de configuración
- `utils/`: Utilidades reutilizables
- `scripts/`: Scripts ejecutables
- `tests/`: Tests automatizados

### 2. Código Reutilizable
Los módulos en `src/` pueden importarse y usarse en cualquier parte del proyecto:

```python
# En tu código principal
from src.config import load_azure_config
from src.utils import check_azure_model_health

config = load_azure_config()
result = check_azure_model_health(config)
```

### 3. Manejo Seguro de Credenciales
- API keys nunca se muestran completas en logs
- Método `masked_api_key` para logging seguro
- Variables de entorno para credenciales

### 4. Documentación Completa
- Docstrings en todos los módulos y funciones
- README con ejemplos de uso
- Comentarios en código complejo

### 5. Manejo Robusto de Errores
- Validación de configuración al inicio
- Mensajes de error claros y accionables
- Sugerencias de solución en caso de fallos

### 6. Tests Automatizados
- Tests con pytest
- Cobertura de casos principales
- Fácil integración en CI/CD

## Integración en tu Código

Para usar la verificación de Azure en tu código principal:

```python
# main.py o donde necesites
from src.config import load_azure_config
from src.utils import check_azure_model_health

def main():
    # Cargar configuración
    config = load_azure_config()

    # Verificar que el modelo funciona antes de usarlo
    health = check_azure_model_health(config)
    if not health.success:
        print(f"Error: El modelo no está disponible: {health.error_message}")
        return

    # Tu código aquí...
    from openai import AzureOpenAI

    client = AzureOpenAI(
        api_key=config.api_key,
        api_version=config.api_version,
        azure_endpoint=config.endpoint.split("/openai/")[0] + "/",
    )

    # Usar el cliente...
```

## Solución al Problema Inicial

El error inicial (404 Resource not found) se debió a que la versión de API `2024-11-20` no era compatible con el deployment. El script `test_api_versions.py` identificó que `2024-12-01-preview` funciona correctamente.

**Versiones de API compatibles encontradas:**
- 2024-12-01-preview (Recomendada)
- 2024-10-21
- 2024-08-01-preview
- 2024-06-01
- 2024-05-01-preview
- 2024-04-01-preview
- 2024-02-15-preview
- 2023-12-01-preview

## Próximos Pasos

1. Ejecuta regularmente `python scripts/verify_azure_model.py` para verificar la conexión
2. Si cambias de deployment, ejecuta `python scripts/test_api_versions.py` para encontrar la versión compatible
3. Integra los módulos `src/config` y `src/utils` en tu código principal
4. Ejecuta los tests con `pytest` antes de hacer cambios importantes
5. Consulta `scripts/README.md` para más detalles sobre cada script

## Soporte

Si tienes problemas:

1. Ejecuta el script de diagnóstico: `python scripts/diagnose_azure_config.py`
2. Revisa la documentación en `scripts/README.md`
3. Verifica tu configuración en Azure Portal
4. Comprueba que tu IP no esté bloqueada por el firewall de Azure
