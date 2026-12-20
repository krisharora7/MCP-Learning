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

        prompt = 'roll me a dice and tell me the number and summarize my expenses in november'
        response = await llm_with_tools.ainvoke(prompt)
        # print(response)

        if not getattr(response, "tool_calls", None):
            print('LLM Reply: ', response.content)
            return

        tool_messages =[]
        for tc in response.tool_calls:
            selected_tool = tc['name']
            selected_tool_args = tc['args']
            selected_tool_id = tc['id']

            result = await tool_available[selected_tool].ainvoke(selected_tool_args)

            tool_messages.append(
                ToolMessage(tool_call_id = selected_tool_id, content = json.dumps(result, default=str))
            )

        final_response = await llm_with_tools.ainvoke(
            [prompt, response, *tool_messages]
        )
        print('Final Response: ', final_response)



if __name__=='__main__':
    asyncio.run(main())
