import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "network": "mainnet",
    "timeout": 30,
    "retry_attempts": 3,
    "rpc_url": "https://api.mainnet.network"
}

def load_config(config_path: str = "config.json") -> Dict[str, Any]:
    """Loads configuration from file with defaults."""
    config = DEFAULT_CONFIG.copy()
    
    if os.path.exists(config_path):
        try:
            with open(config_path, "r") as f:
                file_data = json.load(f)
                config.update(file_data)
        except (json.JSONDecodeError, IOError) as e:
            print(f"Warning: failed to load config file: {e}. Using defaults.")
    
    return config

if __name__ == "__main__":
    # Example usage for wallet-utility-13
    cfg = load_config()
    print(f"Loaded config: {cfg}")