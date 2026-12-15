import os

from crawlora_itchio import ItchioClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ItchioClient(api_key=api_key) as client:
    search = client.search(q='Celeste')
    print('search', search)
    top_rated = client.top_rated(page=1)
    print('top_rated', top_rated)
