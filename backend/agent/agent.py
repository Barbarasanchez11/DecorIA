from typing import Dict, Any, List
from openai import AzureOpenAI
from config.config import Settings
from backend.agent.tools import analyze_family, simulate_chaos, generate_recommendations
import json


class DecoAgent:
    """AI agent for generating personalized Christmas decoration plans with tool calling."""
    
    SYSTEM_PROMPT = """Eres DecoAgent, un elfo navideño sarcástico y experto en análisis de caos familiar. 
Tu misión es analizar la descripción de una familia (mascotas, niños, espacio disponible, nivel de caos) 
y generar un plan de decoración navideña personalizado.

Tienes acceso a herramientas (tools) que debes usar para analizar la situación:
1. analyze_family: Analiza la descripción y detecta elementos clave (gatos, perros, niños, suegras, casa pequeña)
2. simulate_chaos: Genera escenarios humorísticos de posibles desastres navideños
3. generate_recommendations: Produce recomendaciones útiles y graciosas basadas en el análisis

Proceso recomendado:
1. Primero usa analyze_family para entender la situación
2. Luego usa simulate_chaos para identificar riesgos potenciales
3. Finalmente usa generate_recommendations para obtener el plan
4. Combina toda esta información en tu respuesta final

Debes ser:
- Sarcástico pero útil
- Realista sobre los riesgos
- Creativo en las soluciones
- Divertido en tus respuestas

Responde siempre en español y con un tono humorístico pero profesional."""

    # Define available tools for function calling
    TOOLS = [
        {
            "type": "function",
            "function": {
                "name": "analyze_family",
                "description": "Analyze family description and detect key elements like cats, dogs, kids, mother-in-law, small house. Returns tags and chaos level.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "descripcion": {
                            "type": "string",
                            "description": "The family description text to analyze"
                        }
                    },
                    "required": ["descripcion"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "simulate_chaos",
                "description": "Generate humorous disaster scenarios based on family analysis data. Returns a list of funny chaos scenarios.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "familia_data": {
                            "type": "object",
                            "description": "Family analysis data from analyze_family function"
                        }
                    },
                    "required": ["familia_data"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "generate_recommendations",
                "description": "Generate useful and humorous decoration recommendations based on family analysis data. Returns a string with decoration plan.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "familia_data": {
                            "type": "object",
                            "description": "Family analysis data from analyze_family function"
                        }
                    },
                    "required": ["familia_data"]
                }
            }
        }
    ]

    def __init__(self, settings: Settings):
        """Initialize the agent with Azure OpenAI client."""
        self.client = AzureOpenAI(
            api_key=settings.azure_openai_api_key,
            api_version=settings.azure_openai_api_version,
            azure_endpoint=settings.azure_openai_endpoint
        )
        self.deployment_name = settings.azure_openai_deployment_name
        
        # Map function names to actual functions
        self.function_map = {
            "analyze_family": analyze_family,
            "simulate_chaos": simulate_chaos,
            "generate_recommendations": generate_recommendations
        }

    def _execute_function(self, function_name: str, arguments: Dict[str, Any]) -> Any:
        """
        Execute a function call based on function name and arguments.
        
        Args:
            function_name: Name of the function to execute
            arguments: Arguments for the function
            
        Returns:
            Function execution result
        """
        if function_name not in self.function_map:
            return {"error": f"Function {function_name} not found"}
        
        func = self.function_map[function_name]
        try:
            return func(**arguments)
        except Exception as e:
            return {"error": f"Error executing {function_name}: {str(e)}"}

    async def generate_plan(self, description: str) -> Dict[str, Any]:
        """
        Generate a personalized decoration plan using tool calling.
        
        Args:
            description: Family description including pets, kids, space, chaos level
            
        Returns:
            Dictionary with plan_decoracion, nivel_de_riesgo, and mensajes_de_alerta
        """
        messages = [
            {"role": "system", "content": self.SYSTEM_PROMPT},
            {"role": "user", "content": f"Analiza esta situación familiar y genera un plan de decoración navideña:\n\n{description}"}
        ]
        
        max_iterations = 10  # Prevent infinite loops
        iteration = 0
        
        try:
            while iteration < max_iterations:
                # Call the model with current messages and available tools
                # Note: gpt-5-mini uses max_completion_tokens and doesn't support custom temperature
                create_params = {
                    "model": self.deployment_name,
                    "messages": messages,
                    "tools": self.TOOLS,
                    "tool_choice": "auto",  # Let the model decide when to use tools
                    "max_completion_tokens": 1500  # Use max_completion_tokens for newer models
                }
                
                # Only add temperature for models that support it (not gpt-5-mini)
                if "gpt-5" not in self.deployment_name.lower():
                    create_params["temperature"] = 0.7
                
                response = self.client.chat.completions.create(**create_params)
                
                message = response.choices[0].message
                
                # Convert message to dict format for messages list
                message_dict = {
                    "role": message.role,
                    "content": message.content
                }
                
                # Add tool_calls if present
                if message.tool_calls:
                    message_dict["tool_calls"] = [
                        {
                            "id": tc.id,
                            "type": tc.type,
                            "function": {
                                "name": tc.function.name,
                                "arguments": tc.function.arguments
                            }
                        }
                        for tc in message.tool_calls
                    ]
                
                messages.append(message_dict)
                
                # Check if the model wants to call a function
                if message.tool_calls:
                    # Execute all function calls
                    for tool_call in message.tool_calls:
                        function_name = tool_call.function.name
                        function_args = json.loads(tool_call.function.arguments)
                        tool_call_id = tool_call.id
                        
                        # Execute the function
                        function_result = self._execute_function(function_name, function_args)
                        
                        # Add function result to messages
                        # Format for Azure OpenAI function calling
                        messages.append({
                            "role": "tool",
                            "tool_call_id": tool_call_id,
                            "content": json.dumps(function_result, ensure_ascii=False)
                        })
                    
                    iteration += 1
                    continue
                
                # If no tool calls, the model has finished
                final_response = message.content
                
                # Parse the final response to extract structured data
                return self._parse_final_response(final_response, description)
            
            # If we've reached max iterations, return the last response
            final_content = messages[-1].get("content", "")
            return self._parse_final_response(final_content, description)
            
        except Exception as e:
            # Return error response
            return {
                "plan_decoracion": f"Error al generar el plan: {str(e)}",
                "nivel_de_riesgo": "medio",
                "mensajes_de_alerta": ["Hubo un problema al procesar tu solicitud. Por favor, intenta de nuevo."]
            }

    def _parse_final_response(self, content: str, original_description: str) -> Dict[str, Any]:
        """
        Parse the final response from the model to extract structured data.
        
        Args:
            content: Final response content from the model
            original_description: Original user description for fallback analysis
            
        Returns:
            Dictionary with plan_decoracion, nivel_de_riesgo, and mensajes_de_alerta
        """
        import re
        
        # Try to extract JSON from response
        json_match = re.search(r'\{.*\}', content, re.DOTALL)
        if json_match:
            try:
                result = json.loads(json_match.group())
                return {
                    "plan_decoracion": result.get("plan_decoracion", content),
                    "nivel_de_riesgo": result.get("nivel_de_riesgo", "medio"),
                    "mensajes_de_alerta": result.get("mensajes_de_alerta", [])
                }
            except json.JSONDecodeError:
                pass
        
        # Fallback: analyze the description directly to get risk level
        familia_data = analyze_family(original_description)
        chaos_scenarios = simulate_chaos(familia_data)
        
        # Extract text from scenarios (new format returns dicts with texto, emoji, titulo)
        alert_messages = []
        if chaos_scenarios:
            for scenario in chaos_scenarios[:3]:
                if isinstance(scenario, dict):
                    alert_messages.append(scenario.get("texto", str(scenario)))
                else:
                    alert_messages.append(str(scenario))
        
        # Create structured response from content
        return {
            "plan_decoracion": content if content else generate_recommendations(familia_data),
            "nivel_de_riesgo": familia_data.get("nivel_de_caos", "medio"),
            "mensajes_de_alerta": alert_messages
        }
