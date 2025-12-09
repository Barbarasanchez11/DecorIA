#!/usr/bin/env bash
set -euo pipefail

# Script para crear los archivos starter del frontend y pushear a init-frontend-mvp
# Uso:
# 1) Coloca este archivo en la raíz del repo (Barbarasanchez11/DecorIA)
# 2) Ejecuta: chmod +x scripts/init_frontend_mvp.sh
# 3) Ejecuta: ./scripts/init_frontend_mvp.sh
#
# Nota: configura git user.name y git user.email antes de ejecutar para que los commits sean tuyos:
# git config user.name "Tu Nombre"
# git config user.email "tu.email@ejemplo.com"

BRANCH="init-frontend-mvp"

echo "1) Verificando que estás en la raíz del repo..."
if [ ! -d ".git" ]; then
  echo "ERROR: No encontré un repo git en el directorio actual. Clona el repo y vuelve a ejecutar el script."
  echo "git clone git@github.com:Barbarasanchez11/DecorIA.git && cd DecorIA"
  exit 1
fi

echo "2) Fetch remoto..."
git fetch origin

# Si la rama remota existe, comprobamos y la usamos; si no existe, la creamos desde main
if git ls-remote --heads origin "${BRANCH}" | grep -q "${BRANCH}"; then
  echo "Rama remota ${BRANCH} encontrada. Cambiando a esa rama y pull..."
  git checkout "${BRANCH}"
  git pull origin "${BRANCH}"
else
  echo "Rama remota ${BRANCH} no encontrada. Creando rama local ${BRANCH} desde main..."
  # Aseguramos tener main actualizado
  if git show-ref --verify --quiet refs/heads/main; then
    git checkout main
    git pull origin main || true
  else
    # si no existe main local, creamos desde origin/main si existe
    if git ls-remote --heads origin main | grep -q main; then
      git checkout -b main origin/main
    fi
  fi
  git checkout -b "${BRANCH}"
fi

echo "3) Creando estructura de archivos..."
# Crear directorios
mkdir -p src/components/Canvas
mkdir -p src/pages
mkdir -p .github/workflows
mkdir -p scripts

# README.md
cat > README.md <<'EOF'
# DecorIA - Frontend (Starter)

Descripción:
- Frontend para "Decorador de Casas Navideñas" (DecorIA).
- Stack MVP: React + TypeScript + Vite + Tailwind + react-konva.

Cómo usar (desarrollo local):
1. Clona el repo y cambia a la rama init-frontend-mvp:
   - git clone git@github.com:Barbarasanchez11/DecorIA.git
   - cd DecorIA
   - git fetch origin
   - git checkout init-frontend-mvp

2. Instala dependencias:
   - npm install

3. Ejecuta el servidor de desarrollo:
   - npm run dev

4. Ejecuta tests:
   - npm run test

Notas:
- Estos archivos son un punto de partida. Revisa src/ y la configuración para adaptarla a las necesidades del equipo.
- Si quieres que yo empuje estos archivos automáticamente, confirma y lo hago.
EOF

# package.json
cat > package.json <<'EOF'
{
  "name": "decoria-frontend",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "storybook": "storybook dev -p 6006",
    "build-storybook": "storybook build",
    "test": "vitest",
    "lint": "eslint . --ext .ts,.tsx",
    "format": "prettier --write ."
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.14.0",
    "zustand": "^4.4.0",
    "konva": "^9.2.1",
    "react-konva": "^18.0.0",
    "axios": "^1.4.0"
  },
  "devDependencies": {
    "typescript": "^5.5.0",
    "vite": "^5.0.0",
    "tailwindcss": "^4.0.0",
    "postcss": "^8.0.0",
    "autoprefixer": "^10.0.0",
    "eslint": "^8.0.0",
    "prettier": "^2.0.0",
    "vitest": "^1.0.0",
    "storybook": "^7.0.0"
  }
}
EOF

# vite.config.ts
cat > vite.config.ts <<'EOF'
// Vite config mínimo con React
// Comentarios: Vite es el dev server/bundler. Aquí puedes añadir alias y proxy para el backend IA.
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173
  }
})
EOF

# tsconfig.json
cat > tsconfig.json <<'EOF'
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "lib": ["DOM", "ES2022"],
    "jsx": "react-jsx",
    "moduleResolution": "Node",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "baseUrl": "./",
    "paths": {
      "@/*": ["src/*"]
    }
  },
  "include": ["src"],
  "exclude": ["node_modules", "dist"]
}
EOF

# .gitignore
cat > .gitignore <<'EOF'
# Ignorar node_modules y builds
node_modules
dist
.env
.vscode
.idea
.DS_Store
EOF

# tailwind.config.cjs
cat > tailwind.config.cjs <<'EOF'
// Configuración mínima de Tailwind
module.exports = {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      // Aquí definimos tokens navideños si lo deseas
      colors: {
        'navy-night': '#0F1724',
        'christmas-red': '#C62828',
        'pine-green': '#1B5E20',
        'gold': '#D4AF37'
      }
    }
  },
  plugins: []
}
EOF

# postcss.config.cjs
cat > postcss.config.cjs <<'EOF'
module.exports = {
  plugins: {
    tailwindcss: {},
    autoprefixer: {}
  }
}
EOF

# src/main.tsx
cat > src/main.tsx <<'EOF'
// Punto de entrada de la app
// Comentario: monta React en el DOM y carga estilos globales.
import React from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import App from './App'
import './index.css'

const container = document.getElementById('root')
if (container) {
  const root = createRoot(container)
  root.render(
    <React.StrictMode>
      <BrowserRouter>
        <App />
      </BrowserRouter>
    </React.StrictMode>
  )
}
EOF

# src/App.tsx
cat > src/App.tsx <<'EOF'
// App principal con layout básico
// Comentarios: Aquí definimos rutas y el layout inicial (header/nav).
import React from 'react'
import { Routes, Route, Link } from 'react-router-dom'
import Home from './pages/Home'
import Editor from './pages/Editor'

export default function App(): JSX.Element {
  return (
    <div className="min-h-screen bg-gradient-to-b from-[#0F1724] to-[#081028] text-white">
      <header className="p-4 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 bg-red-600 rounded-full flex items-center justify-center">🎄</div>
          <h1 className="text-xl font-semibold">DecorIA</h1>
        </div>
        <nav className="space-x-4">
          <Link to="/" className="text-sm opacity-90">Inicio</Link>
          <Link to="/editor/new" className="text-sm opacity-90">Editor</Link>
        </nav>
      </header>

      <main className="p-4">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/editor/:projectId" element={<Editor />} />
          <Route path="/editor/new" element={<Editor />} />
        </Routes>
      </main>
    </div>
  )
}
EOF

# src/pages/Home.tsx
cat > src/pages/Home.tsx <<'EOF'
// Página Home simple
// Comentarios: reemplaza con la UI final; sirve como ejemplo para rutas.
import React from 'react'
import { Link } from 'react-router-dom'

export default function Home() {
  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Bienvenido a DecorIA</h2>
      <p className="mb-4">Crea y decora tu casa navideña con IA.</p>
      <Link to="/editor/new" className="px-4 py-2 bg-green-600 rounded">Crear nuevo proyecto</Link>
    </div>
  )
}
EOF

# src/pages/Editor.tsx
cat > src/pages/Editor.tsx <<'EOF'
// Página Editor - contenedor del canvas y paneles
// Comentarios: aquí se compondrán Canvas, AssetLibrary y AiControls.
import React from 'react'
import Canvas from '../components/Canvas/Canvas'

export default function Editor(): JSX.Element {
  return (
    <div className="grid grid-cols-12 gap-4">
      {/* Left panel */}
      <aside className="col-span-3 bg-white/5 rounded p-3">
        <h3 className="font-semibold mb-2">Assets</h3>
        {/* AssetLibrary irá aquí */}
      </aside>

      {/* Canvas central */}
      <section className="col-span-6">
        <Canvas />
      </section>

      {/* Right panel */}
      <aside className="col-span-3 bg-white/5 rounded p-3">
        <h3 className="font-semibold mb-2">Propiedades</h3>
        {/* AiControls y propiedades del objeto seleccionado */}
      </aside>
    </div>
  )
}
EOF

# src/index.css
cat > src/index.css <<'EOF'
/* Tailwind base + custom styles
   Comentarios: importa las utilidades de Tailwind y define estilos globales.
*/
@tailwind base;
@tailwind components;
@tailwind utilities;

/* Ejemplo: fondo sutil de nieve (puedes cambiarlo por canvas animado) */
body {
  background-image: linear-gradient(180deg, rgba(15,23,36,0.6), rgba(8,16,40,0.6));
}
EOF

# src/components/Canvas/Canvas.tsx
cat > src/components/Canvas/Canvas.tsx <<'EOF'
// Lienzo básico usando react-konva
// Comentarios largos y educativos para que entiendas cada parte.
// - Stage: contenedor principal
// - Layer: capas dentro del stage
// - Shapes (Rect, Image, Group): elementos a manipular
import React, { useRef, useEffect } from 'react'
import { Stage, Layer, Rect, Group } from 'react-konva'

type CanvasProps = {
  width?: number
  height?: number
}

export default function Canvas({ width = 900, height = 600 }: CanvasProps) {
  // Referencia programática al Stage
  const stageRef = useRef<any>(null)

  useEffect(() => {
    // Aquí podrías cargar una "casa" base o ajustar escala según dispositivo
    // Ejemplo: console.log('Canvas montado')
  }, [])

  return (
    <div className="bg-white rounded shadow overflow-hidden">
      <Stage width={width} height={height} ref={stageRef}>
        <Layer>
          {/* Fondo del lienzo donde se colocan los assets */}
          <Rect x={0} y={0} width={width} height={height} fill="#F6F7FB" cornerRadius={6} />

          {/* Ejemplo de asset: un rectángulo rojo simula una pieza decorativa */}
          <Group x={120} y={80}>
            <Rect width={120} height={80} fill="#C62828" draggable />
          </Group>
        </Layer>
      </Stage>
    </div>
  )
}
EOF

# .github/workflows/ci.yml
cat > .github/workflows/ci.yml <<'EOF'
name: CI

on:
  push:
    branches: [ main, 'feature/**', 'init-frontend-mvp' ]
  pull_request:
    branches: [ main ]

jobs:
  build-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup Node
        uses: actions/setup-node@v4
        with:
          node-version: 20
      - name: Install dependencies
        run: npm ci
      - name: Lint
        run: npm run lint
      - name: Run tests
        run: npm run test
      - name: Build
        run: npm run build
EOF

echo "4) Archivos creados. Revisa cambios antes de commitear:"
git status --porcelain
git add .
echo
echo "Se ha añadido todo al staging. Revisa 'git diff --staged' si quieres ver lo que se va a commitear."
git diff --staged --name-only || true

read -p "¿Quieres proceder y commitear+push con el mensaje 'feat: init frontend mvp'? (y/N) " CONFIRM
CONFIRM=${CONFIRM:-N}

if [[ "$CONFIRM" != "y" && "$CONFIRM" != "Y" ]]; then
  echo "Cancelado por usuario. No se ha realizado commit ni push."
  exit 0
fi

# Commit y push
git commit -m "feat: init frontend mvp"
git push -u origin "${BRANCH}"

echo "Hecho: archivos commiteados y pusheados a origin/${BRANCH}."
echo "Abre un Pull Request desde init-frontend-mvp → main para revisión."