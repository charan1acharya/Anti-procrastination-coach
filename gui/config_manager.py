"""Configuration manager for saving and loading application settings."""
import os
import json
from typing import Dict, Any, Optional


CONFIG_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "config.json"
)


class ConfigManager:
    """Manages application configuration persistence."""
    
    DEFAULT_CONFIG = {
        "voice_enabled": True,
        "monitoring_enabled": True,
        "webcam_enabled": False,
        "allowed_apps": [],
        "session_duration": 25,
        "break_duration": 5
    }
    
    @staticmethod
    def ensure_config_dir() -> None:
        """Ensure the config directory exists."""
        config_dir = os.path.dirname(CONFIG_FILE)
        os.makedirs(config_dir, exist_ok=True)
    
    @staticmethod
    def load_config() -> Dict[str, Any]:
        """Load configuration from file."""
        ConfigManager.ensure_config_dir()
        
        if not os.path.exists(CONFIG_FILE):
            # Create default config
            ConfigManager.save_config(ConfigManager.DEFAULT_CONFIG)
            return ConfigManager.DEFAULT_CONFIG.copy()
        
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            # Merge with defaults to ensure all keys exist
            merged = ConfigManager.DEFAULT_CONFIG.copy()
            merged.update(config)
            return merged
        except Exception as e:
            print(f"⚠️ Error loading config: {e}")
            return ConfigManager.DEFAULT_CONFIG.copy()
    
    @staticmethod
    def save_config(config: Dict[str, Any]) -> bool:
        """Save configuration to file."""
        try:
            ConfigManager.ensure_config_dir()
            
            with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"❌ Error saving config: {e}")
            return False
    
    @staticmethod
    def get(key: str, default: Any = None) -> Any:
        """Get a configuration value."""
        config = ConfigManager.load_config()
        return config.get(key, default)
    
    @staticmethod
    def set(key: str, value: Any) -> bool:
        """Set a configuration value and save."""
        config = ConfigManager.load_config()
        config[key] = value
        return ConfigManager.save_config(config)
    
    @staticmethod
    def update(updates: Dict[str, Any]) -> bool:
        """Update multiple configuration values and save."""
        config = ConfigManager.load_config()
        config.update(updates)
        return ConfigManager.save_config(config)

