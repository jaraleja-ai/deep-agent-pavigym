# Scripts de Verificación de Azure OpenAI

Este directorio contiene scripts para verificar y diagnosticar la conexión con Azure OpenAI.

## Scripts Disponibles

### 1. `verify_azure_model.py` - Verificación Estándar

Script principal para verificar que el modelo de Azure OpenAI funciona correctamente.

```bash
python scripts/verify_azure_model.py
```

**Qué hace:**
- Carga la configuración desde el archivo `.env`
- Valida que todas las variables de entorno necesarias estén presentes
- Envía un mensaje de prueba al modelo
- Muestra el tiempo de respuesta y la respuesta del modelo

**Salida exitosa:**
```
============================================================
Azure OpenAI Model Verification
============================================================

Loading configuration from .env file...
[OK] Configuration loaded successfully
  Endpoint: https://xxx.cognitiveservices.azure.com/...
  Deployment: copilot-chat-gpt-4o
  API Version: 2024-11-20
  API Key: 4cZ5...mfwd

Performing health check...
Sending test message to the model...

------------------------------------------------------------
[OK] Health check PASSED
  Model: gpt-4o
  Response time: 1234.56ms
  Response: Hello! I'm working correctly.
------------------------------------------------------------

[OK] All checks passed! Your Azure OpenAI model is working correctly.
```

### 2. `diagnose_azure_config.py` - Diagnóstico Detallado

Script de diagnóstico para identificar problemas de configuración.

```bash
python scripts/diagnose_azure_config.py
```

**Qué hace:**
- Muestra información detallada sobre la configuración
- Analiza el formato del endpoint
- Proporciona consejos de solución de problemas
- Sugiere correcciones si detecta problemas comunes

**Útil cuando:**
- El script de verificación falla
- Necesitas ver exactamente qué configuración se está usando
- Quieres verificar que el endpoint está formateado correctamente

## Configuración Requerida (.env)

Asegúrate de que tu archivo `.env` contenga estas variables:

```env
# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT=https://tu-recurso.cognitiveservices.azure.com/
AZURE_OPENAI_API_KEY=tu-api-key-aqui
AZURE_OPENAI_DEPLOYMENT_NAME=nombre-de-tu-deployment
AZURE_OPENAI_API_VERSION=2024-11-20
```

### Notas sobre el Endpoint

El `AZURE_OPENAI_ENDPOINT` puede estar en dos formatos:

**Formato 1: URL Base (Recomendado)**
```
AZURE_OPENAI_ENDPOINT=https://tu-recurso.cognitiveservices.azure.com/
```

**Formato 2: URL Completa**
```
AZURE_OPENAI_ENDPOINT=https://tu-recurso.cognitiveservices.azure.com/openai/deployments/modelo/chat/completions?api-version=2024-05-01-preview
```

Los scripts automáticamente extraen la URL base si usas el formato completo.

## Solución de Problemas

### Error: 404 Resource not found

**Posibles causas:**
1. **Nombre del deployment incorrecto**: Verifica en Azure Portal que `AZURE_OPENAI_DEPLOYMENT_NAME` coincida exactamente con el nombre del deployment
2. **API version no soportada**: Algunas versiones de API no son compatibles con todos los deployments
3. **Recurso no existe**: Verifica que el endpoint apunte a un recurso válido
4. **Firewall de Azure**: Tu IP podría estar bloqueada. Revisa las reglas de red en Azure Portal

**Soluciones:**
- Ejecuta `python scripts/diagnose_azure_config.py` para ver detalles
- Verifica el nombre del deployment en Azure Portal → Azure OpenAI → Deployments
- Prueba con diferentes versiones de API (ej: `2024-05-01-preview`, `2024-06-01`, `2024-11-20`)
- Verifica las reglas de red en Azure Portal → Networking

### Error: 401 Unauthorized

**Causa:** API key incorrecta o expirada

**Solución:**
- Verifica la API key en Azure Portal → Keys and Endpoint
- Regenera la clave si es necesario
- Asegúrate de copiar la clave completa sin espacios adicionales

### Error: Configuration error

**Causa:** Faltan variables de entorno en `.env`

**Solución:**
- Asegúrate de que el archivo `.env` existe en la raíz del proyecto
- Verifica que todas las variables requeridas estén presentes
- No uses comillas alrededor de los valores en el archivo `.env`

## Estructura del Código

Los scripts utilizan módulos reutilizables:

- `src/config/azure_config.py`: Carga y valida la configuración
- `src/utils/health_check.py`: Lógica de verificación del modelo
- `tests/test_azure_connection.py`: Tests automatizados

Esta estructura sigue las mejores prácticas de desarrollo Python:
- Separación de responsabilidades
- Código reutilizable
- Fácil de mantener y extender
- Incluye tests automatizados

## Tests Automatizados

Para ejecutar los tests:

```bash
pytest tests/test_azure_connection.py -v
```

Los tests verifican:
- Carga correcta de configuración
- Enmascaramiento seguro de API keys
- Validación de configuración
- Conexión exitosa con Azure OpenAI
