import asyncio
import json
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def _extrair(resultado, esperado):
    """Converte o retorno de call_tool em objeto Python (dict ou list)."""
    estruturado = getattr(resultado, "structuredContent", None)
    if estruturado is not None:
        if esperado is list and isinstance(estruturado, dict) and "result" in estruturado:
            return estruturado["result"]
        return estruturado

    # Fallback: parse dos blocos de texto
    textos = [bloco.text for bloco in resultado.content if hasattr(bloco, "text")]
    itens = [json.loads(t) for t in textos]
    if esperado is list:
        if len(itens) == 1 and isinstance(itens[0], list):
            return itens[0]
        return itens
    return itens[0]


async def main(errlog) -> dict:
    params = StdioServerParameters(command=sys.executable, args=["servidor_mcp.py"])
    # errlog: o stderr do servidor vai para o lixo, para nao misturar com o JSON
    async with stdio_client(params, errlog=errlog) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            nomes = [t.name for t in tools.tools]

            criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            listar = await session.call_tool("listar_tarefas", {})

            return {
                "tools": nomes,
                "criar_resultado": _extrair(criar, dict),
                "listar_resultado": _extrair(listar, list),
            }


if __name__ == "__main__":
    with open(os.devnull, "w") as lixo:
        resultado = asyncio.run(main(lixo))
    sys.stdout.write(json.dumps(resultado) + "\n")
    sys.stdout.flush()
    os._exit(0)  # encerra na hora, sem esperar processos filhos