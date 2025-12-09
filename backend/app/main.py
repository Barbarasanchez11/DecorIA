from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any
import uvicorn

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from config.config import get_settings
from backend.agent.agent import DecoAgent


app = FastAPI(
    title="DecoAgent API",
    description="AI-powered Christmas decoration planning assistant",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize settings and agent
settings = get_settings()
agent = DecoAgent(settings)


class FamilyDescription(BaseModel):
    """Request model for family description."""
    descripcion: str


class DecorationPlanResponse(BaseModel):
    """Response model for decoration plan."""
    plan_decoracion: str
    nivel_de_riesgo: str
    mensajes_de_alerta: list[str]


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "DecoAgent API is running"}


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/agent", response_model=DecorationPlanResponse)
async def generate_decoration_plan(request: FamilyDescription) -> DecorationPlanResponse:
    """
    Generate a personalized Christmas decoration plan based on family description.
    
    Args:
        request: Family description including pets, kids, space, chaos level
        
    Returns:
        Decoration plan with risk level and alerts
    """
    if not request.descripcion or not request.descripcion.strip():
        raise HTTPException(
            status_code=400,
            detail="La descripción no puede estar vacía"
        )
    
    try:
        result = await agent.generate_plan(request.descripcion)
        return DecorationPlanResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error al generar el plan de decoración: {str(e)}"
        )


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

