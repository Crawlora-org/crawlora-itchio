# Crawlora itch.io Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `22`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| itchio | `itchio.browse` | `itchio-browse` | `GET /itchio/browse` | `path` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `ItchioBrowseResponse` |  |
| itchio | `itchio.browse_options` | `itchio-browse-options` | `GET /itchio/browse/options` | `path` (query String required) | `ApiKeyAuth` | `ItchioBrowseOptionsResponse` |  |
| itchio | `itchio.bundle` | `itchio-bundle` | `GET /itchio/bundle` | `path` (query String required) | `ApiKeyAuth` | `ItchioBundleResponse` |  |
| itchio | `itchio.catalog` | `itchio-catalog` | `GET /itchio/catalogs/{classification}` | `classification` (path String enum{games, tools, game-assets, comics, books, physical-games, soundtracks, game-mods, misc} required) | `ApiKeyAuth` | `ItchioCatalogResponse` |  |
| itchio | `itchio.creator` | `itchio-creator` | `GET /itchio/creator` | `url` (query String required) | `ApiKeyAuth` | `ItchioCreatorResponse` |  |
| itchio | `itchio.devlogs` | `itchio-devlogs` | `GET /itchio/devlogs` | `sort` (query String enum{new-and-popular, most-recent, most-popular})<br>`project_type` (query String enum{games, game-assets, physical-games, tools, comics, books})<br>`post_type` (query String enum{major-update, postmortems, game-design, tech-discussion, tutorials, post_type-announcement, culture, marketing})<br>`page` (query i64) | `ApiKeyAuth` | `ItchioDevlogsResponse` |  |
| itchio | `itchio.top_rated` | `itchio-top-rated` | `GET /itchio/games/top-rated` | `page` (query i64) | `ApiKeyAuth` | `ItchioTopRatedResponse` |  |
| itchio | `itchio.jams_browse` | `itchio-jams-browse` | `GET /itchio/jams/browse` | `path` (query String)<br>`page` (query i64) | `ApiKeyAuth` | `ItchioJamsBrowseResponse` |  |
| itchio | `itchio.jam_calendar` | `itchio-jam-calendar` | `GET /itchio/jams/calendar` | none | `ApiKeyAuth` | `ItchioJamCalendarResponse` |  |
| itchio | `itchio.jams_entries` | `itchio-jams-entries` | `GET /itchio/jams/entries` | `path` (query String required) | `ApiKeyAuth` | `ItchioJamsEntriesResponse` |  |
| itchio | `itchio.jams_options` | `itchio-jams-options` | `GET /itchio/jams/options` | `path` (query String) | `ApiKeyAuth` | `ItchioJamsOptionsResponse` |  |
| itchio | `itchio.jams_overview` | `itchio-jams-overview` | `GET /itchio/jams/overview` | `path` (query String required) | `ApiKeyAuth` | `ItchioJamsOverviewResponse` |  |
| itchio | `itchio.jams_results` | `itchio-jams-results` | `GET /itchio/jams/results` | `path` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `ItchioJamsResultsResponse` |  |
| itchio | `itchio.jams_results_options` | `itchio-jams-results-options` | `GET /itchio/jams/results/options` | `path` (query String required) | `ApiKeyAuth` | `ItchioJamsResultsOptionsResponse` |  |
| itchio | `itchio.jams_submission` | `itchio-jams-submission` | `GET /itchio/jams/submission` | `path` (query String required) | `ApiKeyAuth` | `ItchioJamsSubmissionResponse` |  |
| itchio | `itchio.project` | `itchio-project` | `GET /itchio/project` | `url` (query String required) | `ApiKeyAuth` | `ItchioProjectResponse` |  |
| itchio | `itchio.project_data` | `itchio-project-data` | `GET /itchio/project/data` | `url` (query String required) | `ApiKeyAuth` | `ItchioProjectDataResponse` |  |
| itchio | `itchio.project_devlog` | `itchio-project-devlog` | `GET /itchio/project/devlog` | `url` (query String required) | `ApiKeyAuth` | `ItchioProjectDevlogResponse` |  |
| itchio | `itchio.sale` | `itchio-sale` | `GET /itchio/sale` | `path` (query String required) | `ApiKeyAuth` | `ItchioSaleResponse` |  |
| itchio | `itchio.sales` | `itchio-sales` | `GET /itchio/sales` | `type` (query String enum{sales, bundles, co-op})<br>`goal` (query String enum{all, with-goal}) | `ApiKeyAuth` | `ItchioSalesResponse` |  |
| itchio | `itchio.search` | `itchio-search` | `GET /itchio/search` | `q` (query String required)<br>`type` (query String enum{projects, jams})<br>`facets` (query String)<br>`jam_state` (query String enum{before, during_submit, during_voting, finished}) | `ApiKeyAuth` | `ItchioSearchResponse` |  |
| itchio | `itchio.tags` | `itchio-tags` | `GET /itchio/tags/{classification}` | `classification` (path String enum{games, tools, game-assets, comics, books, physical-games, soundtracks, game-mods, misc} required) | `ApiKeyAuth` | `ItchioTagsResponse` |  |
