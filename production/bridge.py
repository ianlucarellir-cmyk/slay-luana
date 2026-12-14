"""Local MCP server and client for fixed Blender operations."""
import asyncio, subprocess, sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.server.fastmcp import FastMCP
server = FastMCP("Slay Blender")
root = Path(__file__).resolve().parent

def blender(*args):
    return subprocess.check_output(['blender','-b','-t','2','--factory-startup','--python-exit-code','1',*args],cwd=root,text=True)

@server.tool()
def scene_info() -> str:
    """Inspect factory scene objects."""
    return blender('--python-expr','import bpy;print(bpy.context.scene.name,list(bpy.data.objects.keys()))')

@server.tool()
def build() -> str:
    """Generate original modules in an isolated scene."""
    return blender('--python','models.py')

@server.tool()
def cast() -> str:
    """Build and render the five characters."""
    return blender("--python","elenco.py")[-400:]

@server.tool()
def reference() -> str:
    """Render the original model in isolation."""
    return blender("--python","studio.py")[-400:]

@server.tool()
def rivals() -> str:
    """Generate original opponents, animated sections and studio lineup."""
    return blender("--python","rivals.py")[-450:]

async def run():
    params=StdioServerParameters(command=sys.executable,args=[str(Path(__file__).resolve()),'serve'])
    async with stdio_client(params) as streams, ClientSession(*streams) as client:
        await client.initialize()
        for name in sys.argv[1:] or ['scene_info','build']:
            result=await client.call_tool(name,{})
            print(result.content[0].text)
            if result.isError:
                raise RuntimeError(name)

if __name__=='__main__':
    if sys.argv[1:]==['serve']:
        server.run()
    else:
        asyncio.run(run())
