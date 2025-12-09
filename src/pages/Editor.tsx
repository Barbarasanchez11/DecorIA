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
