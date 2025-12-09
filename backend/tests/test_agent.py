import pytest
import json
from unittest.mock import Mock, AsyncMock, patch
from backend.agent.agent import DecoAgent
from backend.agent.tools import analyze_family, simulate_chaos, generate_recommendations
from config.config import Settings


@pytest.fixture
def mock_settings():
    """Create mock settings for testing."""
    settings = Mock(spec=Settings)
    settings.azure_openai_endpoint = "https://test.openai.azure.com/"
    settings.azure_openai_api_key = "test-key"
    settings.azure_openai_api_version = "2024-02-15-preview"
    settings.azure_openai_deployment_name = "gpt-4o-mini"
    return settings


def test_analyze_family():
    """Test analyze_family tool."""
    description = "Tengo dos gatos, un perro, dos niños pequeños y una casa pequeña"
    result = analyze_family(description)
    
    assert result["etiquetas"]["gatos"] == True
    assert result["etiquetas"]["perros"] == True
    assert result["etiquetas"]["niños"] == True
    assert result["etiquetas"]["casa_pequeña"] == True
    assert result["nivel_de_caos"] in ["bajo", "medio", "alto"]
    assert "puntuacion_caos" in result


def test_simulate_chaos():
    """Test simulate_chaos tool."""
    familia_data = {
        "etiquetas": {
            "gatos": True,
            "perros": False,
            "niños": True,
            "suegras": False,
            "casa_pequeña": True
        },
        "nivel_de_caos": "alto"
    }
    scenarios = simulate_chaos(familia_data)
    
    assert isinstance(scenarios, list)
    assert len(scenarios) > 0
    assert all(isinstance(s, str) for s in scenarios)


def test_generate_recommendations():
    """Test generate_recommendations tool."""
    familia_data = {
        "etiquetas": {
            "gatos": True,
            "perros": True,
            "niños": True,
            "suegras": False,
            "casa_pequeña": False
        },
        "nivel_de_caos": "alto"
    }
    recommendations = generate_recommendations(familia_data)
    
    assert isinstance(recommendations, str)
    assert len(recommendations) > 0
    assert "ÁRBOL" in recommendations or "ADORNOS" in recommendations


def test_agent_with_tool_calling(mock_settings):
    """Test agent with tool calling using mocks."""
    
    # Create mock response for first call (model wants to call analyze_family)
    mock_tool_call_response = Mock()
    mock_tool_call_response.choices = [Mock()]
    mock_tool_call_response.choices[0].message = Mock()
    mock_tool_call_response.choices[0].message.role = "assistant"
    mock_tool_call_response.choices[0].message.content = None
    mock_tool_call_response.choices[0].message.tool_calls = [Mock()]
    mock_tool_call_response.choices[0].message.tool_calls[0].id = "call_123"
    mock_tool_call_response.choices[0].message.tool_calls[0].type = "function"
    mock_tool_call_response.choices[0].message.tool_calls[0].function = Mock()
    mock_tool_call_response.choices[0].message.tool_calls[0].function.name = "analyze_family"
    mock_tool_call_response.choices[0].message.tool_calls[0].function.arguments = json.dumps({
        "descripcion": "Tengo dos gatos y un niño pequeño"
    })
    
    # Create mock response for second call (model wants to call simulate_chaos)
    mock_tool_call_response_2 = Mock()
    mock_tool_call_response_2.choices = [Mock()]
    mock_tool_call_response_2.choices[0].message = Mock()
    mock_tool_call_response_2.choices[0].message.role = "assistant"
    mock_tool_call_response_2.choices[0].message.content = None
    mock_tool_call_response_2.choices[0].message.tool_calls = [Mock()]
    mock_tool_call_response_2.choices[0].message.tool_calls[0].id = "call_456"
    mock_tool_call_response_2.choices[0].message.tool_calls[0].type = "function"
    mock_tool_call_response_2.choices[0].message.tool_calls[0].function = Mock()
    mock_tool_call_response_2.choices[0].message.tool_calls[0].function.name = "simulate_chaos"
    mock_tool_call_response_2.choices[0].message.tool_calls[0].function.arguments = json.dumps({
        "familia_data": {"etiquetas": {"gatos": True, "niños": True}, "nivel_de_caos": "alto"}
    })
    
    # Create mock final response (model returns final answer)
    mock_final_response = Mock()
    mock_final_response.choices = [Mock()]
    mock_final_response.choices[0].message = Mock()
    mock_final_response.choices[0].message.role = "assistant"
    mock_final_response.choices[0].message.content = json.dumps({
        "plan_decoracion": "Plan de decoración personalizado para tu familia con gatos y niños",
        "nivel_de_riesgo": "alto",
        "mensajes_de_alerta": ["Los gatos pueden derribar el árbol", "Los niños pueden romper adornos"]
    })
    mock_final_response.choices[0].message.tool_calls = None
    
    # Mock the OpenAI client
    with patch('backend.agent.agent.AzureOpenAI') as mock_openai_class:
        mock_client = Mock()
        mock_openai_class.return_value = mock_client
        
        # Configure client to return different responses in sequence
        mock_client.chat.completions.create.side_effect = [
            mock_tool_call_response,
            mock_tool_call_response_2,
            mock_final_response
        ]
        
        # Create agent and test
        import asyncio
        agent = DecoAgent(mock_settings)
        result = asyncio.run(agent.generate_plan("Tengo dos gatos y un niño pequeño"))
        
        # Verify result structure
        assert "plan_decoracion" in result
        assert "nivel_de_riesgo" in result
        assert "mensajes_de_alerta" in result
        assert result["nivel_de_riesgo"] in ["bajo", "medio", "alto"]
        assert isinstance(result["mensajes_de_alerta"], list)
        
        # Verify that tools were called
        assert mock_client.chat.completions.create.call_count == 3


def test_agent_fallback_without_api(mock_settings):
    """Test agent fallback behavior when API is not available."""
    
    with patch('backend.agent.agent.AzureOpenAI') as mock_openai_class:
        mock_client = Mock()
        mock_openai_class.return_value = mock_client
        
        # Simulate API error
        mock_client.chat.completions.create.side_effect = Exception("API Error")
        
        import asyncio
        agent = DecoAgent(mock_settings)
        result = asyncio.run(agent.generate_plan("Tengo un gato"))
        
        # Should return error response with fallback structure
        assert "plan_decoracion" in result
        assert "nivel_de_riesgo" in result
        assert "mensajes_de_alerta" in result
        assert "Error" in result["plan_decoracion"]


def test_tools_integration():
    """Test that all tools work together."""
    description = "Tengo un gato, dos niños y una suegra que viene a visitar"
    
    # Step 1: Analyze family
    familia_data = analyze_family(description)
    assert familia_data["nivel_de_caos"] in ["bajo", "medio", "alto"]
    
    # Step 2: Simulate chaos
    scenarios = simulate_chaos(familia_data)
    assert len(scenarios) > 0
    
    # Step 3: Generate recommendations
    recommendations = generate_recommendations(familia_data)
    assert len(recommendations) > 0
    
    # Verify all tools produce valid output
    assert isinstance(familia_data, dict)
    assert isinstance(scenarios, list)
    assert isinstance(recommendations, str)

