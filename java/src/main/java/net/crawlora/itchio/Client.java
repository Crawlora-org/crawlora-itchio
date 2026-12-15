package net.crawlora.itchio;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the itch.io endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 22;
    public static final List<String> OPERATION_IDS = List.of(
            "itchio-browse",
            "itchio-browse-options",
            "itchio-bundle",
            "itchio-catalog",
            "itchio-creator",
            "itchio-devlogs",
            "itchio-jam-calendar",
            "itchio-jams-browse",
            "itchio-jams-entries",
            "itchio-jams-options",
            "itchio-jams-overview",
            "itchio-jams-results",
            "itchio-jams-results-options",
            "itchio-jams-submission",
            "itchio-project",
            "itchio-project-data",
            "itchio-project-devlog",
            "itchio-sale",
            "itchio-sales",
            "itchio-search",
            "itchio-tags",
            "itchio-top-rated"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("itchio-browse", new Operation("itchio-browse", "GET", "/itchio/browse", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-browse-options", new Operation("itchio-browse-options", "GET", "/itchio/browse/options", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-bundle", new Operation("itchio-bundle", "GET", "/itchio/bundle", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-catalog", new Operation("itchio-catalog", "GET", "/itchio/catalogs/{classification}", Map.ofEntries(Map.entry("classification", new Param("classification", "path", true, "string", List.of("games", "tools", "game-assets", "comics", "books", "physical-games", "soundtracks", "game-mods", "misc"), "csv"))), List.of("application/json")));
        operations.put("itchio-creator", new Operation("itchio-creator", "GET", "/itchio/creator", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-devlogs", new Operation("itchio-devlogs", "GET", "/itchio/devlogs", Map.ofEntries(Map.entry("sort", new Param("sort", "query", false, "string", List.of("new-and-popular", "most-recent", "most-popular"), "csv")), Map.entry("project_type", new Param("project_type", "query", false, "string", List.of("games", "game-assets", "physical-games", "tools", "comics", "books"), "csv")), Map.entry("post_type", new Param("post_type", "query", false, "string", List.of("major-update", "postmortems", "game-design", "tech-discussion", "tutorials", "post_type-announcement", "culture", "marketing"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-top-rated", new Operation("itchio-top-rated", "GET", "/itchio/games/top-rated", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-jams-browse", new Operation("itchio-jams-browse", "GET", "/itchio/jams/browse", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-jam-calendar", new Operation("itchio-jam-calendar", "GET", "/itchio/jams/calendar", Map.of(), List.of("application/json")));
        operations.put("itchio-jams-entries", new Operation("itchio-jams-entries", "GET", "/itchio/jams/entries", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-jams-options", new Operation("itchio-jams-options", "GET", "/itchio/jams/options", Map.ofEntries(Map.entry("path", new Param("path", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-jams-overview", new Operation("itchio-jams-overview", "GET", "/itchio/jams/overview", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-jams-results", new Operation("itchio-jams-results", "GET", "/itchio/jams/results", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-jams-results-options", new Operation("itchio-jams-results-options", "GET", "/itchio/jams/results/options", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-jams-submission", new Operation("itchio-jams-submission", "GET", "/itchio/jams/submission", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-project", new Operation("itchio-project", "GET", "/itchio/project", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-project-data", new Operation("itchio-project-data", "GET", "/itchio/project/data", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-project-devlog", new Operation("itchio-project-devlog", "GET", "/itchio/project/devlog", Map.ofEntries(Map.entry("url", new Param("url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-sale", new Operation("itchio-sale", "GET", "/itchio/sale", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("itchio-sales", new Operation("itchio-sales", "GET", "/itchio/sales", Map.ofEntries(Map.entry("type", new Param("type", "query", false, "string", List.of("sales", "bundles", "co-op"), "csv")), Map.entry("goal", new Param("goal", "query", false, "string", List.of("all", "with-goal"), "csv"))), List.of("application/json")));
        operations.put("itchio-search", new Operation("itchio-search", "GET", "/itchio/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("projects", "jams"), "csv")), Map.entry("facets", new Param("facets", "query", false, "string", List.of(), "csv")), Map.entry("jam_state", new Param("jam_state", "query", false, "string", List.of("before", "during_submit", "during_voting", "finished"), "csv"))), List.of("application/json")));
        operations.put("itchio-tags", new Operation("itchio-tags", "GET", "/itchio/tags/{classification}", Map.ofEntries(Map.entry("classification", new Param("classification", "path", true, "string", List.of("games", "tools", "game-assets", "comics", "books", "physical-games", "soundtracks", "game-mods", "misc"), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown itch.io operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object browse(Map<String, ?> params) { return request("itchio-browse", params); }
    public Object browseOptions(Map<String, ?> params) { return request("itchio-browse-options", params); }
    public Object bundle(Map<String, ?> params) { return request("itchio-bundle", params); }
    public Object catalog(Map<String, ?> params) { return request("itchio-catalog", params); }
    public Object creator(Map<String, ?> params) { return request("itchio-creator", params); }
    public Object devlogs(Map<String, ?> params) { return request("itchio-devlogs", params); }
    public Object topRated(Map<String, ?> params) { return request("itchio-top-rated", params); }
    public Object jamsBrowse(Map<String, ?> params) { return request("itchio-jams-browse", params); }
    public Object jamCalendar(Map<String, ?> params) { return request("itchio-jam-calendar", params); }
    public Object jamsEntries(Map<String, ?> params) { return request("itchio-jams-entries", params); }
    public Object jamsOptions(Map<String, ?> params) { return request("itchio-jams-options", params); }
    public Object jamsOverview(Map<String, ?> params) { return request("itchio-jams-overview", params); }
    public Object jamsResults(Map<String, ?> params) { return request("itchio-jams-results", params); }
    public Object jamsResultsOptions(Map<String, ?> params) { return request("itchio-jams-results-options", params); }
    public Object jamsSubmission(Map<String, ?> params) { return request("itchio-jams-submission", params); }
    public Object project(Map<String, ?> params) { return request("itchio-project", params); }
    public Object projectData(Map<String, ?> params) { return request("itchio-project-data", params); }
    public Object projectDevlog(Map<String, ?> params) { return request("itchio-project-devlog", params); }
    public Object sale(Map<String, ?> params) { return request("itchio-sale", params); }
    public Object sales(Map<String, ?> params) { return request("itchio-sales", params); }
    public Object search(Map<String, ?> params) { return request("itchio-search", params); }
    public Object tags(Map<String, ?> params) { return request("itchio-tags", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
