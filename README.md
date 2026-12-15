# Software Factory connection dashboard

The dashboard shows whether the React frontend loaded, FastAPI responded, and FastAPI could run a query against Supabase PostgreSQL.

## Run locally

Use Docker, Node 20.19+ or 22.12+, pnpm 9, and uv with Python 3.12+.

From the repository root:

```sh
npx supabase db start
uv sync --project backend
pnpm --dir frontend --ignore-workspace install
./scripts/sync-api.sh
```

Start FastAPI in the same terminal. The command reads only the local database URL from Supabase and passes it to the backend process.

```sh
database_url=$(npx supabase status -o env | sed -n 's/^DB_URL="\(.*\)"$/\1/p')
DATABASE_URL="$database_url" uv --directory backend run uvicorn app.main:app --host 127.0.0.1 --port 8000
```

In another terminal, run `pnpm --dir frontend --ignore-workspace dev` and open <http://127.0.0.1:5173>. Select **Check again** to run a fresh probe. The browser calls FastAPI through Vite. FastAPI runs a read-only `SELECT 1` against PostgreSQL.

For the live pytest case, pass the same local `DATABASE_URL` to `uv --directory backend run pytest`.
