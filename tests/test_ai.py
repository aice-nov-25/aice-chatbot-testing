#!/usr/bin/env python3
"""
Test suite for refactored lib/ai.py model selection functionality
"""
import pytest
import os
from unittest.mock import patch, MagicMock

@pytest.fixture
def mock_model_factory():
    """Fixture to mock ModelFactory"""
    with patch('lib.ai.ModelFactory') as mock:
        mock_instance = MagicMock()
        mock.return_value = mock_instance
        yield mock_instance

@pytest.fixture
def mock_streamlit():
    """Fixture to mock streamlit"""
    with patch('lib.ai.st') as mock_st:
        yield mock_st

@pytest.fixture
def mock_model_registry():
    """Fixture to mock ModelRegistry"""
    with patch('lib.ai.ModelRegistry') as mock_registry:
        mock_registry.DEFAULT_MODEL = "gemini-2.5-flash-preview-04-17"
        mock_registry.is_valid_model.return_value = True
        mock_registry.get_model_config.return_value = MagicMock(
            name="gemini-2.5-flash-preview-04-17",
            provider="gemini",
            temperature=0
        )
        yield mock_registry

@pytest.fixture
def mock_env():
    """Fixture to mock environment with API key"""
    with patch.dict(os.environ, {'GOOGLE_API_KEY': 'test-key'}):
        yield

def test_create_llm_with_flash_model(mock_model_factory, mock_streamlit, mock_model_registry):
    """Test creating LLM with Flash model"""
    from lib.ai import create_llm
    
    # Setup mocks
    mock_llm = MagicMock()
    mock_model_factory.create_llm.return_value = mock_llm
    
    # Test
    result = create_llm(model_name="gemini-2.5-flash-preview-04-17")
    
    # Verify
    assert result == mock_llm
    mock_model_registry.is_valid_model.assert_called_with("gemini-2.5-flash-preview-04-17")
    mock_model_registry.get_model_config.assert_called_with("gemini-2.5-flash-preview-04-17")
    mock_model_factory.create_llm.assert_called_once()

def test_create_llm_with_default_model(mock_model_factory, mock_streamlit, mock_model_registry):
    """Test creating LLM with default model"""
    from lib.ai import create_llm
    
    # Setup mocks
    mock_llm = MagicMock()
    mock_model_factory.create_llm.return_value = mock_llm
    
    # Test
    result = create_llm()
    
    # Verify
    assert result == mock_llm
    mock_model_registry.is_valid_model.assert_called_with("gemini-2.5-flash-preview-04-17")

def test_create_llm_invalid_model(mock_model_factory, mock_streamlit, mock_model_registry):
    """Test creating LLM with invalid model"""
    from lib.ai import create_llm
    
    # Setup mocks
    mock_model_registry.is_valid_model.return_value = False
    mock_model_registry.get_available_models.return_value = {"model1": "Model 1"}
    
    # Test
    result = create_llm(model_name="invalid-model")
    
    # Verify
    assert result is None
    mock_streamlit.error.assert_called_once()

def test_create_llm_factory_returns_none(mock_model_factory, mock_streamlit, mock_model_registry):
    """Test when model factory returns None"""
    from lib.ai import create_llm
    
    # Setup mocks
    mock_model_factory.create_llm.return_value = None
    
    # Test
    result = create_llm(model_name="gemini-2.5-flash-preview-04-17")
    
    # Verify
    assert result is None

def test_create_chain():
    """Test creating a language chain"""
    from lib.ai import create_chain
    
    # Mock LLM
    mock_llm = MagicMock()
    
    # Test
    result = create_chain(mock_llm)
    
    # Verify
    assert result is not None
    # The chain should be a composition of prompt | llm