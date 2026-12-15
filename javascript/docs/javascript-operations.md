# Crawlora itch.io JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `22`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| itchio | `itchio.browse` | `itchio-browse` | `GET /itchio/browse` | `path` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `ItchioBrowseResponse` |  |
| itchio | `itchio.browseOptions` | `itchio-browse-options` | `GET /itchio/browse/options` | `path` (query string required) | `ApiKeyAuth` | `ItchioBrowseOptionsResponse` |  |
| itchio | `itchio.bundle` | `itchio-bundle` | `GET /itchio/bundle` | `path` (query string required) | `ApiKeyAuth` | `ItchioBundleResponse` |  |
| itchio | `itchio.catalog` | `itchio-catalog` | `GET /itchio/catalogs/{classification}` | `classification` (path "games" \| "tools" \| "game-assets" \| "comics" \| "books" \| "physical-games" \| "soundtracks" \| "game-mods" \| "misc" required) | `ApiKeyAuth` | `ItchioCatalogResponse` |  |
| itchio | `itchio.creator` | `itchio-creator` | `GET /itchio/creator` | `url` (query string required) | `ApiKeyAuth` | `ItchioCreatorResponse` |  |
| itchio | `itchio.devlogs` | `itchio-devlogs` | `GET /itchio/devlogs` | `sort` (query "new-and-popular" \| "most-recent" \| "most-popular")<br>`project_type` (query "games" \| "game-assets" \| "physical-games" \| "tools" \| "comics" \| "books")<br>`post_type` (query "major-update" \| "postmortems" \| "game-design" \| "tech-discussion" \| "tutorials" \| "post_type-announcement" \| "culture" \| "marketing")<br>`page` (query number) | `ApiKeyAuth` | `ItchioDevlogsResponse` |  |
| itchio | `itchio.topRated` | `itchio-top-rated` | `GET /itchio/games/top-rated` | `page` (query number) | `ApiKeyAuth` | `ItchioTopRatedResponse` |  |
| itchio | `itchio.jamsBrowse` | `itchio-jams-browse` | `GET /itchio/jams/browse` | `path` (query string)<br>`page` (query number) | `ApiKeyAuth` | `ItchioJamsBrowseResponse` |  |
| itchio | `itchio.jamCalendar` | `itchio-jam-calendar` | `GET /itchio/jams/calendar` | none | `ApiKeyAuth` | `ItchioJamCalendarResponse` |  |
| itchio | `itchio.jamsEntries` | `itchio-jams-entries` | `GET /itchio/jams/entries` | `path` (query string required) | `ApiKeyAuth` | `ItchioJamsEntriesResponse` |  |
| itchio | `itchio.jamsOptions` | `itchio-jams-options` | `GET /itchio/jams/options` | `path` (query string) | `ApiKeyAuth` | `ItchioJamsOptionsResponse` |  |
| itchio | `itchio.jamsOverview` | `itchio-jams-overview` | `GET /itchio/jams/overview` | `path` (query string required) | `ApiKeyAuth` | `ItchioJamsOverviewResponse` |  |
| itchio | `itchio.jamsResults` | `itchio-jams-results` | `GET /itchio/jams/results` | `path` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `ItchioJamsResultsResponse` |  |
| itchio | `itchio.jamsResultsOptions` | `itchio-jams-results-options` | `GET /itchio/jams/results/options` | `path` (query string required) | `ApiKeyAuth` | `ItchioJamsResultsOptionsResponse` |  |
| itchio | `itchio.jamsSubmission` | `itchio-jams-submission` | `GET /itchio/jams/submission` | `path` (query string required) | `ApiKeyAuth` | `ItchioJamsSubmissionResponse` |  |
| itchio | `itchio.project` | `itchio-project` | `GET /itchio/project` | `url` (query string required) | `ApiKeyAuth` | `ItchioProjectResponse` |  |
| itchio | `itchio.projectData` | `itchio-project-data` | `GET /itchio/project/data` | `url` (query string required) | `ApiKeyAuth` | `ItchioProjectDataResponse` |  |
| itchio | `itchio.projectDevlog` | `itchio-project-devlog` | `GET /itchio/project/devlog` | `url` (query string required) | `ApiKeyAuth` | `ItchioProjectDevlogResponse` |  |
| itchio | `itchio.sale` | `itchio-sale` | `GET /itchio/sale` | `path` (query string required) | `ApiKeyAuth` | `ItchioSaleResponse` |  |
| itchio | `itchio.sales` | `itchio-sales` | `GET /itchio/sales` | `type` (query "sales" \| "bundles" \| "co-op")<br>`goal` (query "all" \| "with-goal") | `ApiKeyAuth` | `ItchioSalesResponse` |  |
| itchio | `itchio.search` | `itchio-search` | `GET /itchio/search` | `q` (query string required)<br>`type` (query "projects" \| "jams")<br>`facets` (query string)<br>`jam_state` (query "before" \| "during_submit" \| "during_voting" \| "finished") | `ApiKeyAuth` | `ItchioSearchResponse` |  |
| itchio | `itchio.tags` | `itchio-tags` | `GET /itchio/tags/{classification}` | `classification` (path "games" \| "tools" \| "game-assets" \| "comics" \| "books" \| "physical-games" \| "soundtracks" \| "game-mods" \| "misc" required) | `ApiKeyAuth` | `ItchioTagsResponse` |  |
