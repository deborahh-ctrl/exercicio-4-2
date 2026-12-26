# Exercício 4.2 — MCP server sobre a API da TODO list

**Aluna:** Deborah Lima Hirle

MCP server (stdio) que expõe as tools `criar_tarefa` e `listar_tarefas`, implementadas chamando a API REST do exercício 4.1 em `http://localhost:8000`.

## Como rodar

1. Suba a API do 4.1.
2. Neste repositório:

    pip install -r requirements.txt
    python cliente_teste.py

## Arquivos

- [servidor_mcp.py](servidor_mcp.py)
- [cliente_teste.py](cliente_teste.py)
- [requirements.txt](requirements.txt)

## Reflexão

O MCP escondeu o protocolo HTTP: URL, método, cabeçalhos e formato do corpo da requisição. Quem chama só precisa saber o nome da tool e seus parâmetros, e não como a API REST funciona por dentro.