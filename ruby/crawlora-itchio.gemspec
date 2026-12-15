require_relative "lib/crawlora/itchio/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-itchio"
  spec.version = Crawlora::Itchio::VERSION
  spec.summary = "itch.io API client for Crawlora (22 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted itch.io API. Access indie games, creators, game jam entries and results, devlogs, and sales. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=itchio-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-itchio", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-itchio/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
