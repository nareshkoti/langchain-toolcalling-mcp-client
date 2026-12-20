import asyncio
import sys
from pathlib import Path
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from dotenv import load_dotenv
from os import getenv
from logging import basicConfig, getLogger, INFO

basicConfig(level=INFO)
logger = getLogger(__name__)
load_dotenv()


CONFIG = {
    "mcpServers": {
        "customer": {
            "url": getenv("MCP_API_URL"),
        }
    }
}



async def main():
    logger.info("1. Connecting to MCP server...")
    async with MCPAdapter(CONFIG) as adapter:
        tools = await adapter.list_tools()
        logger.info("2. Tools loaded: %s", [t.name for t in tools])
        agent = create_agent(getenv("MODEL_NAME"), tools)

        logger.info("3. Invoking agent...")
        question = input("Enter your prompt: ")
        result = await agent.ainvoke(
            {"messages": [{"role": "user", "content": question}]}
        )
        logger.info("4. Result: %s", result["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())
