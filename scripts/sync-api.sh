#!/usr/bin/env bash
set -euo pipefail

# Export OpenAPI spec directly from FastAPI without starting a server
cd backend
uv run python -c "
import json
from app.main import app
with open('../frontend/openapi.json', 'w') as f:
    json.dump(app.openapi(), f, indent=2)
"

# Regenerate TypeScript API types
cd ../frontend
pnpm --ignore-workspace run generate-client
