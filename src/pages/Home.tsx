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
