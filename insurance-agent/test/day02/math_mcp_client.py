from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()  # 读取.env文件，加入系统环境变量中

from langchain.mcp import MCPAdapter

config = {
    "mcpServers": {
        "math": {
            "command": "python",
            "args": [
                r"C:\Users\skyPaws\Desktop\hm\hm-insurance\insurance-agent\test\day02\math_mcp_server.py"
            ]
        }
    }
}


async def run():
    async with MCPAdapter(config) as adapter:
        tools = await adapter.list_tools()

        llm = init_chat_model(
            base_url=os.getenv("MODEL_URL"),
            api_key=os.getenv("MODEL_KEY"),
            model=os.getenv("MODEL_NAME"),
            model_provider="openai"
        )
        # 3.创建Agent，绑定model和tools
        agent = create_agent(
            model=llm,
            tools=tools
        )

        # 4.调用agent
        response = await agent.ainvoke({
            "messages": [HumanMessage("429和327的平方根的和是多少")]
        })

        for m in response['messages']:
            m.pretty_print()


import asyncio

asyncio.run(run())
