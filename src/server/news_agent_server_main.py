"""
Main entry point for News Agent MCP Server
"""
import warnings
import asyncio
from .news_agent_server import mcp

def main():
    """Main entry point for MCP server."""
    warnings.filterwarnings("ignore", category=DeprecationWarning)

    print("\n" + "=" * 60)
    print("🚀 NEWS AGENT MCP SERVER")
    print("=" * 60)
    print("\n📊 Server Statistics:")
    print("  • Resources: 3 (context summary, articles by topic, recent newspapers)")
    print("  • Tools: 14 (discovery, creation, polish, quality, context)")
    print("  • Prompts: 3 (morning brief, deep dive, follow story)")
    print("\n✨ Key Features:")
    print("  • Smart composition - one tool does many operations")
    print("  • Content IDs - clean references for agents")
    print("  • Sampling - LLM generation for summaries & editorials")
    print("  • Elicitation - interactive user choices")
    print("  • Progress - real-time operation updates")
    print("  • Quality enforcement - prevents low-quality newspapers")
    print("\n" + "=" * 60 + "\n")

    # Run server with stdio transport
    asyncio.run(mcp.run_async(transport="stdio"))


if __name__ == "__main__":
    main()