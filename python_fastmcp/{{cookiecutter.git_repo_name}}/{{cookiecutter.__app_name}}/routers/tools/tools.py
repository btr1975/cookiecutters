"""
tools
"""

from fastmcp import FastMCP

router = FastMCP(name="tools")

@router.tool
def add(a: int, b: int) -> int:
    """Adds two integer numbers together."""
    return a + b
