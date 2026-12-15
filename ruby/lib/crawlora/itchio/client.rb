require "json"
require "net/http"
require "uri"

module Crawlora
  module Itchio
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"itchio-browse": {"bodyParam": null, "bodyRequired": false, "id": "itchio-browse", "method": "GET", "params": [{"description": "Relative native catalog path, such as /games/top-rated/tag-horror", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/games/top-rated"}, {"default": 1, "description": "Native one-based page", "in": "query", "maximum": 100000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/itchio/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "itchio-browse-options": {"bodyParam": null, "bodyRequired": false, "id": "itchio-browse-options", "method": "GET", "params": [{"description": "Relative native catalog path, such as /games or /tools/newest", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/games"}], "path": "/itchio/browse/options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-bundle": {"bodyParam": null, "bodyRequired": false, "id": "itchio-bundle", "method": "GET", "params": [{"description": "Native relative bundle path from itchio-sales, e.g. /b/4047/pay-what-you-want-bundle", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/b/4047/pay-what-you-want-bundle"}], "path": "/itchio/bundle", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-catalog": {"bodyParam": null, "bodyRequired": false, "id": "itchio-catalog", "method": "GET", "params": [{"description": "Website catalog context", "enum": ["games", "tools", "game-assets", "comics", "books", "physical-games", "soundtracks", "game-mods", "misc"], "in": "path", "name": "classification", "required": true, "type": "string", "x-example": "games"}], "path": "/itchio/catalogs/{classification}", "pathParams": ["classification"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "itchio-creator": {"bodyParam": null, "bodyRequired": false, "id": "itchio-creator", "method": "GET", "params": [{"description": "Public creator profile URL, e.g. https://olmewe.itch.io/", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://olmewe.itch.io/"}], "path": "/itchio/creator", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-devlogs": {"bodyParam": null, "bodyRequired": false, "id": "itchio-devlogs", "method": "GET", "params": [{"default": "new-and-popular", "description": "Native sort", "enum": ["new-and-popular", "most-recent", "most-popular"], "in": "query", "name": "sort", "type": "string"}, {"description": "Native project type", "enum": ["games", "game-assets", "physical-games", "tools", "comics", "books"], "in": "query", "name": "project_type", "type": "string"}, {"description": "Native post type", "enum": ["major-update", "postmortems", "game-design", "tech-discussion", "tutorials", "post_type-announcement", "culture", "marketing"], "in": "query", "name": "post_type", "type": "string"}, {"default": 1, "description": "Native one-based page", "in": "query", "maximum": 100000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/itchio/devlogs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["new-and-popular", "most-recent", "most-popular"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["games", "game-assets", "physical-games", "tools", "comics", "books"], "in": "query", "name": "project_type", "type": "string"}, {"enum": ["major-update", "postmortems", "game-design", "tech-discussion", "tutorials", "post_type-announcement", "culture", "marketing"], "in": "query", "name": "post_type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "itchio-jam-calendar": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jam-calendar", "method": "GET", "params": [], "path": "/itchio/jams/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "itchio-jams-browse": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-browse", "method": "GET", "params": [{"default": "/jams/upcoming", "description": "Native relative path from jam options", "in": "query", "name": "path", "type": "string"}, {"default": 1, "description": "One-based native page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/itchio/jams/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "itchio-jams-entries": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-entries", "method": "GET", "params": [{"description": "Native relative /jam/slug/entries path linked by a public jam", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/jam/gmtk-jam-2026/entries"}], "path": "/itchio/jams/entries", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-jams-options": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-options", "method": "GET", "params": [{"default": "/jams/upcoming", "description": "Native relative jam destination", "in": "query", "name": "path", "type": "string"}], "path": "/itchio/jams/options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-jams-overview": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-overview", "method": "GET", "params": [{"description": "Native relative /jam/slug destination from jam browse", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/jam/godot-wild-jam-99"}], "path": "/itchio/jams/overview", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-jams-results": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-results", "method": "GET", "params": [{"description": "Relative result destination from jam results options", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/jam/gmtk-jam-2026/results"}, {"default": 1, "description": "One-based native page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/itchio/jams/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "itchio-jams-results-options": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-results-options", "method": "GET", "params": [{"description": "Root relative /jam/slug/results destination", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/jam/gmtk-jam-2026/results"}], "path": "/itchio/jams/results/options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-jams-submission": {"bodyParam": null, "bodyRequired": false, "id": "itchio-jams-submission", "method": "GET", "params": [{"description": "Native relative /jam/slug/rate/project-id link from entries or results", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/jam/gmtk-jam-2026/rate/4794047"}], "path": "/itchio/jams/submission", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-project": {"bodyParam": null, "bodyRequired": false, "id": "itchio-project", "method": "GET", "params": [{"description": "Public HTTPS creator.itch.io/project URL without query or fragment", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://olmewe.itch.io/veadotube-mini"}], "path": "/itchio/project", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-project-data": {"bodyParam": null, "bodyRequired": false, "id": "itchio-project-data", "method": "GET", "params": [{"description": "Public HTTPS creator.itch.io project URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://olmewe.itch.io/veadotube-mini"}], "path": "/itchio/project/data", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-project-devlog": {"bodyParam": null, "bodyRequired": false, "id": "itchio-project-devlog", "method": "GET", "params": [{"description": "Public HTTPS creator.itch.io project URL", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://olmewe.itch.io/veadotube-mini"}], "path": "/itchio/project/devlog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-sale": {"bodyParam": null, "bodyRequired": false, "id": "itchio-sale", "method": "GET", "params": [{"description": "Native relative sale path from itchio-sales, e.g. /s/215259/autumn-sale", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/s/225586/pugs-sale"}], "path": "/itchio/sale", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-sales": {"bodyParam": null, "bodyRequired": false, "id": "itchio-sales", "method": "GET", "params": [{"default": "sales", "description": "Native listing type", "enum": ["sales", "bundles", "co-op"], "in": "query", "name": "type", "type": "string"}, {"default": "all", "description": "Native Goals filter", "enum": ["all", "with-goal"], "in": "query", "name": "goal", "type": "string"}], "path": "/itchio/sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["sales", "bundles", "co-op"], "in": "query", "name": "type", "type": "string"}, {"enum": ["all", "with-goal"], "in": "query", "name": "goal", "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-search": {"bodyParam": null, "bodyRequired": false, "id": "itchio-search", "method": "GET", "params": [{"description": "Search text, 1-200 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "celeste"}, {"default": "projects", "description": "Native result type", "enum": ["projects", "jams"], "in": "query", "name": "type", "type": "string"}, {"description": "One native facet token from facet_groups, e.g. c.1, tg.platformer, p.web, m.free, ai.gfx (type=projects only)", "in": "query", "name": "facets", "type": "string"}, {"description": "Native jam state (type=jams only)", "enum": ["before", "during_submit", "during_voting", "finished"], "in": "query", "name": "jam_state", "type": "string"}], "path": "/itchio/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["projects", "jams"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "facets", "type": "string"}, {"enum": ["before", "during_submit", "during_voting", "finished"], "in": "query", "name": "jam_state", "type": "string"}], "security": ["ApiKeyAuth"]}, "itchio-tags": {"bodyParam": null, "bodyRequired": false, "id": "itchio-tags", "method": "GET", "params": [{"description": "Website catalog context", "enum": ["games", "tools", "game-assets", "comics", "books", "physical-games", "soundtracks", "game-mods", "misc"], "in": "path", "name": "classification", "required": true, "type": "string", "x-example": "games"}], "path": "/itchio/tags/{classification}", "pathParams": ["classification"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "itchio-top-rated": {"bodyParam": null, "bodyRequired": false, "id": "itchio-top-rated", "method": "GET", "params": [{"default": 1, "description": "Native one-based page", "in": "query", "maximum": 100000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/itchio/games/top-rated", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["itchio-browse", "itchio-browse-options", "itchio-bundle", "itchio-catalog", "itchio-creator", "itchio-devlogs", "itchio-jam-calendar", "itchio-jams-browse", "itchio-jams-entries", "itchio-jams-options", "itchio-jams-overview", "itchio-jams-results", "itchio-jams-results-options", "itchio-jams-submission", "itchio-project", "itchio-project-data", "itchio-project-devlog", "itchio-sale", "itchio-sales", "itchio-search", "itchio-tags", "itchio-top-rated"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-itchio-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('browse') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-browse', params, response_type: response_type)
      end
      define_method('browse_options') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-browse-options', params, response_type: response_type)
      end
      define_method('bundle') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-bundle', params, response_type: response_type)
      end
      define_method('catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-catalog', params, response_type: response_type)
      end
      define_method('creator') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-creator', params, response_type: response_type)
      end
      define_method('devlogs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-devlogs', params, response_type: response_type)
      end
      define_method('top_rated') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-top-rated', params, response_type: response_type)
      end
      define_method('jams_browse') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-jams-browse', params, response_type: response_type)
      end
      define_method('jam_calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-jam-calendar', params, response_type: response_type)
      end
      define_method('jams_entries') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-jams-entries', params, response_type: response_type)
      end
      define_method('jams_options') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-jams-options', params, response_type: response_type)
      end
      define_method('jams_overview') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-jams-overview', params, response_type: response_type)
      end
      define_method('jams_results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-jams-results', params, response_type: response_type)
      end
      define_method('jams_results_options') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-jams-results-options', params, response_type: response_type)
      end
      define_method('jams_submission') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-jams-submission', params, response_type: response_type)
      end
      define_method('project') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-project', params, response_type: response_type)
      end
      define_method('project_data') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-project-data', params, response_type: response_type)
      end
      define_method('project_devlog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-project-devlog', params, response_type: response_type)
      end
      define_method('sale') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-sale', params, response_type: response_type)
      end
      define_method('sales') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-sales', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-search', params, response_type: response_type)
      end
      define_method('tags') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('itchio-tags', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
