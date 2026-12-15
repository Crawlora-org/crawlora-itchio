<?php

declare(strict_types=1);

namespace Crawlora\Itchio;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'itchio';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 22;
    public const OPERATION_IDS = ["itchio-browse", "itchio-browse-options", "itchio-bundle", "itchio-catalog", "itchio-creator", "itchio-devlogs", "itchio-jam-calendar", "itchio-jams-browse", "itchio-jams-entries", "itchio-jams-options", "itchio-jams-overview", "itchio-jams-results", "itchio-jams-results-options", "itchio-jams-submission", "itchio-project", "itchio-project-data", "itchio-project-devlog", "itchio-sale", "itchio-sales", "itchio-search", "itchio-tags", "itchio-top-rated"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"itchio-browse": {"bodyParam": null, "bodyRequired": false, "id": "itchio-browse", "method": "GET", "params": [{"description": "Relative native catalog path, such as /games/top-rated/tag-horror", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/games/top-rated"}, {"default": 1, "description": "Native one-based page", "in": "query", "maximum": 100000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/itchio/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "itchio-browse-options": {"bodyParam": null, "bodyRequired": false, "id": "itchio-browse-options", "method": "GET", "params": [{"description": "Relative native catalog path, such as /games or /tools/newest", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/games"}], "path": "/itchio/browse/options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-bundle": {"bodyParam": null, "bodyRequired": false, "id": "itchio-bundle", "method": "GET", "params": [{"description": "Native relative bundle path from itchio-sales, e.g. /b/4047/pay-what-you-want-bundle", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/b/4047/pay-what-you-want-bundle"}], "path": "/itchio/bundle", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-catalog": {"bodyParam": null, "bodyRequired": false, "id": "itchio-catalog", "method": "GET", "params": [{"description": "Website catalog context", "enum": ["games", "tools", "game-assets", "comics", "books", "physical-games", "soundtracks", "game-mods", "misc"], "in": "path", "name": "classification", "required": true, "type": "string", "x-example": "games"}], "path": "/itchio/catalogs/{classification}", "pathParams": ["classification"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "itchio-creator": {"bodyParam": null, "bodyRequired": false, "id": "itchio-creator", "method": "GET", "params": [{"description": "Public creator profile URL, e.g. https://olmewe.itch.io/", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://olmewe.itch.io/"}], "path": "/itchio/creator", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-devlogs": {"bodyParam": null, "bodyRequired": false, "id": "itchio-devlogs", "method": "GET", "params": [{"default": "new-and-popular", "description": "Native sort", "enum": ["new-and-popular", "most-recent", "most-popular"], "in": "query", "name": "sort", "type": "string"}, {"description": "Native project type", "enum": ["games", "game-assets", "physical-games", "tools", "comics", "books"], "in": "query", "name": "project_type", "type": "string"}, {"description": "Native post type", "enum": ["major-update", "postmortems", "game-design", "tech-discussion", "tutorials", "post_type-announcement", "culture", "marketing"], "in": "query", "name": "post_type", "type": "string"}, {"default": 1, "description": "Native one-based page", "in": "query", "maximum": 100000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/itchio/devlogs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["new-and-popular", "most-recent", "most-popular"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["games", "game-assets", "physical-games", "tools", "comics", "books"], "in": "query", "name": "project_type", "type": "string"}, {"enum": ["major-update", "postmortems", "game-design", "tech-discussion", "tutorials", "post_type-announcement", "culture", "marketing"], "in": "query", "name": "post_type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "itchio-jam-calendar": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jam-calendar", "method": "GET", "params": [], "path": "/itchio/jams/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "itchio-jams-browse": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-browse", "method": "GET", "params": [{"default": "/jams/upcoming", "description": "Native relative path from jam options", "in": "query", "name": "path", "type": "string"}, {"default": 1, "description": "One-based native page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/itchio/jams/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "itchio-jams-entries": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-entries", "method": "GET", "params": [{"description": "Native relative /jam/slug/entries path linked by a public jam", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/jam/gmtk-jam-2026/entries"}], "path": "/itchio/jams/entries", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-jams-options": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-options", "method": "GET", "params": [{"default": "/jams/upcoming", "description": "Native relative jam destination", "in": "query", "name": "path", "type": "string"}], "path": "/itchio/jams/options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-jams-overview": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-overview", "method": "GET", "params": [{"description": "Native relative /jam/slug destination from jam browse", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/jam/godot-wild-jam-99"}], "path": "/itchio/jams/overview", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-jams-results": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-results", "method": "GET", "params": [{"description": "Relative result destination from jam results options", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/jam/gmtk-jam-2026/results"}, {"default": 1, "description": "One-based native page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/itchio/jams/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "itchio-jams-results-options": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-results-options", "method": "GET", "params": [{"description": "Root relative /jam/slug/results destination", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/jam/gmtk-jam-2026/results"}], "path": "/itchio/jams/results/options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-jams-submission": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-submission", "method": "GET", "params": [{"description": "Native relative /jam/slug/rate/project-id link from entries or results", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/jam/gmtk-jam-2026/rate/4794047"}], "path": "/itchio/jams/submission", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-project": {"bodyParam": null, "bodyRequired": false, "id": "itchio-project", "method": "GET", "params": [{"description": "Public HTTPS creator.itch.io/project URL without query or fragment", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://olmewe.itch.io/veadotube-mini"}], "path": "/itchio/project", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-project-data": {"bodyParam": null, "bodyRequired": false, "id": "itchio-project-data", "method": "GET", "params": [{"description": "Public HTTPS creator.itch.io project URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://olmewe.itch.io/veadotube-mini"}], "path": "/itchio/project/data", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-project-devlog": {"bodyParam": null, "bodyRequired": false, "id": "itchio-project-devlog", "method": "GET", "params": [{"description": "Public HTTPS creator.itch.io project URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://olmewe.itch.io/veadotube-mini"}], "path": "/itchio/project/devlog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-sale": {"bodyParam": null, "bodyRequired": false, "id": "itchio-sale", "method": "GET", "params": [{"description": "Native relative sale path from itchio-sales, e.g. /s/215259/autumn-sale", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/s/225586/pugs-sale"}], "path": "/itchio/sale", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-sales": {"bodyParam": null, "bodyRequired": false, "id": "itchio-sales", "method": "GET", "params": [{"default": "sales", "description": "Native listing type", "enum": ["sales", "bundles", "co-op"], "in": "query", "name": "type", "type": "string"}, {"default": "all", "description": "Native Goals filter", "enum": ["all", "with-goal"], "in": "query", "name": "goal", "type": "string"}], "path": "/itchio/sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["sales", "bundles", "co-op"], "in": "query", "name": "type", "type": "string"}, {"enum": ["all", "with-goal"], "in": "query", "name": "goal", "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-search": {"bodyParam": null, "bodyRequired": false, "id": "itchio-search", "method": "GET", "params": [{"description": "Search text, 1-200 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "celeste"}, {"default": "projects", "description": "Native result type", "enum": ["projects", "jams"], "in": "query", "name": "type", "type": "string"}, {"description": "One native facet token from facet_groups, e.g. c.1, tg.platformer, p.web, m.free, ai.gfx (type=projects only)", "in": "query", "name": "facets", "type": "string"}, {"description": "Native jam state (type=jams only)", "enum": ["before", "during_submit", "during_voting", "finished"], "in": "query", "name": "jam_state", "type": "string"}], "path": "/itchio/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["projects", "jams"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "facets", "type": "string"}, {"enum": ["before", "during_submit", "during_voting", "finished"], "in": "query", "name": "jam_state", "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-tags": {"bodyParam": null, "bodyRequired": false, "id": "itchio-tags", "method": "GET", "params": [{"description": "Website catalog context", "enum": ["games", "tools", "game-assets", "comics", "books", "physical-games", "soundtracks", "game-mods", "misc"], "in": "path", "name": "classification", "required": true, "type": "string", "x-example": "games"}], "path": "/itchio/tags/{classification}", "pathParams": ["classification"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "itchio-top-rated": {"bodyParam": null, "bodyRequired": false, "id": "itchio-top-rated", "method": "GET", "params": [{"default": 1, "description": "Native one-based page", "in": "query", "maximum": 100000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/itchio/games/top-rated", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-itchio-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-browse", $params, $responseType);
    }
    public function browse_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-browse-options", $params, $responseType);
    }
    public function bundle(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-bundle", $params, $responseType);
    }
    public function catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-catalog", $params, $responseType);
    }
    public function creator(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-creator", $params, $responseType);
    }
    public function devlogs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-devlogs", $params, $responseType);
    }
    public function top_rated(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-top-rated", $params, $responseType);
    }
    public function jams_browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-jams-browse", $params, $responseType);
    }
    public function jam_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-jam-calendar", $params, $responseType);
    }
    public function jams_entries(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-jams-entries", $params, $responseType);
    }
    public function jams_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-jams-options", $params, $responseType);
    }
    public function jams_overview(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-jams-overview", $params, $responseType);
    }
    public function jams_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-jams-results", $params, $responseType);
    }
    public function jams_results_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-jams-results-options", $params, $responseType);
    }
    public function jams_submission(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-jams-submission", $params, $responseType);
    }
    public function project(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-project", $params, $responseType);
    }
    public function project_data(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-project-data", $params, $responseType);
    }
    public function project_devlog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-project-devlog", $params, $responseType);
    }
    public function sale(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-sale", $params, $responseType);
    }
    public function sales(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-sales", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-search", $params, $responseType);
    }
    public function tags(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("itchio-tags", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
