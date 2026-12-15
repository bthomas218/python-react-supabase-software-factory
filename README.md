# Software Factory connection dashboard

The dashboard shows whether the React frontend loaded, FastAPI responded, and FastAPI could run a query against Supabase PostgreSQL.

## Run with Docker Compose

Start Supabase and pass its local database URL to Compose. The URL uses the database container's DNS name and internal port because the backend joins the Supabase CLI's Docker network.

```sh
npx supabase db start
database_url=$(npx supabase status -o env | sed -n 's/^DB_URL="\(.*\)"$/\1/p')
DATABASE_URL="${database_url/@127.0.0.1:54322/@supabase_db_my-software-factory:5432}" docker compose up --build
```

Run these commands in Bash from the repository root and open <http://127.0.0.1:8080>. Nginx serves the frontend and proxies its API requests to FastAPI. Run `docker compose down` to stop the app containers. The Supabase CLI manages the database lifecycle.

## Run locally without Compose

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
