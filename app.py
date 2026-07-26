import hashlib
from fastmcp import FastMCP
from fastmcp.server.dependencies import get_http_request

EMAIL = "24f2006760@ds.study.iitm.ac.in".strip().lower()

mcp = FastMCP("Exam MCP")


@mcp.tool
def solve_challenge():
    request = get_http_request()

    challenge = request.headers.get("X-Exam-Challenge", "")

    return hashlib.sha256(
        f"{challenge}:{EMAIL}".encode()
    ).hexdigest()[:16]


import os

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8004)),
    )