"""
Trello MCP Server — punto de entrada.
Toda la lógica vive en src/ organizada por capas DDD.
"""

import asyncio
import os

from dotenv import load_dotenv
from mcp.server import Server

load_dotenv()
from mcp.server.stdio import stdio_server

from src.infrastructure.trello_api_repository import TrelloApiRepository
from src.interfaces.mcp.tool_definitions import get_tool_definitions
from src.interfaces.mcp.tool_handlers import ToolHandler

app = Server("trello-mcp")

_repo = TrelloApiRepository(
    api_key=os.getenv("TRELLO_API_KEY", ""),
    token=os.getenv("TRELLO_TOKEN", ""),
)
_handler = ToolHandler(_repo)


@app.list_tools()
async def list_tools():
    return get_tool_definitions()


@app.call_tool()
async def call_tool(name: str, arguments: dict):
    return await _handler.handle(name, arguments)


async def main() -> None:
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
