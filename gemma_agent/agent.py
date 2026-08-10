from typing import Any
from .config import model_config
from .tools import (
    fetch_system_metrics,
    compute_addition,
    compute_multiplication,
    execute_python_code,
)

try:
    from google.adk.agents import Agent
    from google.adk.code_executors.built_in_code_executor import BuiltInCodeExecutor
except ImportError:
    class Agent:  # type: ignore
        def __init__(self, name: str, model: Any, description: str, instruction: str, tools: list, code_executor: Any = None):
            self.name = name
            self.model = model
            self.description = description
            self.instruction = instruction
            self.tools = tools
            self.code_executor = code_executor
    BuiltInCodeExecutor = None  # type: ignore


def build_agent() -> Agent:
    code_exec = BuiltInCodeExecutor() if BuiltInCodeExecutor is not None else None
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
            compute_addition,
            compute_multiplication,
        ],
        code_executor=code_exec,
    )


root_agent = build_agent()
