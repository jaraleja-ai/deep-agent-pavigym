# Deep Agent Pavigym

Deep Agent demo para Pavigym - Automatización con análisis contextual

## Inicio Rápido

### 1. Configuración

Crea un archivo `.env` en la raíz del proyecto:

```env
AZURE_OPENAI_ENDPOINT=https://tu-recurso.cognitiveservices.azure.com/
AZURE_OPENAI_API_KEY=tu-api-key-aqui
AZURE_OPENAI_DEPLOYMENT_NAME=tu-deployment
AZURE_OPENAI_API_VERSION=2024-12-01-preview
```

### 2. Instalación

```bash
pip install -e .
```

Para desarrollo con tests:
```bash
pip install -e ".[dev]"
```

### 3. Verificar Conexión con Azure

```bash
python scripts/verify_azure_model.py
```

Si todo está configurado correctamente, verás:
```
[OK] All checks passed! Your Azure OpenAI model is working correctly.
```

## Estructura del Proyecto

```
deep-agent-pavigy/
├── src/                    # Código fuente
│   ├── config/            # Configuración de Azure y servicios
│   ├── utils/             # Utilidades reutilizables
│   ├── agents/            # Agentes
│   ├── tools/             # Herramientas
│   └── prompts/           # Prompts del sistema
├── scripts/               # Scripts de utilidad y verificación
├── tests/                 # Tests automatizados
└── docs/                  # Documentación completa
```

## Documentación

La documentación completa está en la carpeta `docs/`:

- [**Guía de Azure OpenAI**](docs/azure-setup.md) - Configuración, módulos y solución de problemas
- [**Guía de Scripts**](docs/scripts-guide.md) - Documentación de scripts de verificación
- [**Índice de Documentación**](docs/README.md) - Navegación completa

## Scripts Útiles

### Verificación de Azure OpenAI

```bash
# Verificación estándar
python scripts/verify_azure_model.py

# Diagnóstico detallado
python scripts/diagnose_azure_config.py

# Encontrar versión de API compatible
python scripts/test_api_versions.py
```

## Tests

```bash
# Ejecutar todos los tests
pytest tests/ -v

# Tests de conexión Azure
pytest tests/test_azure_connection.py -v
```

## Uso Básico

```python
from src.config import load_azure_config
from src.utils import check_azure_model_health

# Cargar configuración
config = load_azure_config()

# Verificar salud del modelo
result = check_azure_model_health(config)

if result.success:
    print(f"Modelo disponible: {result.model}")
    print(f"Tiempo de respuesta: {result.response_time_ms:.2f}ms")
```

## Tecnologías

- Python 3.11+
- OpenAI SDK (Azure OpenAI)
- Pydantic (validación de datos)
- pytest (tests)

## Licencia

[Especificar licencia]

## Soporte

Para problemas de configuración de Azure OpenAI, consulta:
- [Guía de Azure OpenAI](docs/azure-setup.md)
- [Guía de Scripts](docs/scripts-guide.md)
