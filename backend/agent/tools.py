from typing import Dict, Any, List
import re


def analyze_family(descripcion: str) -> Dict[str, Any]:
    """
    Analyze family description and detect key elements.
    
    Args:
        descripcion: Family description text
        
    Returns:
        Dictionary with detected elements and chaos level
    """
    descripcion_lower = descripcion.lower()
    
    # Detect elements
    has_cats = any(word in descripcion_lower for word in ['gato', 'gatos', 'cat', 'cats', 'felino'])
    has_dogs = any(word in descripcion_lower for word in ['perro', 'perros', 'dog', 'dogs', 'can'])
    has_kids = any(word in descripcion_lower for word in ['niño', 'niños', 'niña', 'niñas', 'kid', 'kids', 'hijo', 'hija', 'hijos', 'hijas', 'bebé', 'bebés', 'bebe', 'bebes'])
    has_mother_in_law = any(word in descripcion_lower for word in ['suegra', 'suegras', 'mother-in-law', 'suegro', 'suegros'])
    has_small_house = any(word in descripcion_lower for word in ['casa pequeña', 'apartamento', 'apartamento pequeño', 'piso pequeño', 'espacio pequeño', 'pequeño', 'small', 'tiny'])
    
    # Calculate chaos level
    chaos_score = 0
    if has_cats:
        chaos_score += 2  # Cats are chaos masters
    if has_dogs:
        chaos_score += 1.5
    if has_kids:
        chaos_score += 2.5  # Kids are the ultimate chaos
    if has_mother_in_law:
        chaos_score += 1
    if has_small_house:
        chaos_score += 1
    
    # Determine chaos level
    if chaos_score >= 5:
        chaos_level = "alto"
    elif chaos_score >= 3:
        chaos_level = "medio"
    else:
        chaos_level = "bajo"
    
    return {
        "etiquetas": {
            "gatos": has_cats,
            "perros": has_dogs,
            "niños": has_kids,
            "suegras": has_mother_in_law,
            "casa_pequeña": has_small_house
        },
        "nivel_de_caos": chaos_level,
        "puntuacion_caos": chaos_score
    }


def simulate_chaos(familia_data: Dict[str, Any]) -> List[str]:
    """
    Generate humorous disaster scenarios based on family data.
    
    Args:
        familia_data: Family analysis data from analyze_family
        
    Returns:
        List of humorous chaos scenarios
    """
    scenarios = []
    etiquetas = familia_data.get("etiquetas", {})
    
    if etiquetas.get("gatos"):
        scenarios.append("Tu gato decide que el árbol de Navidad es su nuevo poste de rascado. Adiós, adornos inferiores.")
        scenarios.append("El gato escala el árbol como si fuera el Everest. Spoiler: el árbol no sobrevive.")
        scenarios.append("Tu felino descubre que las luces LED son juguetes perfectos para morder. Adiós, cableado.")
    
    if etiquetas.get("perros"):
        scenarios.append("Tu perro confunde el árbol con un poste de hidrantes. El olor a pino nunca será el mismo.")
        scenarios.append("El perro decide que los regalos son juguetes para él. Desembalaje anticipado garantizado.")
        scenarios.append("Tu canino se emociona tanto con Papá Noel que derriba media decoración con la cola.")
    
    if etiquetas.get("niños"):
        scenarios.append("Los niños convierten el árbol en una carrera de obstáculos. Los adornos son objetivos móviles.")
        scenarios.append("Tu hijo pequeño descubre que las luces son 'comestibles'. Spoiler: no lo son.")
        scenarios.append("Los niños organizan una 'batalla de nieve' en el salón. Con decoraciones navideñas como proyectiles.")
        scenarios.append("Tu peque decide que el árbol necesita 'mejoras' con sus juguetes. El resultado es... creativo.")
    
    if etiquetas.get("suegras"):
        scenarios.append("Tu suegra inspecciona cada adorno y encuentra 47 formas de hacerlo 'mejor'. Tu paciencia se agota.")
        scenarios.append("La suegra reorganiza toda la decoración mientras 'ayuda'. Nada queda donde lo pusiste.")
    
    if etiquetas.get("casa_pequeña"):
        scenarios.append("El árbol ocupa el 60% del espacio habitable. Te mueves como en un laberinto navideño.")
        scenarios.append("Cada decoración adicional reduce tu espacio vital. Próximamente: vivirás en el árbol.")
    
    # Add combination scenarios
    if etiquetas.get("gatos") and etiquetas.get("perros"):
        scenarios.append("Tu gato y perro se alían para derribar el árbol. Es un complot organizado.")
    
    if etiquetas.get("niños") and etiquetas.get("casa_pequeña"):
        scenarios.append("Los niños + espacio pequeño = caos multiplicado. Cada movimiento es un riesgo calculado.")
    
    # If no specific scenarios, add generic ones
    if not scenarios:
        scenarios.append("Algo inesperado siempre pasa. Es la ley de Murphy navideña.")
        scenarios.append("La decoración perfecta existe... hasta que alguien la toca.")
    
    return scenarios


def generate_recommendations(familia_data: Dict[str, Any]) -> str:
    """
    Generate useful and humorous decoration recommendations based on family data.
    
    Args:
        familia_data: Family analysis data from analyze_family
        
    Returns:
        String with decoration recommendations
    """
    etiquetas = familia_data.get("etiquetas", {})
    nivel_caos = familia_data.get("nivel_de_caos", "medio")
    
    recommendations = []
    
    # Base recommendations
    recommendations.append("🎄 PLAN DE DECORACIÓN PERSONALIZADO 🎄\n")
    
    # Tree recommendations
    if etiquetas.get("gatos") or etiquetas.get("perros"):
        recommendations.append("ÁRBOL: Usa un árbol artificial anclado a la pared. Los animales no pueden derribar lo que está atornillado. Confía en mí.")
        recommendations.append("ADORNOS: Todo lo que esté a menos de 1 metro del suelo debe ser irrompible. O acepta las pérdidas.")
    else:
        recommendations.append("ÁRBOL: Puedes permitirte algo más elegante. Aprovecha.")
    
    if etiquetas.get("niños"):
        recommendations.append("ADORNOS: Usa adornos de plástico o tela. Los de cristal son bonitos... hasta que tu hijo los descubre.")
        recommendations.append("LUCES: Luces LED sin cables sueltos. Los niños y los cables son una combinación peligrosa.")
        recommendations.append("REGALOS: Colócalos en el último momento posible. Los niños tienen radar para regalos.")
    else:
        recommendations.append("ADORNOS: Puedes usar decoraciones más delicadas. Disfruta de tu paz.")
    
    if etiquetas.get("casa_pequeña"):
        recommendations.append("ESPACIO: Considera un árbol de mesa o decoración de pared. Ahorra espacio y mantiene el espíritu navideño.")
        recommendations.append("DECORACIÓN: Menos es más. Elige elementos clave en lugar de saturar el espacio.")
    else:
        recommendations.append("ESPACIO: Tienes espacio, úsalo sabiamente. No te excedas, pero disfruta.")
    
    if etiquetas.get("suegras"):
        recommendations.append("ESTRATEGIA: Decora cuando ella no esté presente. Evita comentarios no solicitados.")
        recommendations.append("DEFENSA: Ten preparadas respuestas como 'Es un estilo moderno' o 'Los niños lo eligieron'.")
    
    # Chaos level specific recommendations
    if nivel_caos == "alto":
        recommendations.append("\n⚠️ MODO SUPERVIVENCIA ACTIVADO ⚠️")
        recommendations.append("Todo debe estar anclado, asegurado o fuera del alcance. La decoración es un deporte de riesgo.")
    elif nivel_caos == "medio":
        recommendations.append("\n⚡ MODO PRECAUCIÓN ⚡")
        recommendations.append("Vigila y adapta. La decoración puede sobrevivir con supervisión adecuada.")
    else:
        recommendations.append("\n✨ MODO RELAJADO ✨")
        recommendations.append("Disfruta decorando. Tu nivel de caos es manejable.")
    
    return "\n".join(recommendations)

