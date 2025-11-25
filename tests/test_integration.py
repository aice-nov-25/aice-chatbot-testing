#!/usr/bin/env python3
"""
Integration tests for refactored model functionality
"""
import pytest
import os
from unittest.mock import patch, MagicMock

def test_model_registry_constants():
    """Test that model registry constants are correctly defined"""
    from lib.config import ModelRegistry
    
    # Verify model registry structure
    assert hasattr(ModelRegistry, 'MODELS')
    assert isinstance(ModelRegistry.MODELS, list)
    assert len(ModelRegistry.MODELS) == 6  # Updated for 6 models
    
    # Check for specific models
    model_names = [model.name for model in ModelRegistry.MODELS]
    assert "gemini-2.5-flash-preview-04-17" in model_names
    assert "gemini-2.5-pro-preview-05-06" in model_names
    assert "ollama/gemma3:1b" in model_names
    assert "ollama/phi4:latest" in model_names
    assert "ollama/qwen3:32b" in model_names
    
    # Verify default model
    assert ModelRegistry.DEFAULT_MODEL == "gemini-2.5-flash-preview-04-17"
    assert ModelRegistry.is_valid_model(ModelRegistry.DEFAULT_MODEL)

def test_model_registry_methods():
    """Test ModelRegistry helper methods"""
    from lib.config import ModelRegistry
    
    # Test get_available_models
    available_models = ModelRegistry.get_available_models()
    assert isinstance(available_models, dict)
    assert len(available_models) == 6
    
    # Test get_model_config
    config = ModelRegistry.get_model_config("gemini-2.5-flash-preview-04-17")
    assert config.name == "gemini-2.5-flash-preview-04-17"
    assert config.provider.value == "gemini"
    
    # Test is_valid_model
    assert ModelRegistry.is_valid_model("gemini-2.5-flash-preview-04-17") == True
    assert ModelRegistry.is_valid_model("invalid-model") == False

def test_model_providers():
    """Test model provider classes"""
    from lib.model_providers import GeminiProvider, OllamaProvider, ModelFactory
    from lib.config import ModelConfig, ModelProvider
    
    # Test GeminiProvider
    gemini_provider = GeminiProvider()
    assert hasattr(gemini_provider, 'create_llm')
    assert hasattr(gemini_provider, 'validate_requirements')
    
    # Test OllamaProvider
    ollama_provider = OllamaProvider()
    assert hasattr(ollama_provider, 'create_llm')
    assert hasattr(ollama_provider, 'validate_requirements')
    
    # Test ModelFactory
    factory = ModelFactory()
    assert hasattr(factory, 'create_llm')

def test_model_selection_integration():
    """Integration test: model selection with new architecture"""
    
    # Mock all external dependencies
    with patch.multiple(
        'lib.model_providers',
        ChatGoogleGenerativeAI=MagicMock(),
        ChatOllama=MagicMock(),
        st=MagicMock()
    ):
        from lib.ai import create_llm
        from lib.model_providers import ChatGoogleGenerativeAI
        
        # Test Gemini model selection
        with patch.dict(os.environ, {'GOOGLE_API_KEY': 'test-key'}):
            mock_llm = MagicMock()
            ChatGoogleGenerativeAI.return_value = mock_llm
            
            result = create_llm(model_name="gemini-2.5-flash-preview-04-17")
            
            # Verify Gemini model was created
            ChatGoogleGenerativeAI.assert_called_with(
                model="gemini-2.5-flash-preview-04-17",
                temperature=0
            )
            assert result == mock_llm

def test_model_validation():
    """Test that invalid models are rejected"""
    from lib.ai import create_llm
    
    with patch('lib.ai.st') as mock_st:
        # Test invalid model
        result = create_llm(model_name="invalid-model")
        
        # Verify error handling
        assert result is None
        mock_st.error.assert_called_once()
        
        # Check error message contains expected info
        error_call = mock_st.error.call_args[0][0]
        assert "Invalid model: invalid-model" in error_call

def test_ui_constants():
    """Test UI constants are properly defined"""
    from lib.config import UIConstants, AppMode
    
    # Test UIConstants
    assert hasattr(UIConstants, 'APP_TITLE')
    assert hasattr(UIConstants, 'APP_CAPTION')
    assert hasattr(UIConstants, 'MAX_DEBUG_ENTRIES')
    assert hasattr(UIConstants, 'MCP_MAX_STEPS')
    
    # Test AppMode enum
    assert AppMode.SIMPLE_CHAT.value == "Simple Chatbot"
    assert AppMode.WEB_BROWSER.value == "Web Browser Agent"