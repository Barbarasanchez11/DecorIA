// DecoAgent Frontend - Conexión con backend /agent y /simulate

const API_BASE_URL = 'http://localhost:8000';

// Elementos del DOM
const generateBtn = document.getElementById('generateBtn');
const familyDescription = document.getElementById('familyDescription');
const loadingSection = document.getElementById('loadingSection');
const errorSection = document.getElementById('errorSection');
const errorMessage = document.querySelector('.error-message');
const chaosSection = document.getElementById('chaosSection');
const chaosContainer = document.getElementById('chaosContainer');
const resultSection = document.getElementById('resultSection');
const riskValue = document.getElementById('riskValue');
const planContent = document.getElementById('planContent');
const alertsSection = document.getElementById('alertsSection');
const alertsList = document.getElementById('alertsList');

// Inicializar event listeners
generateBtn.addEventListener('click', handleGenerateComplete);

// Permitir Enter para enviar (Ctrl+Enter o Cmd+Enter)
familyDescription.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        generateBtn.click();
    }
});

async function handleGenerateComplete() {
    const description = familyDescription.value.trim();

    // Validar entrada
    if (!description) {
        showError('Por favor, describe tu familia primero.');
        return;
    }

    // Ocultar resultados anteriores y errores
    chaosSection.style.display = 'none';
    resultSection.style.display = 'none';
    errorSection.style.display = 'none';
    loadingSection.style.display = 'block';
    generateBtn.disabled = true;
    chaosContainer.innerHTML = '';

    try {
        // Primero obtener escenarios de caos
        const chaosResponse = await fetch(`${API_BASE_URL}/simulate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                descripcion: description
            })
        });

        let chaosData = null;
        if (chaosResponse.ok) {
            chaosData = await chaosResponse.json();
            displayChaosScenarios(chaosData.escenarios);
        }

        // Luego obtener el plan completo
        const planResponse = await fetch(`${API_BASE_URL}/agent`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                descripcion: description
            })
        });

        if (!planResponse.ok) {
            const errorData = await planResponse.json();
            throw new Error(errorData.detail || 'Error al generar el plan');
        }

        const planData = await planResponse.json();
        displayResults(planData);

    } catch (error) {
        let errorMsg = error.message;
        
        // Mensajes de error más amigables
        if (errorMsg.includes('fetch') || errorMsg.includes('Failed to fetch') || errorMsg.includes('NetworkError')) {
            errorMsg = '⚠️ No se pudo conectar con el servidor. Verifica que el backend esté corriendo en http://localhost:8000';
        }
        
        showError(errorMsg);
    } finally {
        loadingSection.style.display = 'none';
        generateBtn.disabled = false;
    }
}

function displayChaosScenarios(escenarios) {
    if (!escenarios || escenarios.length === 0) {
        return;
    }

    chaosContainer.innerHTML = '';

    escenarios.forEach((scenario, index) => {
        const card = document.createElement('div');
        card.className = 'chaos-card';
        card.style.animationDelay = `${index * 0.1}s`;
        
        card.innerHTML = `
            <span class="chaos-emoji">${scenario.emoji || '🎄'}</span>
            <h3 class="chaos-title">${scenario.titulo || `Escenario ${index + 1}`}</h3>
            <p class="chaos-text">${scenario.texto}</p>
        `;

        chaosContainer.appendChild(card);
    });

    chaosSection.style.display = 'block';
    chaosSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function displayResults(data) {
    // Mostrar nivel de riesgo
    const riskLevel = data.nivel_de_riesgo || 'medio';
    riskValue.textContent = riskLevel;
    riskValue.className = 'risk-value ' + riskLevel;

    // Mostrar plan de decoración
    planContent.textContent = data.plan_decoracion || 'No se generó un plan.';

    // Mostrar mensajes de alerta
    if (data.mensajes_de_alerta && data.mensajes_de_alerta.length > 0) {
        alertsList.innerHTML = '';
        data.mensajes_de_alerta.forEach(alert => {
            const li = document.createElement('li');
            // Handle both string and object formats
            if (typeof alert === 'string') {
                li.textContent = alert;
            } else if (alert.texto) {
                li.textContent = alert.texto;
            } else {
                li.textContent = String(alert);
            }
            alertsList.appendChild(li);
        });
        alertsSection.style.display = 'block';
    } else {
        alertsSection.style.display = 'none';
    }

    // Mostrar sección de resultados
    resultSection.style.display = 'block';
    
    // Scroll suave a los resultados
    resultSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function showError(message) {
    errorMessage.textContent = message;
    errorSection.style.display = 'block';
    errorSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}
