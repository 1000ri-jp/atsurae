"""atsurae MCP Server -- AI-powered video editing."""

from mcp.server.fastmcp import FastMCP

from atsurae.config import get_config

mcp = FastMCP("atsurae", instructions="AI-powered video editing via MCP")

# Load config on import (validates environment)
_config = get_config()

# Import tools to register them with the MCP server
from atsurae.tools import (  # noqa: F401, E402
    analyze,
    audio,
    batch,
    edit,
    history,
    inspect,
    pipeline,
    preview,
    render,
    semantic,
)

if __name__ == "__main__":
    mcp.run()
