# @crawlora-org/itchio — itch.io API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted itch.io API.
It exposes 22 API endpoints for indie games, creators, game jam entries and results, devlogs, and sales through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-javascript-homepage). It does not run a browser or scrape itch.io locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by itch.io or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-javascript-pricing)

## Install

```sh
npm install @crawlora-org/itchio
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { ItchioClient } from "@crawlora-org/itchio";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ItchioClient({ apiKey });
const result1 = await client.search({ q: "Celeste" });
console.log(result1);
const result2 = await client.topRated({ page: 1 });
console.log(result2);
```

The client also exports `Client` as an alias for `ItchioClient`. Operation
methods are available directly in camelCase and through the `itchio`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-itchio/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-itchio/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported itch.io API endpoints

This package exposes each route below as a direct method and through the `itchio` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-itchio/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
