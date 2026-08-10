"""
Example demonstrating how to connect an MCP (Model Context Protocol) server to Google ADK.
"""

from google.adk.agents import Agent
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool import StdioConnectionParams, SseConnectionParams
from mcp import StdioServerParameters
from .config import model_config


def create_agent_with_mcp() -> Agent:
    # 1. Connect to a Local STDIO MCP Server (e.g. filesystem server via npx)
    local_mcp_toolset = McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command="npx",
                args=["-y", "@modelcontextprotocol/server-filesystem", "./"],
            ),
            timeout=10,
        ),
        tool_filter=["read_file", "list_directory"],
    )

    # 2. Connect to a Remote SSE MCP Server
    # remote_mcp_toolset = McpToolset(
    #     connection_params=SseConnectionParams(
    #         url="http://localhost:8080/sse",
    #     )
    # )

    # 3. Pass the MCP toolset into your ADK Agent
    return Agent(
        name="gemma_mcp_agent",
        model=model_config.get_model(),
        description="Gemma 4 agent connected to MCP servers.",
        instruction="Use available MCP tools to perform file and system operations.",
        tools=[local_mcp_toolset],
    )
