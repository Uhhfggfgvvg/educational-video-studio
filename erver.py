
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Educational Video Studio")


@mcp.tool()
def health_check() -> str:
    """Check whether the educational video studio server is running."""
    return "Educational Video Studio MCP is running successfully."


if __name__ == "__main__":
    mcp.run(transport="stdio")
