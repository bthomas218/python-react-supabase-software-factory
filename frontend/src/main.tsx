import createClient from "openapi-fetch";
import { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import type { paths } from "./client/schema";
import "./style.css";

const client = createClient<paths>();
type Result = { api: string; database: string };
const checking = { api: "Checking", database: "Checking" };
const unavailable = { api: "Unreachable", database: "Unknown" };

async function check(signal: AbortSignal): Promise<Result> {
  try {
    const { data, error, response } = await client.GET("/api/status", {
      signal: AbortSignal.any([signal, AbortSignal.timeout(5000)]),
      cache: "no-store",
    });
    const status = data ?? error;
    if (status?.api === "reachable") {
      if (response.status === 200 && status.database === "reachable") {
        return { api: "Reachable", database: "Reachable" };
      }
      if (response.status === 503 && status.database === "unreachable") {
        return { api: "Reachable", database: "Unreachable" };
      }
      if (response.status === 503 && status.database === "unconfigured") {
        return { api: "Reachable", database: "Unconfigured" };
      }
    }
  } catch {
    return unavailable;
  }
  return unavailable;
}

function Dashboard() {
  const [result, setResult] = useState(checking);
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    const controller = new AbortController();
    void check(controller.signal).then((next) => {
      if (!controller.signal.aborted) setResult(next);
    });
    return () => controller.abort();
  }, [attempt]);

  return (
    <main>
      <header>
        <h1>Connection dashboard</h1>
        <p>Check the local connection from the browser to Supabase.</p>
      </header>
      <dl aria-live="polite" aria-atomic="true">
        {[
          ["Frontend", "Loaded"],
          ["FastAPI", result.api],
          ["Supabase PostgreSQL", result.database],
        ].map(([service, status]) => (
          <div className="row" key={service}>
            <dt>{service}</dt>
            <dd data-status={status}>{status}</dd>
          </div>
        ))}
      </dl>
      <button
        disabled={result === checking}
        onClick={() => {
          setResult(checking);
          setAttempt(attempt + 1);
        }}
      >
        Check again
      </button>
    </main>
  );
}

createRoot(document.getElementById("root")!).render(<Dashboard />);
