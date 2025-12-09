# DecoAgent

Asistente navideño que analiza la familia de un usuario (mascotas, niños, espacio, caos) y genera un plan de decoración personalizado utilizando un agente de IA.

## Estructura del Proyecto

```
DecoAgent/
├── backend/           # Backend en Python (FastAPI)
│   ├── app/          # Aplicación principal
│   │   ├── __init__.py
│   │   └── main.py
│   ├── agent/        # Lógica del agente de IA
│   │   ├── __init__.py
│   │   └── agent.py
│   └── requirements.txt
├── frontend/         # Interfaz de usuario
├── config/           # Configuración
│   ├── __init__.py
│   └── config.py
├── env.example       # Ejemplo de variables de entorno
└── README.md
```

## Configuración

1. Copia `env.example` a `.env` y completa las variables de Azure OpenAI
2. Instala las dependencias del backend: `pip install -r backend/requirements.txt`

## Desarrollo

El código está en inglés y la UI en español. El proyecto utiliza ramas de Git para el desarrollo.