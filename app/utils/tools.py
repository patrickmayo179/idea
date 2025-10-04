from strands import tool
from tavily import TavilyClient
from typing import List

client = TavilyClient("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")
# To install: pip install tavily-python
@tool
def search(query: str):
    response = client.search(
        query=query
    )
    #print(response)
    return response


@tool
def search_site(query: str, link: List[str], start_date: str):
    response = client.search(
    query=query,
    start_date=start_date,
    include_domains=[link]
     )

    return response