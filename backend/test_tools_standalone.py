"""
Standalone test script to verify tools work without API keys.
Run this with: python backend/test_tools_standalone.py
"""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from backend.agent.tools import analyze_family, simulate_chaos, generate_recommendations


def test_tools_standalone():
    """Test all tools without requiring API keys."""
    print("🧪 Testing DecoAgent Tools (No API keys required)\n")
    print("=" * 60)
    
    # Test case 1: Family with cats and kids
    print("\n📋 Test 1: Family with cats and kids")
    print("-" * 60)
    description1 = "Tengo dos gatos, un niño pequeño de 3 años y una casa pequeña"
    print(f"Descripción: {description1}\n")
    
    familia_data1 = analyze_family(description1)
    print("✅ analyze_family result:")
    print(f"   Etiquetas: {familia_data1['etiquetas']}")
    print(f"   Nivel de caos: {familia_data1['nivel_de_caos']}")
    print(f"   Puntuación: {familia_data1['puntuacion_caos']}")
    
    scenarios1 = simulate_chaos(familia_data1)
    print(f"\n✅ simulate_chaos result ({len(scenarios1)} escenarios):")
    for i, scenario in enumerate(scenarios1[:3], 1):
        print(f"   {i}. {scenario}")
    
    recommendations1 = generate_recommendations(familia_data1)
    print(f"\n✅ generate_recommendations result:")
    print(f"   {recommendations1[:200]}...")
    
    # Test case 2: Family with dogs and mother-in-law
    print("\n\n📋 Test 2: Family with dogs and mother-in-law")
    print("-" * 60)
    description2 = "Tengo un perro grande, mi suegra viene a visitar en Navidad y tengo un apartamento pequeño"
    print(f"Descripción: {description2}\n")
    
    familia_data2 = analyze_family(description2)
    print("✅ analyze_family result:")
    print(f"   Etiquetas: {familia_data2['etiquetas']}")
    print(f"   Nivel de caos: {familia_data2['nivel_de_caos']}")
    
    scenarios2 = simulate_chaos(familia_data2)
    print(f"\n✅ simulate_chaos result ({len(scenarios2)} escenarios):")
    for i, scenario in enumerate(scenarios2[:3], 1):
        print(f"   {i}. {scenario}")
    
    recommendations2 = generate_recommendations(familia_data2)
    print(f"\n✅ generate_recommendations result:")
    print(f"   {recommendations2[:200]}...")
    
    # Test case 3: Low chaos family
    print("\n\n📋 Test 3: Low chaos family")
    print("-" * 60)
    description3 = "Soy soltero, vivo solo en una casa grande"
    print(f"Descripción: {description3}\n")
    
    familia_data3 = analyze_family(description3)
    print("✅ analyze_family result:")
    print(f"   Etiquetas: {familia_data3['etiquetas']}")
    print(f"   Nivel de caos: {familia_data3['nivel_de_caos']}")
    
    scenarios3 = simulate_chaos(familia_data3)
    print(f"\n✅ simulate_chaos result ({len(scenarios3)} escenarios):")
    for i, scenario in enumerate(scenarios3[:2], 1):
        print(f"   {i}. {scenario}")
    
    recommendations3 = generate_recommendations(familia_data3)
    print(f"\n✅ generate_recommendations result:")
    print(f"   {recommendations3[:200]}...")
    
    print("\n" + "=" * 60)
    print("✅ All tools are working correctly!")
    print("=" * 60)


if __name__ == "__main__":
    test_tools_standalone()

