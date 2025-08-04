from typing import List, Dict
from rich.console import Console
from rich.markdown import Markdown

console = Console()


def print_search_results(results: List[Dict]):
    console.print("\n[bold cyan]🔍 Top Search Results:[/bold cyan]\n")

    for i, r in enumerate(results, 1):
        console.print(f"[{i}] [bold]{r['title']}[/bold]")
        console.print(f"    {r['snippet']}")
        console.print(f"    [blue]{r['url']}[/blue]\n")


def print_ai_answer(answer: str):
    console.print("[bold magenta]🤖 AI Answer:[/bold magenta]\n")
    console.print(Markdown(answer))
    console.print()


def print_citations(citations: Dict[int, str]):
    console.print("[bold green]📚 Citations:[/bold green]\n")
    for i in sorted(citations.keys()):
        console.print(f"[{i}] {citations[i]}")
    console.print()