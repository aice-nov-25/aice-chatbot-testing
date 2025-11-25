"""
Configuration management for the chatbot application.
"""
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List


class ModelProvider(Enum):
    """Supported model providers"""
    GEMINI = "gemini"
    OLLAMA = "ollama"


class AppMode(Enum):
    """Application modes"""
    SIMPLE_CHAT = "Simple Chatbot"
    WEB_BROWSER = "Web Browser Agent"


@dataclass
class ModelConfig:
    """Configuration for a language model"""
    name: str
    display_name: str
    provider: ModelProvider
    temperature: float = 0.0


class UIConstants:
    """UI-related constants"""
    MAX_DEBUG_ENTRIES = 50
    MCP_MAX_STEPS = 30
    APP_TITLE = "AI Browser Agent"
    APP_CAPTION = "🚀 An AICE chatbot with web browsing capabilities"
    
    # Status messages
    DOCKER_CONNECTING = "⏳ Connecting to Docker for MCP service..."
    AGENT_BROWSING = "🌐 Agent is accessing web browser via Docker..."
    AGENT_COMPLETED = "✅ Agent web browsing completed!"
    MCP_READY = "✅ MCP agent ready!"
    MCP_CONFIGURED = "✅ MCP Docker configuration initialized"


class ModelRegistry:
    """Registry of available models"""
    
    MODELS: List[ModelConfig] = [
        ModelConfig(
            name="gemini-2.5-flash-preview-04-17",
            display_name="gemini-2.5-flash-preview-04-17",
            provider=ModelProvider.GEMINI
        ),
        ModelConfig(
            name="gemini-2.5-pro-preview-05-06",
            display_name="gemini-2.5-pro-preview-05-06",
            provider=ModelProvider.GEMINI
        ),
        ModelConfig(
            name="ollama/gemma3:1b",
            display_name="ollama/gemma3:1b",
            provider=ModelProvider.OLLAMA
        ),
        ModelConfig(
            name="ollama/gemma3:latest",
            display_name="ollama/gemma3:latest",
            provider=ModelProvider.OLLAMA
        ),
        ModelConfig(
            name="ollama/phi4:latest",
            display_name="ollama/phi4:latest",
            provider=ModelProvider.OLLAMA
        ),
        ModelConfig(
            name="ollama/qwen3:32b",
            display_name="ollama/qwen3:32b",
            provider=ModelProvider.OLLAMA
        ),
    ]
    
    DEFAULT_MODEL = "gemini-2.5-flash-preview-04-17"
    
    @classmethod
    def get_available_models(cls) -> Dict[str, str]:
        """Get dictionary of model name to display name"""
        return {model.name: model.display_name for model in cls.MODELS}
    
    @classmethod
    def get_model_config(cls, model_name: str) -> ModelConfig:
        """Get configuration for a specific model"""
        for model in cls.MODELS:
            if model.name == model_name:
                return model
        raise ValueError(f"Model {model_name} not found in registry")
    
    @classmethod
    def is_valid_model(cls, model_name: str) -> bool:
        """Check if a model name is valid"""
        return any(model.name == model_name for model in cls.MODELS)


class MCPConfig:
    """MCP-related configuration"""
    
    DOCKER_CONFIG = {
        "mcpServers": {
            "playwright": {
                "command": "docker",
                "args": ["run", "-i", "--rm", "--init", "--pull=always", "mcr.microsoft.com/playwright/mcp"]
            }
        }
    }
    
    DOCKER_HELP_TEXT = """
    If you encounter issues with the web browser agent:
    1. Make sure Docker is running
    2. Pre-pull the MCP image: `docker pull mcr.microsoft.com/playwright/mcp`
    3. Check Docker permissions
    """
