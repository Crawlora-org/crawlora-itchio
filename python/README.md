# crawlora-itchio — itch.io API client for Python

Python client for Crawlora's hosted itch.io API. It exposes 22 API endpoints covering indie games, creators, game jam entries and results, devlogs, and sales. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-python-homepage); the package does not run a browser or scrape
itch.io locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
itch.io or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-python-pricing)

## Install

```sh
python -m pip install crawlora-itchio
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_itchio import ItchioClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ItchioClient(api_key=api_key) as client:
    result_1 = client.search(q='Celeste')
    print(result_1)
    result_2 = client.top_rated(page=1)
    print(result_2)
```

The package also exports `Client` as an alias for `ItchioClient`. Operation
methods are available directly in snake_case and through the `itchio`
group. The async package client is `AsyncItchioClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-itchio/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-itchio/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_itchio import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='Celeste')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-itchio/blob/main/examples/python.py) for a complete usage example.

## Supported itch.io API endpoints

This package exposes every route below through direct snake_case methods and the `itchio` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-itchio/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/itchio/browse` | `itchio-browse` | Browse itch.io projects by native filter path |
| `GET` | `/itchio/browse/options` | `itchio-browse-options` | Discover itch.io catalog filters and sorts |
| `GET` | `/itchio/bundle` | `itchio-bundle` | Get one itch.io co-op or charity bundle |
| `GET` | `/itchio/catalogs/{classification}` | `itchio-catalog` | Get a native itch.io classification index |
| `GET` | `/itchio/creator` | `itchio-creator` | Get an itch.io creator's public page |
| `GET` | `/itchio/devlogs` | `itchio-devlogs` | Browse itch.io devlog posts |
| `GET` | `/itchio/games/top-rated` | `itchio-top-rated` | Get a native top-rated games page |
| `GET` | `/itchio/jams/browse` | `itchio-jams-browse` | Browse itch.io game jams |
| `GET` | `/itchio/jams/calendar` | `itchio-jam-calendar` | Get itch.io game-jam calendar |
| `GET` | `/itchio/jams/entries` | `itchio-jams-entries` | Read itch.io game-jam submissions |
| `GET` | `/itchio/jams/options` | `itchio-jams-options` | Discover itch.io game-jam filters and sorts |
| `GET` | `/itchio/jams/overview` | `itchio-jams-overview` | Read itch.io game-jam overview |
| `GET` | `/itchio/jams/results` | `itchio-jams-results` | Read itch.io game-jam results |
| `GET` | `/itchio/jams/results/options` | `itchio-jams-results-options` | Discover itch.io game-jam ranking criteria |
| `GET` | `/itchio/jams/submission` | `itchio-jams-submission` | Read itch.io jam submission metadata and scores |
| `GET` | `/itchio/project` | `itchio-project` | Get itch.io public project details |
| `GET` | `/itchio/project/data` | `itchio-project-data` | Get an itch.io project's public data.json |
| `GET` | `/itchio/project/devlog` | `itchio-project-devlog` | List an itch.io project's devlog posts |
| `GET` | `/itchio/sale` | `itchio-sale` | Get one itch.io sale |
| `GET` | `/itchio/sales` | `itchio-sales` | List itch.io sales and bundles |
| `GET` | `/itchio/search` | `itchio-search` | Search itch.io projects or jams |
| `GET` | `/itchio/tags/{classification}` | `itchio-tags` | Get native itch.io picker options |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
