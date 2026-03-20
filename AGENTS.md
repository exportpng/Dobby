# Agent rules (Dobby + LocusGraph)

**Authoritative conventions** for your deployment should **accumulate in LocusGraph** (via `dobby-locusgraph`). This file is a **fallback** for editors and new clones.

## Every session and every role

1. **Orient** — use whatever your LocusGraph client exposes (e.g. `list_contexts` on full MCP, or retrieve with tight filters). **Before broad retrieval**, narrow scope (`context_types` / `context_ids`) per [CONTEXT_SCHEMES](docs/CONTEXT_SCHEMES.md).
2. **`retrieve_memories`** — specific query, small **limit** (often 3–10).
3. **Act** — tools / user steps.
4. **`store_event`** — decisions, observations, skills; use **`extends` / `reinforces` / `contradicts`** so wisdom compounds.

## Sub-agents

Each role in `agents/*.md` has a **narrow retrieval contract**. On handoff, re-orient (list or scoped retrieve) before pulling planner/peer detail.

## References

- [docs/CONTEXT_SCHEMES.md](docs/CONTEXT_SCHEMES.md)
- [LocusGraph — context windows](https://docs-theta-gold-34.vercel.app/context-engineering/context-windows)

## Cursor Cloud specific instructions

### Repo overview

This is a lightweight configuration/documentation repo for **Dobby**, a personal AI helper backed by **LocusGraph**. The only runnable code is `cloud/worker.py` (Python 3.12), which connects to the external LocusGraph API.

### Services

| Service | How to run | Notes |
|---------|-----------|-------|
| **cloud/worker.py** | `source .venv/bin/activate && python cloud/worker.py` | Requires `LOCUSGRAPH_AGENT_SECRET` env var. Without it, exits with code 1 and message `Set LOCUSGRAPH_AGENT_SECRET.` |

### Key caveats

- **`locusgraph-client` is not on public PyPI.** The `pip install -r cloud/requirements.txt` step will fail until the package becomes publicly available or a custom index is configured. The worker script handles the missing import gracefully (exits with a helpful message).
- **No tests, build step, or frontend.** This repo is mostly Markdown documentation with one Python script.
- **Lint:** Use `ruff check cloud/` and `ruff format --check cloud/` from the venv. `ruff` is installed as a dev dependency in the venv.
- **Environment variables:** See `cloud/.env.example` for the full list. The only required variable is `LOCUSGRAPH_AGENT_SECRET`; the rest have sensible defaults in `worker.py`.
- **API architecture:** The auth server (`api.locusgraph.com`) handles OAuth and region discovery. Graph API endpoints (`/v1/memories`, `/v1/events`, `/v1/contexts/{graph_id}`) live on the region server (`us-east-1.locusgraph.com`). Agent secrets authenticate as Bearer tokens against the region server. If you get "Invalid token", verify the secret was created at [dashboard.locusgraph.com](https://dashboard.locusgraph.com) under **Agents > Reveal Secret**.
