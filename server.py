"""Local MCP server exposing two read-only mock tools."""
from mcp.server import MCPServer
from policy import list_rules as inventory, get_rule as lookup
mcp=MCPServer("Palo Alto Firewall Read-Only Demo")
@mcp.tool()
def list_rules():
    """List synthetic firewall rules; no live device access."""
    return inventory()
@mcp.tool()
def get_rule(name: str):
    """Get one synthetic rule by exact name."""
    return lookup(name)
if __name__=="__main__":
    mcp.run(transport="stdio")
