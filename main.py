from fastmcp import FastMCP
import random
import json

mcp = FastMCP('Simple calculator server')

@mcp.tool()
def add(a: float, b: float) -> float:
    """Returns the sum of two numbers."""
    return a + b

@mcp.tool()
def random_number(min_value: int = 1, max_value: int = 100) -> int:
    """Returns a random integer between min_value and max_value."""
    return random.randint(min_value, max_value)

@mcp.resource("info://server")
def server_info() -> str:
    """Get inormation about the server."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add", "random_number"],
        "author": "your_name"
    }
    return json.dumps(info, indent=2)

# Start the MCP server
if __name__ == "__main__":
#     mcp.run(transport="http", host="0.0.0.0", port=8000)


    mcp.run() #tells we set the transport STDIO

#here we set the transport to http and specify the host and port which means
# it is a streamable http