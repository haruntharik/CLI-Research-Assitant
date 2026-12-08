import os
from tavily import TavilyClient

client = TavilyClient("Place The API KEY HERE")

def run_research(question: str) -> str:
    response = client.search(
        query=question,
        search_depth="advanced",
        include_favicon=True,
        include_usage=True,
        include_answer=True,
    )
    return format_report(response)


def format_report(response: dict) -> str:
    lines = []

    # Summary answer
    answer = response.get("answer")
    if answer:
        lines += ["SUMMARY", "-" * 60, answer, ""]

    # Sources
    lines += ["SOURCES", "-" * 60]
    for i, r in enumerate(response.get("results", []), 1):
        lines += [
            f"[{i}] {r.get('title', 'Untitled')}",
            f"    URL:       {r.get('url', '')}",
            f"    Relevance: {r.get('score', 0):.2f}",
            f"    Favicon:   {r.get('favicon') or 'n/a'}",
            f"    {r.get('content', '').strip()}",
            "",
        ]

    # Metadata
    usage = response.get("usage") or {}
    lines += [
        "META",
        "-" * 60,
        f"Response time: {response.get('response_time', 'n/a')}s",
        f"Credits used:  {usage.get('credits', 'n/a')}",
    ]

    return "\n".join(lines)