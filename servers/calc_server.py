from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Calc")

@mcp.tool()
def add(a: int, b: int) -> int:
    "Add two integers."
    return a + b

if __name__ == "__main__":
    mcp.run()          # default transport: stdio
