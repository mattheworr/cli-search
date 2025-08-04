import argparse
from app.search import get_results
from app.llm import generate_answer
from app.formatter import print_search_results, print_ai_answer, print_citations


def main():
    parser = argparse.ArgumentParser(description="Perplexity CLI clone")
    parser.add_argument("query", type=str, help="Your search query in quotes")
    args = parser.parse_args()

    query = args.query
    print(f"\n[ QUERY ] {query}\n")

    # Search
    results = get_results(query)
    if not results:
        print("No search results found.")
        return

    print_search_results(results)

    # LLM response
    output = generate_answer(query, results)
    print_ai_answer(output["answer"])
    print_citations(output["citations"])


if __name__ == "__main__":
    main()