#!/usr/bin/env python3
"""MCP Client entry point for module execution."""

import asyncio
import sys
from pathlib import Path

from .client import MCPClient, interactive_cli


async def main() -> None:
    """Run the MCP client."""
    # Get the server command - MCP-Server is a sibling directory
    current_dir = Path(__file__).parent.parent
    server_dir = current_dir.parent / "MCP-Server"
    
    if not server_dir.exists():
        print(f"❌ Error: MCP-Server not found at {server_dir}")
        print(f"   Expected location: {server_dir}")
        sys.exit(1)
    
    server_command = [
        sys.executable,
        str(server_dir / "main.py")
    ]

    print(f"📍 Connecting to server at: {server_dir}")

    # Create and start client
    client = MCPClient(server_command)
    
    try:
        await client.start()
        await interactive_cli(client)
    finally:
        await client.stop()


if __name__ == "__main__":
    asyncio.run(main())


if __name__ == "__main__":
    asyncio.run(main())
