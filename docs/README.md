# Documentación del Proyecto

Bienvenido a la documentación de deep-agent-pavigy.

## Índice

### Configuración y Setup
- [**Guía de Azure OpenAI**](azure-setup.md) - Configuración completa de Azure OpenAI, módulos creados y solución de problemas

### Scripts y Herramientas
- [**Guía de Scripts**](scripts-guide.md) - Documentación detallada de todos los scripts de verificación y diagnóstico

## Enlaces Rápidos

### Para empezar
1. Configura tu `.env` con las credenciales de Azure OpenAI
2. Ejecuta `python scripts/verify_azure_model.py` para verificar la conexión
3. Lee la [Guía de Azure OpenAI](azure-setup.md) para más detalles

### Solución de problemas
- Si hay errores de conexión: `python scripts/diagnose_azure_config.py`
- Si necesitas encontrar la versión de API compatible: `python scripts/test_api_versions.py`
- Consulta la sección "Solución de Problemas" en la [Guía de Scripts](scripts-guide.md)

## Estructura del Proyecto

```
deep-agent-pavigy/
├── docs/                        # 📚 Documentación
│   ├── README.md               # Índice de documentación
│   ├── azure-setup.md          # Guía de Azure OpenAI
│   └── scripts-guide.md        # Guía de scripts
├── src/                         # 📦 Código fuente
│   ├── config/                 # Configuración
│   ├── utils/                  # Utilidades
│   ├── agents/                 # Agentes
│   ├── tools/                  # Herramientas
│   └── prompts/                # Prompts del sistema
├── scripts/                     # 🔧 Scripts de utilidad
│   ├── verify_azure_model.py
│   ├── diagnose_azure_config.py
│   └── test_api_versions.py
├── tests/                       # 🧪 Tests
│   └── test_azure_connection.py
└── README.md                    # Readme principal del proyecto
```

## Contribuir

Para mantener la documentación organizada:

- Los archivos .md de documentación van en `docs/`
- El `README.md` principal va en la raíz
- Los READMEs específicos de carpetas van en esa carpeta (ej: `scripts/README.md`)
- Actualiza este índice cuando agregues nueva documentación
