# Crawlora itch.io API client for PHP (`crawlora/itchio`)

This PHP package calls Crawlora's hosted itch.io API at `https://api.crawlora.net/api/v1`. It exposes 22 endpoints covering indie games, creators, game jam entries and results, devlogs, and sales. It does not call or scrape itch.io directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-php-pricing)

## Install

```sh
composer require crawlora/itchio
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Itchio\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("itchio-search", ['q' => 'Celeste']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 22 API operations.

## Supported itch.io API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-itchio/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-itchio). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-itchio/blob/main/docs/usage.md).
