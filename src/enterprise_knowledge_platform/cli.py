from __future__ import annotations

import argparse
import json
from dataclasses import asdict

from enterprise_knowledge_platform.agentic_workflow import AgenticBankingWorkflow
from enterprise_knowledge_platform.rag_chain import BankingRAGService
from enterprise_knowledge_platform.vectorstore import ingest_knowledge_base


def _print_json(payload: object) -> None:
    print(json.dumps(payload, indent=2, default=str))


def ingest_command(_: argparse.Namespace) -> None:
    _print_json(ingest_knowledge_base())


def ask_command(args: argparse.Namespace) -> None:
    response = BankingRAGService().ask(args.question)
    _print_json(asdict(response))


def workflow_command(args: argparse.Namespace) -> None:
    result = AgenticBankingWorkflow().run(args.question)
    _print_json(asdict(result))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="enterprise-knowledge-platform",
        description="Banking RAG assistant using LangChain and ChromaDB.",
    )
    subparsers = parser.add_subparsers(required=True)

    ingest = subparsers.add_parser("ingest", help="Index source documents into ChromaDB.")
    ingest.set_defaults(func=ingest_command)

    ask = subparsers.add_parser("ask", help="Ask the RAG assistant a question.")
    ask.add_argument("question")
    ask.set_defaults(func=ask_command)

    workflow = subparsers.add_parser(
        "workflow", help="Run the agentic workflow around a question."
    )
    workflow.add_argument("question")
    workflow.set_defaults(func=workflow_command)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

