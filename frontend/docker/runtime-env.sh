#!/bin/sh

set -eu

BACKEND_URL_TO_WRITE="${BACKEND_URL:-http://backend:8000}"

cat <<EOF >/usr/share/nginx/html/assets/env.js
(function setRuntimeConfig() {
  window.BACKEND_URL = '${BACKEND_URL_TO_WRITE}';
})();
EOF

