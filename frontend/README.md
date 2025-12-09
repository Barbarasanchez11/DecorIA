# DecoAgent Frontend

Frontend de DecoAgent construido con TypeScript.

## Instalación

```bash
npm install
```

## Desarrollo

Compilar TypeScript en modo watch:

```bash
npm run watch
```

O compilar una vez:

```bash
npm run build
```

## Uso

1. Compila el código TypeScript: `npm run build`
2. Abre `index.html` en el navegador
3. O usa un servidor local:
   ```bash
   python -m http.server 8080
   ```
   Y luego abre: http://localhost:8080

## Estructura

```
frontend/
├── src/
│   ├── app.ts       # Lógica principal de la aplicación
│   ├── api.ts       # Cliente API para comunicarse con el backend
│   └── types.ts     # Definiciones de tipos TypeScript
├── dist/            # Archivos compilados (generados)
├── index.html       # HTML principal
├── styles.css       # Estilos CSS
├── package.json      # Dependencias y scripts
└── tsconfig.json    # Configuración de TypeScript
```

## Requisitos

- Node.js y npm
- Backend corriendo en http://localhost:8000

