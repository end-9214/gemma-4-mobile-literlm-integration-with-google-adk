import os
from dataclasses import dataclass, field
from typing import Any

try:
    from google.adk.models.lite_llm import LiteLlm
except Exception:
    LiteLlm = None


@dataclass
class ModelConfig:
    huggingface_repo: str = "litert-community/gemma-4-E2B-it-litert-lm"
    model_filename: str = "gemma-4-E2B-it.litertlm"
    api_base: str = field(
        default_factory=lambda: os.getenv(
            "LOCAL_MODEL_API_BASE", "http://localhost:9379/v1"
        )
    )
    api_key: str = field(
        default_factory=lambda: os.getenv("LOCAL_MODEL_API_KEY", "litert")
    )
    model_name: str = field(
        default_factory=lambda: os.getenv("LOCAL_MODEL_NAME", "openai/gemma-4-E2B-it")
    )

    def get_run_command(self) -> str:
        return "litert-lm serve --port 9379"

    def get_model(self) -> Any:
        os.environ["OPENAI_API_BASE"] = self.api_base
        os.environ["OPENAI_API_KEY"] = self.api_key

        if LiteLlm is not None:
            return LiteLlm(
                model="openai/gemma-4-E2B-it",
                api_base=self.api_base,
                api_key=self.api_key,
                custom_llm_provider="openai",
                drop_params=True,
                max_tokens=1024,
            )
        return "openai/gemma-4-E2B-it"


model_config = ModelConfig()
