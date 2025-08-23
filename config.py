"""
Configuration management for chainlit-ollama-interactive-agent.

This module handles all configuration settings, environment variables,
and validation to ensure the application runs with proper parameters.
"""

import os
import logging
from typing import Dict, Any, Optional
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class OllamaConfig:
    """Configuration for Ollama connection and model settings."""
    host: str = "http://localhost:11434"
    model_name: str = "llama3.2:3b"  # Optimized model for comprehensive responses
    timeout: int = 120  # Increased timeout for longer responses
    max_retries: int = 3
    retry_delay: float = 1.0
    connection_pool_size: int = 10


@dataclass
class ModelConfig:
    """Configuration for model generation parameters."""
    temperature: float = 0.3  # Slightly higher for more creative responses
    top_p: float = 0.95  # Higher for more diverse vocabulary
    num_predict: int = 2048  # Maximum tokens for comprehensive responses
    stop: list = field(default_factory=lambda: ["<|end|>", "<|stop|>"])  # Minimal stop tokens
    system_prompt: str = "You are a helpful, knowledgeable, and comprehensive AI assistant. For simple greetings, respond warmly but briefly. For technical questions, programming concepts, and framework comparisons, provide detailed explanations with practical code examples, usage patterns, and implementation snippets. When discussing programming frameworks like Chainlit, Streamlit, FastAPI, etc., always include relevant code examples to illustrate differences and use cases. Always aim to be informative, accurate, and practical with concrete examples."


@dataclass
class AppConfig:
    """Main application configuration with enhanced verbose and interactive features."""
    host: str = "localhost"
    port: int = 8000
    debug: bool = False
    log_level: str = "INFO"
    max_message_length: int = 16384  # Increased for longer inputs
    rate_limit_per_minute: int = 30  # Reduced for longer processing times
    session_timeout: int = 7200  # 2 hours for longer conversations
    enable_chat_history: bool = True
    max_chat_history: int = 50  # Reduced due to longer responses
    
    # Enhanced verbose and interactive features
    enable_verbose_logging: bool = True
    enable_performance_metrics: bool = True
    enable_system_monitoring: bool = True
    enable_interactive_commands: bool = True
    enable_real_time_status: bool = True
    log_file_path: str = "chat_agent.log"
    metrics_retention_count: int = 100
    status_update_interval: float = 0.5  # seconds


@dataclass
class SecurityConfig:
    """Security-related configuration with enhanced monitoring."""
    enable_rate_limiting: bool = True
    max_concurrent_requests: int = 10
    input_sanitization: bool = True
    log_user_inputs: bool = False  # Privacy consideration
    
    # Enhanced security monitoring
    enable_request_logging: bool = True
    enable_session_tracking: bool = True
    enable_performance_monitoring: bool = True
    log_security_events: bool = True
    max_request_size: int = 50 * 1024 * 1024  # 50MB
    session_cleanup_interval: int = 300  # 5 minutes


class Config:
    """Central configuration manager."""
    
    def __init__(self, config_file: Optional[str] = None):
        self.config_file = config_file
        self.ollama = OllamaConfig()
        self.model = ModelConfig()
        self.app = AppConfig()
        self.security = SecurityConfig()
        self._load_from_env()
        if config_file:
            self._load_from_file(config_file)
        self._validate_config()
    
    def _load_from_env(self) -> None:
        """Load configuration from environment variables."""
        # Ollama configuration
        self.ollama.host = os.getenv("OLLAMA_HOST", self.ollama.host)
        self.ollama.model_name = os.getenv("DEEPSEEK_MODEL", self.ollama.model_name)
        self.ollama.timeout = int(os.getenv("OLLAMA_TIMEOUT", str(self.ollama.timeout)))
        self.ollama.max_retries = int(os.getenv("OLLAMA_MAX_RETRIES", str(self.ollama.max_retries)))
        
        # Model configuration
        self.model.temperature = float(os.getenv("MODEL_TEMPERATURE", str(self.model.temperature)))
        self.model.top_p = float(os.getenv("MODEL_TOP_P", str(self.model.top_p)))
        self.model.num_predict = int(os.getenv("MODEL_NUM_PREDICT", str(self.model.num_predict)))
        self.model.system_prompt = os.getenv("SYSTEM_PROMPT", self.model.system_prompt)
        
        # App configuration
        self.app.host = os.getenv("APP_HOST", self.app.host)
        self.app.port = int(os.getenv("APP_PORT", str(self.app.port)))
        self.app.debug = os.getenv("APP_DEBUG", "false").lower() == "true"
        self.app.log_level = os.getenv("LOG_LEVEL", self.app.log_level)
        self.app.max_message_length = int(os.getenv("MAX_MESSAGE_LENGTH", str(self.app.max_message_length)))
        
        # Security configuration
        self.security.enable_rate_limiting = os.getenv("ENABLE_RATE_LIMITING", "true").lower() == "true"
        self.security.max_concurrent_requests = int(os.getenv("MAX_CONCURRENT_REQUESTS", str(self.security.max_concurrent_requests)))
    
    def _load_from_file(self, config_file: str) -> None:
        """Load configuration from a file (JSON/YAML)."""
        config_path = Path(config_file)
        if not config_path.exists():
            logging.warning(f"Configuration file {config_file} not found, using defaults.")
            return
        
        # Implementation for JSON/YAML config files can be added here
        # For now, we'll stick with environment variables
        pass
    
    def _validate_config(self) -> None:
        """Validate configuration parameters."""
        errors = []
        
        # Validate Ollama host
        if not self.ollama.host.startswith(("http://", "https://")):
            errors.append("OLLAMA_HOST must start with http:// or https://")
        
        # Validate model parameters
        if not 0.0 <= self.model.temperature <= 2.0:
            errors.append("MODEL_TEMPERATURE must be between 0.0 and 2.0")
        
        if not 0.0 <= self.model.top_p <= 1.0:
            errors.append("MODEL_TOP_P must be between 0.0 and 1.0")
        
        if self.model.num_predict <= 0:
            errors.append("MODEL_NUM_PREDICT must be positive")
        
        # Validate app configuration
        if not 1024 <= self.app.port <= 65535:
            errors.append("APP_PORT must be between 1024 and 65535")
        
        if self.app.max_message_length <= 0:
            errors.append("MAX_MESSAGE_LENGTH must be positive")
        
        if errors:
            raise ValueError(f"Configuration validation failed: {'; '.join(errors)}")
    
    def get_ollama_options(self) -> Dict[str, Any]:
        """Get Ollama generation options."""
        return {
            "temperature": self.model.temperature,
            "top_p": self.model.top_p,
            "num_predict": self.model.num_predict,
            "stop": self.model.stop,
        }
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary."""
        return {
            "ollama": {
                "host": self.ollama.host,
                "model_name": self.ollama.model_name,
                "timeout": self.ollama.timeout,
                "max_retries": self.ollama.max_retries,
            },
            "model": {
                "temperature": self.model.temperature,
                "top_p": self.model.top_p,
                "num_predict": self.model.num_predict,
                "system_prompt": self.model.system_prompt,
            },
            "app": {
                "host": self.app.host,
                "port": self.app.port,
                "debug": self.app.debug,
                "log_level": self.app.log_level,
            }
        }


# Global configuration instance
config = Config()