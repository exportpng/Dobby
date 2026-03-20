# Dobby

Dobby is my **personal** helper. This **public** repo can hold lightweight conventions; **durable setup and wisdom** live in **LocusGraph** (`dobby-locusgraph` MCP).

## Source of truth

- **Memory / implicit rules:** LocusGraph (`https://api.locusgraph.com/mcp` — your `dobby-locusgraph` config).
- **This repo:** optional briefs and templates so clones stay usable without re-fetching memory.

## Docs

| Doc | Purpose |
|-----|---------|
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | MCP vs memory, sub-agents at a glance |
| [`docs/CONTEXT_SCHEMES.md`](docs/CONTEXT_SCHEMES.md) | `type:name` prefixes for Dobby |
| [`AGENTS.md`](AGENTS.md) | Agent rules (align with what you store in LocusGraph) |

**Full LocusGraph docs export:** [llms-full.txt](https://docs-theta-gold-34.vercel.app/llms-full.txt)

## LocusGraph

- **MCP:** `https://api.locusgraph.com/mcp` — OAuth; graph at login ([MCP overview](https://docs-theta-gold-34.vercel.app/mcp/overview))
- **Intro:** [Introduction](https://docs-theta-gold-34.vercel.app/getting-started/introduction)

## Repo layout (optional)

- `agents/` — sub-agent briefs
- `skills/` — skill templates / retrieval hints
- `tools/` — integration specs (no secrets)
- `cloud/` — optional headless SDK worker

## Cursor

Project rules: [`.cursor/rules/dobby-locusgraph.mdc`](.cursor/rules/dobby-locusgraph.mdc)
