require_relative "lib/crawlora/tradingview/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-tradingview"
  spec.version = Crawlora::Tradingview::VERSION
  spec.summary = "TradingView API client for Crawlora (37 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted TradingView API. Access market screeners, symbols and price history, economic calendars, options, and news. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=tradingview-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-tradingview", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-tradingview/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
