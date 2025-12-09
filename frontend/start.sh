#!/bin/bash

# Compile TypeScript
echo "🔨 Compilando TypeScript..."
npm run build

# Start server
echo "🚀 Iniciando servidor en http://localhost:8080"
echo "📝 Abre tu navegador en: http://localhost:8080"
echo ""
echo "Presiona Ctrl+C para detener el servidor"
python3 -m http.server 8080

