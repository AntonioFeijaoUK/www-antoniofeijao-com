#!/usr/bin/env bash
# Preview the site at http://localhost:1313 with the same Hugo version as the deployment.
set -euo pipefail
cd "$(dirname "$0")"
source hugo.env

docker run --rm -it \
  -p 1313:1313 \
  -v "$PWD:/project" \
  "ghcr.io/gohugoio/hugo:v${HUGO_VERSION}" \
  server --bind 0.0.0.0 --baseURL http://localhost:1313/ --renderToMemory --noBuildLock
