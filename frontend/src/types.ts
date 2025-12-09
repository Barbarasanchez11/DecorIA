export interface ChaosScenario {
    texto: string;
    emoji: string;
    titulo: string;
}

export interface SimulateResponse {
    escenarios: ChaosScenario[];
}

export interface FamilyDescription {
    descripcion: string;
}

