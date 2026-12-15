# Crawlora itch.io API client for Java

The official Java client for Crawlora's hosted itch.io API. It exposes 22 endpoints covering indie games, creators, game jam entries and results, devlogs, and sales. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-itchio</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-java-console) to get an API key.

```java
import net.crawlora.itchio.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "Celeste")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported itch.io API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-itchio/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-itchio)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-java-api-docs)
