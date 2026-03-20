# Dobby architecture

## Roles

- **Dobby:** personal helper.
- **LocusGraph (`dobby-locusgraph`):** wisdom graph — store, retrieve, link, scope ([introduction](https://docs-theta-gold-34.vercel.app/getting-started/introduction)).
- **This repo:** optional briefs/templates; **memory is in the graph**.

## Lanes

| Lane | Use |
|------|-----|
| **MCP** | Cursor / interactive — `https://api.locusgraph.com/mcp`, OAuth, graph-bound token |
| **SDK** | Headless — `LOCUSGRAPH_AGENT_SECRET`, same graph id |

## Sub-agents (repo briefs)

- **Planner** (`agent:planner`) — decisions, task breakdown.
- **Executor** (`agent:executor`) — actions, integrations.
- **Reviewer** (`agent:reviewer`) — feedback on outcomes.
- **Agent-builder** (`agent:builder`) — create/update agents & skills; evolving rules in **`skill:agent_setup_playbook`** (and in LocusGraph).

## Data flow

1. Orient / list / scoped retrieve  
2. **`retrieve_memories`**  
3. Act  
4. **`store_event`** / graduate  

See [CONTEXT_SCHEMES.md](./CONTEXT_SCHEMES.md).
