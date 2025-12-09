import { ChaosScenario, SimulateResponse } from './types';
import { simulateChaos } from './api';

class DecoAgentApp {
    private simulateBtn: HTMLButtonElement;
    private familyDescription: HTMLTextAreaElement;
    private scenariosSection: HTMLElement;
    private scenariosContainer: HTMLElement;
    private loadingSection: HTMLElement;
    private errorSection: HTMLElement;
    private errorMessage: HTMLElement;

    constructor() {
        this.simulateBtn = document.getElementById('simulateBtn') as HTMLButtonElement;
        this.familyDescription = document.getElementById('familyDescription') as HTMLTextAreaElement;
        this.scenariosSection = document.getElementById('scenariosSection') as HTMLElement;
        this.scenariosContainer = document.getElementById('scenariosContainer') as HTMLElement;
        this.loadingSection = document.getElementById('loadingSection') as HTMLElement;
        this.errorSection = document.getElementById('errorSection') as HTMLElement;
        this.errorMessage = document.querySelector('.error-message') as HTMLElement;

        this.initializeEventListeners();
    }

    private initializeEventListeners(): void {
        this.simulateBtn.addEventListener('click', () => this.handleSimulate());
        
        // Allow Enter key to submit (Ctrl+Enter or Cmd+Enter)
        this.familyDescription.addEventListener('keydown', (e: KeyboardEvent) => {
            if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
                this.simulateBtn.click();
            }
        });
    }

    private async handleSimulate(): Promise<void> {
        const description = this.familyDescription.value.trim();

        if (!description) {
            this.showError('Por favor, describe tu familia primero.');
            return;
        }

        // Hide previous results and errors
        this.scenariosSection.style.display = 'none';
        this.errorSection.style.display = 'none';
        this.loadingSection.style.display = 'block';
        this.scenariosContainer.innerHTML = '';

        try {
            const data: SimulateResponse = await simulateChaos(description);
            this.displayScenarios(data.escenarios);
        } catch (error) {
            const errorMsg = error instanceof Error ? error.message : 'Error desconocido';
            
            // Si el error es de conexión, mostrar mensaje más amigable
            if (errorMsg.includes('fetch') || errorMsg.includes('Failed to fetch') || errorMsg.includes('NetworkError')) {
                this.showError('⚠️ No se pudo conectar con el servidor. Verifica que el backend esté corriendo en http://localhost:8000');
            } else {
                this.showError(`Error: ${errorMsg}`);
            }
        } finally {
            this.loadingSection.style.display = 'none';
        }
    }

    private displayScenarios(scenarios: ChaosScenario[]): void {
        if (!scenarios || scenarios.length === 0) {
            this.showError('No se generaron escenarios. Intenta con otra descripción.');
            return;
        }

        this.scenariosContainer.innerHTML = '';

        scenarios.forEach((scenario: ChaosScenario, index: number) => {
            const card = document.createElement('div');
            card.className = 'scenario-card';
            card.style.animationDelay = `${index * 0.1}s`;
            
            card.innerHTML = `
                <span class="scenario-emoji">${scenario.emoji || '🎄'}</span>
                <h3 class="scenario-title">${scenario.titulo || `Escenario ${index + 1}`}</h3>
                <p class="scenario-text">${scenario.texto}</p>
            `;

            this.scenariosContainer.appendChild(card);
        });

        this.scenariosSection.style.display = 'block';
        
        // Smooth scroll to scenarios
        this.scenariosSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    private showError(message: string): void {
        this.errorMessage.textContent = message;
        this.errorSection.style.display = 'block';
    }
}

// Initialize app when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new DecoAgentApp();
});

