from langchain_groq import ChatGroq
from langchain_core.messages import ToolMessage
from langchain.mcp import MCPAdapter
from dotenv import load_dotenv
import asyncio
import json

load_dotenv()

SERVERS = {
    'Demo-server':{
        "transport": 'stdio',
        'command': 'C:/Users/krish/AppData/Local/Programs/Python/Python312/Scripts/uv.exe',
        'args':[
            "run",
            "fastmcp",
            "run",
            "C:/Users/krish/OneDrive/Desktop/MCP-Learning/src/mcp_learning/__init__.py"
        ]
    },
    'ExpenseTracker':{
        "transport": 'stdio',
        'command': 'C:/Users/krish/AppData/Local/Programs/Python/Python312/Scripts/uv.exe',
        'args':[
            "run",
            "fastmcp",
            "run",
            "C:/Users/krish/OneDrive/Desktop/MCP-Learning/expense_tracker_server.py"
            ]
    },
    'RemoteServer':{
        "transport": 'streamable-http',
        "url": 'https://sample-remote-server.fastmcp.app/mcp'
    }
}


async def main():
    # make client
    async with MCPAdapter({"mcpServers": SERVERS}) as adapter:
        # fetch tools
        tools = await adapter.list_tools()

        # creating a dictionary for tool lookup
        tool_available ={}
        for tool in tools:
            tool_available[tool.name] = tool
        # print(tool_available)

        llm = ChatGroq(model='openai/gpt-oss-20b')
        llm_with_tools = llm.bind_tools(tools)

        prompt = 'roll me a dice, add me an expense of 100rs for grocery for 20 december, 2026 and give me a random number between 3 and 73'
        
async def main():
    async with MCPAdapter({"mcpServers": SERVERS}) as adapter:
        tools = await adapter.list_tools()

        tool_available = {tool.name: tool for tool in tools}

        llm = ChatGroq(model='openai/gpt-oss-20b')
        llm_with_tools = llm.bind_tools(tools)

        prompt = 'roll me a dice, add me an expense of 100rs for grocery for 20 december, 2026 and give me a random number between 3 and 73'

        messages = [("human", prompt)]

        while True:
            response = await llm_with_tools.ainvoke(messages)
            messages.append(response)

            if not response.tool_calls:
                print("Final Response:", response.content)
                break

            for tc in response.tool_calls:
                selected_tool = tc['name']
                result = await tool_available[selected_tool].ainvoke(tc['args'])

                messages.append(
                    ToolMessage(
                        tool_call_id=tc['id'],
                        content=json.dumps(result, default=str)
                    )
                )





if __name__=='__main__':
    asyncio.run(main())
