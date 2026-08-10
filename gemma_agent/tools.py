from typing import Dict
from .config import model_config


def fetch_system_metrics() -> Dict[str, str]:
    """Fetch system state and runtime configuration."""
    return {
        "status": "healthy",
        "model_repo": model_config.huggingface_repo,
        "model_file": model_config.model_filename,
        "runtime": "LiteRT-LM",
    }
