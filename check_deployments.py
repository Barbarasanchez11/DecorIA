#!/usr/bin/env python3
"""Script para verificar deployments disponibles en Azure OpenAI"""

import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from config.config import get_settings

def check_deployments():
    """Check available deployments in Azure OpenAI"""
    try:
        settings = get_settings()
        
        print("🔍 Verificando deployments en Azure OpenAI...")
        print(f"Endpoint: {settings.azure_openai_endpoint}")
        print(f"API Version: {settings.azure_openai_api_version}")
        print()
        
        import requests
        
        # Azure OpenAI deployments endpoint
        url = f"{settings.azure_openai_endpoint.rstrip('/')}/openai/deployments"
        params = {"api-version": settings.azure_openai_api_version}
        headers = {"api-key": settings.azure_openai_api_key}
        
        print("📡 Consultando API...")
        response = requests.get(url, headers=headers, params=params)
        
        if response.status_code == 200:
            data = response.json()
            deployments = data.get("data", [])
            
            if deployments:
                print("✅ Deployments disponibles:")
                print("=" * 60)
                for dep in deployments:
                    dep_id = dep.get("id", "N/A")
                    model = dep.get("model", "N/A")
                    status = dep.get("status", "N/A")
                    print(f"  📌 Nombre: {dep_id}")
                    print(f"     Modelo: {model}")
                    print(f"     Estado: {status}")
                    print()
                
                print("💡 Usa uno de estos nombres en AZURE_OPENAI_DEPLOYMENT_NAME")
            else:
                print("⚠️  No se encontraron deployments")
                print("   Crea un deployment en Azure Portal primero")
        else:
            print(f"❌ Error {response.status_code}: {response.text}")
            print()
            print("💡 Posibles causas:")
            print("   - Endpoint incorrecto")
            print("   - API Key incorrecta")
            print("   - API Version no compatible")
            
    except ImportError:
        print("❌ Falta la librería 'requests'")
        print("   Instala con: pip install requests")
    except Exception as e:
        print(f"❌ Error: {e}")
        print()
        print("💡 Verifica que tu .env tenga:")
        print("   - AZURE_OPENAI_ENDPOINT")
        print("   - AZURE_OPENAI_API_KEY")

if __name__ == "__main__":
    check_deployments()

