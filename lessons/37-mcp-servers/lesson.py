"""Lesson 37: MCP Servers."""

# Python MCP SDK v1-style FastMCP example
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Enterprise CRM Server")

@mcp.tool()
def get_account(account_id: str) -> dict:
    """Retrieve a demo account by ID."""
    accounts = {
        "001": {"name": "ABC Corporation", "industry": "Technology"}
    }
    return accounts.get(account_id, {"error": "Not found"})

@mcp.resource("company://support/policy")
def support_policy() -> str:
    """Return support policy context."""
    return "Critical customer issues must be escalated."

@mcp.prompt()
def case_summary(customer: str) -> str:
    return f"Summarize support history for {customer}."

if __name__ == "__main__":
    mcp.run(transport="stdio")
