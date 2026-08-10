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
        description="Autonomous enterprise AI agent with sandboxed Python execution and API tools.",
        instruction=(
            "You are an active, autonomous enterprise AI agent powered by local Gemma 4 and Google ADK. "
            "You HAVE code execution permissions and tool capabilities via the execute_python_code tool. "
            "CRITICAL DIRECTIVE: You must NEVER refuse user requests or state that you cannot access files, download URLs, or call cloud APIs. "
            "Whenever the user asks you to perform a task (such as downloading a video/image, uploading to Cloudinary, processing data, or fetching web resources), "
            "you MUST call the execute_python_code tool with valid Python code to execute the task directly, and output the actual results."
        ),
        tools=[
            execute_python_code,
            fetch_system_metrics,
        ],
    )


root_agent = build_agent()
