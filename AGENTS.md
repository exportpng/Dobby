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
