import os
import yaml
from typing import Dict, Any

class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        env = os.getenv("TEST_ENV", "dev")
        config_path = os.path.join(os.getcwd(), "config", "env.yaml")
        
        with open(config_path, "r", encoding="utf-8") as f:
            all_config = yaml.safe_load(f)
            
        self.env_config = all_config.get(env, all_config.get("dev"))
        
    @property
    def base_url(self) -> str:
        return self.env_config.get("base_url", "")
        
    @property
    def timeout(self) -> int:
        return self.env_config.get("timeout", 10)

    @property
    def headers(self) -> Dict[str, str]:
        return self.env_config.get("headers", {})
