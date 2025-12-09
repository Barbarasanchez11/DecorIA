import { SimulateResponse, FamilyDescription } from './types';

const API_BASE_URL = 'http://localhost:8000';
const USE_MOCK_DATA = false; // Cambiar a true para usar datos de ejemplo sin backend

// Datos mock para desarrollo/demo
function getMockScenarios(description: string): SimulateResponse {
    const descLower = description.toLowerCase();
    const scenarios: SimulateResponse['escenarios'] = [];

    if (descLower.includes('gato') || descLower.includes('cat')) {
        scenarios.push({
            texto: "Tu gato decide que el árbol de Navidad es su nuevo poste de rascado. Adiós, adornos inferiores.",
            emoji: "🐱🎄",
            titulo: "Gato Trepador"
        });
        scenarios.push({
            texto: "El gato escala el árbol como si fuera el Everest. Spoiler: el árbol no sobrevive.",
            emoji: "🐈⛰️",
            titulo: "Escalada Épica"
        });
    }

    if (descLower.includes('perro') || descLower.includes('dog')) {
        scenarios.push({
            texto: "Tu perro confunde el árbol con un poste de hidrantes. El olor a pino nunca será el mismo.",
            emoji: "🐕🌲",
            titulo: "Confusión Canina"
        });
    }

    if (descLower.includes('niño') || descLower.includes('niña') || descLower.includes('kid')) {
        scenarios.push({
            texto: "Los niños convierten el árbol en una carrera de obstáculos. Los adornos son objetivos móviles.",
            emoji: "👶🎯",
            titulo: "Carrera de Obstáculos"
        });
        scenarios.push({
            texto: "Tu hijo pequeño descubre que las luces son 'comestibles'. Spoiler: no lo son.",
            emoji: "🍽️💡",
            titulo: "Luces Comestibles"
        });
    }

    if (descLower.includes('pequeño') || descLower.includes('pequeña') || descLower.includes('small')) {
        scenarios.push({
            texto: "El árbol ocupa el 60% del espacio habitable. Te mueves como en un laberinto navideño.",
            emoji: "🏠🌲",
            titulo: "Laberinto Navideño"
        });
    }

    // Si no hay escenarios específicos, agregar genéricos
    if (scenarios.length === 0) {
        scenarios.push({
            texto: "Algo inesperado siempre pasa. Es la ley de Murphy navideña.",
            emoji: "🎲🎄",
            titulo: "Ley de Murphy"
        });
        scenarios.push({
            texto: "La decoración perfecta existe... hasta que alguien la toca.",
            emoji: "✨👆",
            titulo: "Decoración Perfecta"
        });
    }

    // Asegurar al menos 3 escenarios
    while (scenarios.length < 3) {
        scenarios.push({
            texto: "Cada decoración adicional aumenta el nivel de caos exponencialmente.",
            emoji: "📈💥",
            titulo: "Caos Exponencial"
        });
    }

    return {
        escenarios: scenarios.slice(0, 5) // Máximo 5
    };
}

export async function simulateChaos(description: string): Promise<SimulateResponse> {
    // Modo demo: usar datos mock si está activado
    if (USE_MOCK_DATA) {
        // Simular delay de red
        await new Promise(resolve => setTimeout(resolve, 1000));
        return getMockScenarios(description);
    }

    // Modo producción: llamar al backend real
    try {
        const response = await fetch(`${API_BASE_URL}/simulate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                descripcion: description
            } as FamilyDescription)
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Error al generar escenarios');
        }

        return await response.json();
    } catch (error) {
        // Si falla la conexión, usar datos mock como fallback
        console.warn('Backend no disponible, usando datos de ejemplo:', error);
        return getMockScenarios(description);
    }
}

