"""
resources
"""

from fastmcp import FastMCP

router = FastMCP(name="resources")

@router.resource("resource://greeting")
def get_greeting() -> str:
    """Provides a simple greeting message."""
    return "Hello from FastMCP Resources!"
