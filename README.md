# docs-search-mcp

`docs-search-mcp` searches a folder of documents by meaning. It cuts the
documents into short pieces and finds the pieces closest to a question, even
when the question uses different words. Each result names its file and page.

It is an MCP server, so programs that support MCP can use the search as a tool.
Examples are Claude Desktop, Claude Code and Oceanus.

This project is in an early stage. The command exists, but its parts don't
work yet.

## Setup

You need Python 3.12 or newer and [uv](https://docs.astral.sh/uv/).

```sh
git clone <this repository>
cd docs-search-mcp
uv sync
```

`uv sync` creates `.venv` and installs the package versions recorded in
`uv.lock`. It uses Python 3.14, as `.python-version` says, and downloads it if
needed.

## Commands

| Command | What it does |
| --- | --- |
| `docs-search-mcp index --input <folder> --index <folder>` | Builds the search index from a folder of documents |
| `docs-search-mcp serve --index <folder>` | Runs the MCP server over stdio |
| `docs-search-mcp eval --index <folder> --questions <file>` | Measures how often the search finds the right page |

`index` and `serve` take `--device auto|gpu|cpu`. It decides where the
embedding model runs. `auto` uses the GPU when it has room and the CPU when it
doesn't.

## Tests

```sh
uv run python -m unittest
```
