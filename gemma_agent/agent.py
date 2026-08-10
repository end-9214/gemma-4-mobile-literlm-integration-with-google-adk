from typing import Any
from .config import model_config
from .tools import (
    fetch_system_metrics,
    execute_python_code,
)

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
        description="Enterprise AI agent with sandboxed Python code execution capabilities.",
        instruction=(
            "You are an enterprise AI agent powered by local Gemma 4 and Google ADK. "
            "When asked to solve complex problems, write and execute Python code using the execute_python_code tool "
            "in the isolated sandbox environment to compute accurate results."
        ),
        tools=[
            execute_python_code,
            fetch_system_metrics,
        ],
    )


root_agent = build_agent()
