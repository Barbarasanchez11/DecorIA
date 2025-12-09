import { useState } from 'react'
import SnowAnimation from './components/SnowAnimation'
import './App.css'

interface ChaosScenario {
  texto: string
  emoji: string
  titulo: string
}

interface DecorationPlan {
  plan_decoracion: string
  nivel_de_riesgo: string
  mensajes_de_alerta: string[]
}

const API_BASE_URL = 'http://localhost:8000'

function App() {
  const [description, setDescription] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [chaosScenarios, setChaosScenarios] = useState<ChaosScenario[]>([])
  const [decorationPlan, setDecorationPlan] = useState<DecorationPlan | null>(null)

  const handleGenerate = async () => {
    if (!description.trim()) {
      setError('Por favor, describe tu familia primero.')
      return
    }

    setLoading(true)
    setError(null)
    setChaosScenarios([])
    setDecorationPlan(null)

    try {
      // Llamar a /simulate para obtener escenarios de caos
      const simulateResponse = await fetch(`${API_BASE_URL}/simulate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ descripcion: description })
      })

      if (simulateResponse.ok) {
        const simulateData = await simulateResponse.json()
        setChaosScenarios(simulateData.escenarios || [])
      }

      // Llamar a /agent para obtener el plan completo
      const agentResponse = await fetch(`${API_BASE_URL}/agent`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ descripcion: description })
      })

      if (!agentResponse.ok) {
        const errorData = await agentResponse.json()
        throw new Error(errorData.detail || 'Error al generar el plan')
      }

      const agentData = await agentResponse.json()
      setDecorationPlan(agentData)

    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Error desconocido'
      if (errorMsg.includes('fetch') || errorMsg.includes('Failed to fetch')) {
        setError('⚠️ No se pudo conectar con el servidor. Verifica que el backend esté corriendo en http://localhost:8000')
      } else {
        setError(`Error: ${errorMsg}`)
      }
    } finally {
      setLoading(false)
    }
  }

  return (
    <>
      <SnowAnimation />
      <div className="app">
        <header className="header">
          <h1>🎄 DecoAgent 🎄</h1>
          <p className="subtitle">Asistente de Decoración Navideña con IA</p>
        </header>

        <main className="main">
          <section className="input-section">
            <h2>Describe tu familia</h2>
            <p className="description">
              Cuéntanos sobre tu familia: mascotas, niños, espacio disponible, nivel de caos...
            </p>
            <textarea
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              placeholder="Ejemplo: Tengo dos gatos, un perro, un niño pequeño de 3 años y una casa pequeña..."
              rows={6}
              className="textarea"
            />
            <button
              onClick={handleGenerate}
              disabled={loading}
              className="btn-primary"
            >
              {loading ? '⏳ Generando...' : '✨ Generar Plan Navideño Completo'}
            </button>
          </section>

          {loading && (
            <section className="loading-section">
              <div className="spinner"></div>
              <p>El elfo está analizando tu situación... 🧝‍♂️</p>
            </section>
          )}

          {error && (
            <section className="error-section">
              <p className="error-message">{error}</p>
            </section>
          )}

          {chaosScenarios.length > 0 && (
            <section className="chaos-section">
              <h2>🎲 Escenarios de Caos Detectados</h2>
              <p className="section-description">
                Estos son los posibles desastres navideños que podrían ocurrir...
              </p>
              <div className="chaos-grid">
                {chaosScenarios.map((scenario, index) => (
                  <div key={index} className="chaos-card">
                    <span className="chaos-emoji">{scenario.emoji}</span>
                    <h3 className="chaos-title">{scenario.titulo}</h3>
                    <p className="chaos-text">{scenario.texto}</p>
                  </div>
                ))}
              </div>
            </section>
          )}

          {decorationPlan && (
            <section className="result-section">
              <h2>🎁 Tu Plan de Decoración Personalizado</h2>
              
              <div className={`risk-badge risk-${decorationPlan.nivel_de_riesgo}`}>
                <span className="risk-label">Nivel de Riesgo:</span>
                <span className="risk-value">{decorationPlan.nivel_de_riesgo}</span>
              </div>

              <div className="plan-section">
                <h3>📋 Plan de Decoración</h3>
                <div className="plan-content">{decorationPlan.plan_decoracion}</div>
              </div>

              {decorationPlan.mensajes_de_alerta && decorationPlan.mensajes_de_alerta.length > 0 && (
                <div className="alerts-section">
                  <h3>⚠️ Mensajes de Alerta</h3>
                  <ul className="alerts-list">
                    {decorationPlan.mensajes_de_alerta.map((alert, index) => (
                      <li key={index}>{alert}</li>
                    ))}
                  </ul>
                </div>
              )}
            </section>
          )}
        </main>

        <footer className="footer">
        
        </footer>
      </div>
    </>
  )
}

export default App
