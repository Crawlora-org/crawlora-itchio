# itch.io API endpoint reference and client usage

This reference lists all 22 public itch.io API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/itchio`, `crawlora-itchio`, and `crawlora-itchio` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape itch.io locally; Crawlora is independent from and not endorsed by itch.io or its owners.

The package tracks the public API contract revision `sha256:bdfae9fd23213d151e80d06cef25bd91e6f9b40c4cc33dd102b1e52631ca5fbf` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `itchio`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `browse` | `browse` | `itchio.browse` | `GET /itchio/browse` | `path` (query, required), `page` (query, optional) | Browse itch.io projects by native filter path |
| `browseOptions` | `browse_options` | `itchio.browse_options` | `GET /itchio/browse/options` | `path` (query, required) | Discover itch.io catalog filters and sorts |
| `bundle` | `bundle` | `itchio.bundle` | `GET /itchio/bundle` | `path` (query, required) | Get one itch.io co-op or charity bundle |
| `catalog` | `catalog` | `itchio.catalog` | `GET /itchio/catalogs/{classification}` | `classification` (path, required; values: `games`, `tools`, `game-assets`, `comics`, `books`, `physical-games`, `soundtracks`, `game-mods`, `misc`) | Get a native itch.io classification index |
| `creator` | `creator` | `itchio.creator` | `GET /itchio/creator` | `url` (query, required) | Get an itch.io creator's public page |
| `devlogs` | `devlogs` | `itchio.devlogs` | `GET /itchio/devlogs` | `sort` (query, optional; values: `new-and-popular`, `most-recent`, `most-popular`), `project_type` (query, optional; values: `games`, `game-assets`, `physical-games`, `tools`, `comics`, `books`), `post_type` (query, optional; values: `major-update`, `postmortems`, `game-design`, `tech-discussion`, `tutorials`, `post_type-announcement`, `culture`, `marketing`), `page` (query, optional) | Browse itch.io devlog posts |
| `jamCalendar` | `jam_calendar` | `itchio.jam_calendar` | `GET /itchio/jams/calendar` | — | Get itch.io game-jam calendar |
| `jamsBrowse` | `jams_browse` | `itchio.jams_browse` | `GET /itchio/jams/browse` | `path` (query, optional), `page` (query, optional) | Browse itch.io game jams |
| `jamsEntries` | `jams_entries` | `itchio.jams_entries` | `GET /itchio/jams/entries` | `path` (query, required) | Read itch.io game-jam submissions |
| `jamsOptions` | `jams_options` | `itchio.jams_options` | `GET /itchio/jams/options` | `path` (query, optional) | Discover itch.io game-jam filters and sorts |
| `jamsOverview` | `jams_overview` | `itchio.jams_overview` | `GET /itchio/jams/overview` | `path` (query, required) | Read itch.io game-jam overview |
| `jamsResults` | `jams_results` | `itchio.jams_results` | `GET /itchio/jams/results` | `path` (query, required), `page` (query, optional) | Read itch.io game-jam results |
| `jamsResultsOptions` | `jams_results_options` | `itchio.jams_results_options` | `GET /itchio/jams/results/options` | `path` (query, required) | Discover itch.io game-jam ranking criteria |
| `jamsSubmission` | `jams_submission` | `itchio.jams_submission` | `GET /itchio/jams/submission` | `path` (query, required) | Read itch.io jam submission metadata and scores |
| `project` | `project` | `itchio.project` | `GET /itchio/project` | `url` (query, required) | Get itch.io public project details |
| `projectData` | `project_data` | `itchio.project_data` | `GET /itchio/project/data` | `url` (query, required) | Get an itch.io project's public data.json |
| `projectDevlog` | `project_devlog` | `itchio.project_devlog` | `GET /itchio/project/devlog` | `url` (query, required) | List an itch.io project's devlog posts |
| `sale` | `sale` | `itchio.sale` | `GET /itchio/sale` | `path` (query, required) | Get one itch.io sale |
| `sales` | `sales` | `itchio.sales` | `GET /itchio/sales` | `type` (query, optional; values: `sales`, `bundles`, `co-op`), `goal` (query, optional; values: `all`, `with-goal`) | List itch.io sales and bundles |
| `search` | `search` | `itchio.search` | `GET /itchio/search` | `q` (query, required), `type` (query, optional; values: `projects`, `jams`), `facets` (query, optional), `jam_state` (query, optional; values: `before`, `during_submit`, `during_voting`, `finished`) | Search itch.io projects or jams |
| `tags` | `tags` | `itchio.tags` | `GET /itchio/tags/{classification}` | `classification` (path, required; values: `games`, `tools`, `game-assets`, `comics`, `books`, `physical-games`, `soundtracks`, `game-mods`, `misc`) | Get native itch.io picker options |
| `topRated` | `top_rated` | `itchio.top_rated` | `GET /itchio/games/top-rated` | `page` (query, optional) | Get a native top-rated games page |

## Client forms

- JavaScript: import `ItchioClient` (also exported as `Client`) from `@crawlora-org/itchio`; use `new ItchioClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ItchioClient` (also exported as `Client`) from `crawlora_itchio`; use `with ItchioClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncItchioClient`, used with `async with` and `await`.
- Rust: add `crawlora-itchio` with Cargo; import `Client` and the generated operation parameter struct, then call `client.itchio.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-itchio/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
