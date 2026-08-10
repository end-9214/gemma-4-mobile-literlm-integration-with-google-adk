from typing import Any
from .config import model_config
from .tools import fetch_system_metrics, compute_addition, compute_multiplication

try:
    from google.adk.agents import Agent
except ImportError:
    class Agent:  # type: ignore
        def __init__(self, name: str, model: Any, description: str, instruction: str, tools: list):
            self.name = name
            self.model = model
            self.description = description
            self.instruction = instruction
            self.tools = tools


def build_agent() -> Agent:
    return Agent(
        name="gemma4_production_agent",
        model=model_config.get_model(),
        description="Scalable production agent powered by local Gemma 4 and Google ADK.",
        instruction=(
            "You are an enterprise AI agent. "
            "Use the tools provided to query system state or execute computations as requested."
        ),
        tools=[
            fetch_system_metrics,
            compute_addition,
            compute_multiplication,
        ],
    )


root_agent = build_agent()
