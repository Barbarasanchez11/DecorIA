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
