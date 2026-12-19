# it is a sample mcp server
from fastmcp import FastMCP
import random

# create a fastmcp server instance
mcp = FastMCP(name='Demo-server')

@mcp.tool
def roll_dice(n_dice: int = 1) -> list[int]:
    '''Roll n_dice 6-sided dice and returns the result'''
    return [random.randint(1,6) for _ in range(n_dice)]

@mcp.tool
def add_numbers(a: float, b: float) -> float:
    ''' add two numbers together'''
    return a+b

if __name__=="__main__":
    mcp.run()