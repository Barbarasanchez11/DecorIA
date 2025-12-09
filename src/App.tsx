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
