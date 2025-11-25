"""
Model provider classes for different LLM providers.
"""
import os
from abc import ABC, abstractmethod
from typing import Optional, Any

import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

from lib.config import ModelConfig, ModelProvider


class BaseModelProvider(ABC):
    """Abstract base class for model providers"""
    
    @abstractmethod
    def create_llm(self, config: ModelConfig) -> Optional[Any]:
        """Create a language model instance"""
        pass
    
    @abstractmethod
    def validate_requirements(self) -> bool:
        """Validate that provider requirements are met"""
        pass
    
    @abstractmethod
    def get_error_message(self) -> str:
        """Get error message when requirements are not met"""
        pass


class GeminiProvider(BaseModelProvider):
    """Provider for Google Gemini models"""
    
    def validate_requirements(self) -> bool:
        """Check if Google API key is available"""
        return bool(os.environ.get("GOOGLE_API_KEY"))
    
    def get_error_message(self) -> str:
        """Get error message for missing API key"""
        return "GOOGLE_API_KEY not found in environment variables. Please add it to your .env file."
    
    def create_llm(self, config: ModelConfig) -> Optional[ChatGoogleGenerativeAI]:
        """Create a Gemini language model instance"""
        if not self.validate_requirements():
            st.error(self.get_error_message())
            return None
        
        try:
            llm = ChatGoogleGenerativeAI(
                model=config.name,
                temperature=config.temperature,
            )
            return llm
        except Exception as e:
            st.error(f"Failed to initialize Gemini model {config.name}. Error: {str(e)}")
            return None


class OllamaProvider(BaseModelProvider):
    """Provider for Ollama models"""
    
    def validate_requirements(self) -> bool:
        """Ollama doesn't require API keys, but needs to be running"""
        return True  # We'll handle connection errors during model creation
    
    def get_error_message(self) -> str:
        """Get error message for Ollama connection issues"""
        return "Make sure Ollama is running and the model is pulled."
    
    def create_llm(self, config: ModelConfig) -> Optional[ChatOllama]:
        """Create an Ollama language model instance"""
        # Extract the actual model name (remove "ollama/" prefix)
        ollama_model = config.name[7:]  # Remove "ollama/" prefix
        
        try:
            llm = ChatOllama(
                model=ollama_model,
                temperature=config.temperature,
            )
            return llm
        except Exception as e:
            error_msg = f"Failed to initialize Ollama model {ollama_model}. {self.get_error_message()} Error: {str(e)}"
            st.error(error_msg)
            return None


class ModelFactory:
    """Factory for creating language model instances"""
    
    def __init__(self):
        self._providers = {
            ModelProvider.GEMINI: GeminiProvider(),
            ModelProvider.OLLAMA: OllamaProvider(),
        }
    
    def create_llm(self, config: ModelConfig) -> Optional[Any]:
        """Create a language model instance based on configuration"""
        provider = self._providers.get(config.provider)
        if not provider:
            st.error(f"Unsupported model provider: {config.provider}")
            return None
        
        return provider.create_llm(config)
    
    def validate_provider_requirements(self, provider: ModelProvider) -> bool:
        """Validate requirements for a specific provider"""
        provider_instance = self._providers.get(provider)
        if not provider_instance:
            return False
        return provider_instance.validate_requirements()