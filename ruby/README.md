# Crawlora itch.io API client for Ruby (`crawlora-itchio`)

This Ruby gem calls Crawlora's hosted itch.io API at `https://api.crawlora.net/api/v1`. It exposes 22 endpoints covering indie games, creators, game jam entries and results, devlogs, and sales; it does not call or scrape itch.io directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-ruby-pricing)

## Install

```ruby
gem "crawlora-itchio"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/itchio"

client = Crawlora::Itchio::Client.new
result = client.request("itchio-search", JSON.parse("{\"q\": \"Celeste\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 22 API operations.

```ruby
client = Crawlora::Itchio::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported itch.io API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-itchio/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-itchio) for account setup, the API operation reference, and release history.
