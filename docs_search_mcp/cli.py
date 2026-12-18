""" The docs-search-mcp command and its index, serve and eval parts """

import argparse
import sys
from pathlib import Path

# Where the embedding model runs.
# "auto" uses the GPU when it has room, and the CPU when it doesn't.
DEVICE_CHOICES = ["auto", "gpu", "cpu"]


def build_parser() -> argparse.ArgumentParser:
    """ Build the parser for the command and its three parts """
    parser = argparse.ArgumentParser(
        prog="docs-search-mcp",
        description="Search a folder of documents by meaning, and offer the search over MCP.",
    )
    # dest="part" stores the chosen part's name, such as "index", in arguments.part
    parts = parser.add_subparsers(dest="part", required=True, metavar="{index,serve,eval}")

    index_parser = parts.add_parser("index", help="build the search index from a folder of documents")
    index_parser.add_argument("--input", type=Path, required=True, help="folder with PDF, Markdown and text files")
    index_parser.add_argument("--index", type=Path, required=True, help="folder to write the index to")
    index_parser.add_argument("--device", choices=DEVICE_CHOICES, default="auto", help="where the embedding model runs (default: auto)")

    serve_parser = parts.add_parser("serve", help="run the MCP server over stdio")
    serve_parser.add_argument("--index", type=Path, required=True, help="folder with an index built by the index part")
    serve_parser.add_argument("--device", choices=DEVICE_CHOICES, default="auto", help="where the embedding model runs (default: auto)")

    eval_parser = parts.add_parser("eval", help="measure how often the search finds the right page")
    eval_parser.add_argument("--index", type=Path, required=True, help="folder with an index built by the index part")
    eval_parser.add_argument("--questions", type=Path, required=True, help="YAML file with questions and the pages that answer them")

    return parser


def report_not_built(part: str) -> int:
    """ Tell the user this part doesn't work yet and return a failing exit code """
    # Messages go to stderr. The serve part will use stdout for MCP messages.
    print(f"docs-search-mcp {part}: not built yet", file=sys.stderr)
    return 1


def run_index(arguments: argparse.Namespace) -> int:
    """ Build the index from the input folder """
    return report_not_built("index")


def run_serve(arguments: argparse.Namespace) -> int:
    """ Run the MCP server over stdio """
    return report_not_built("serve")


def run_eval(arguments: argparse.Namespace) -> int:
    """ Run the search test and report the scores """
    return report_not_built("eval")


def main(argv: list[str] | None = None) -> int:
    """ Read the command line, run the chosen part and return its exit code """
    # With argv=None, argparse reads the real command line.
    # Tests pass their own list instead.
    parser = build_parser()
    arguments = parser.parse_args(argv)

    if arguments.part == "index":
        return run_index(arguments)
    if arguments.part == "serve":
        return run_serve(arguments)
    return run_eval(arguments)


if __name__ == "__main__":
    sys.exit(main())
