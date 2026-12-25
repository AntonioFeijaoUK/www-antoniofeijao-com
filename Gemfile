source "https://rubygems.org"

# Built and deployed by GitHub Actions (.github/workflows/site.yml).
# All three plugins are also on the GitHub Pages allow-list, so the site still
# builds with the "Deploy from a branch" option if Actions is ever unavailable.
gem "jekyll", "~> 4.4"

group :jekyll_plugins do
  gem "jekyll-feed", "~> 0.17"
  gem "jekyll-redirect-from", "~> 0.16"
  gem "jekyll-sitemap", "~> 1.4"
end

# Local preview only (jekyll serve).
gem "webrick", "~> 1.9"
