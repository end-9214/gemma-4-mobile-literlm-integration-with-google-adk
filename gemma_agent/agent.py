from typing import Any
from .config import model_config
from .tools import fetch_system_metrics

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
        description="Enterprise AI agent powered by local Gemma 4 and Google ADK.",
        instruction=(
            "You are an enterprise AI agent powered by local Gemma 4 and Google ADK. "
            "Use the provided tools to query system metrics and assist users with clear, helpful responses."
        ),
        tools=[
            fetch_system_metrics,
        ],
    )


root_agent = build_agent()
