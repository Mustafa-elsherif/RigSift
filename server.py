"""Stdio MCP server over the bundled research snapshot only."""
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from rig.assistant import ask
from rig.evidence import benchmark,explain
from rig.review import review

server=FastMCP("RigSift")
read=ToolAnnotations(readOnlyHint=True,destructiveHint=False,idempotentHint=True,openWorldHint=False)


@server.tool(annotations=read)
def inspect_cycle(cycle:int)->dict:
    """Inspect one held-out cycle by its original 1-based row number."""
    return explain(cycle)


@server.tool(annotations=read)
def compare_models(component:str)->dict:
    """Compare cooler, valve, pump or accumulator classification metrics."""
    return benchmark(component)


@server.tool(annotations=read)
def review_queue(component:str,threshold:float=.8,limit:int=10)->dict:
    """Return low-confidence estimates, with at most 50 examples."""
    return review(component,threshold,limit)


@server.tool(annotations=read)
def ask_lab(question:str)->dict:
    """Route a short Arabic or English snapshot query."""
    return ask(question)


if __name__=='__main__':
    server.run(transport='stdio')
