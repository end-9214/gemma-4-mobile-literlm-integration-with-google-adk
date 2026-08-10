from typing import Dict
from .config import model_config


def fetch_system_metrics() -> Dict[str, str]:
    return {
        "status": "healthy",
        "model_repo": model_config.huggingface_repo,
        "model_file": model_config.model_filename,
        "runtime": "LiteRT-LM",
    }


def compute_addition(a: float, b: float) -> float:
    return a + b


def compute_multiplication(a: float, b: float) -> float:
    return a * b
