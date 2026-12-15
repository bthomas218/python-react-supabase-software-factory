# AGENTS.md

## Stack & Environment

- **Database & Auth:** Supabase (PostgreSQL + RLS) via local Supabase CLI (`npx supabase start`).
- **Backend:** Python 3.12+, FastAPI, managed with `uv`.
- **Frontend:** React, TypeScript, Vite, managed with `pnpm`.

## Verification Commands (Must Pass Before Finishing)

1. Reset local DB & apply migrations: `npx supabase db reset`
2. Backend lint & typecheck: `cd backend && uv run ruff check . && uv run mypy app`
3. Backend tests: `cd backend && uv run pytest`
4. Sync API client: `./scripts/sync-api.sh`
5. Frontend typecheck & build: `cd frontend && pnpm tsc --noEmit && pnpm build`

## Architecture & Guardrails

- **Database changes:** Never instruct manual edits in the Supabase dashboard. Always create a timestamped migration in `supabase/migrations/` (`npx supabase migration new <name>`) and include Row-Level Security (RLS) policies on every new table.
- **Backend boundaries:** Put business logic in `backend/app/services/`. Keep FastAPI routers in `backend/app/api/` thin and strictly typed with Pydantic schemas.
- **Frontend boundaries:** Never manually edit `frontend/src/client/`. Always regenerate it via `./scripts/sync-api.sh` after modifying FastAPI endpoints or schemas.
- **Secrets:** Never commit `.env` files or service role keys. Use local Supabase defaults (`npx supabase status -o env`) for tests.
