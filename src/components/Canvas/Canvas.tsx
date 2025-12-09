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
