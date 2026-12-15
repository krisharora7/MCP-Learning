from fastmcp import FastMCP
import random
import json

mcp = FastMCP(name='Random Number and Addition Server')

@mcp.tool
def add_numbers(a: float, b: float) -> float:
    ''' this tool adds two numbers given by user '''
    return a+b

@mcp.tool
def random_number(min_val: int=1, max_val: int=100) -> int:
    ''' this tool generates a random number between the given min_val and max_val '''
    return random.randint(min_val,max_val)

@mcp.resource('info://server')
def server_info() -> str:
    '''get information about the server'''
    info = {
        'name': 'Random Number and Addition Server',
        'version': '1.0.0',
        'description': 'A basic mcp server with math tools',
        'tools': ['add_numbers', 'random_number'],
        'author': 'Krish Arora'
    }
    return json.dumps(info, indent=2)

#start the server
if __name__=='__main__':
    # The host determines which network interfaces the server listens on. 0.0.0.0 -> Listen on all available network interfaces.
    # A port is like a door through which network communication reaches a particular application.
    mcp.run(transport='http', host='0.0.0.0', port=8000)

# Remember: host decides which network interfaces accept connections, port identifies the listening port, and indent controls JSON formatting.