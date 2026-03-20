# Dobby context schemes (LocusGraph)

Contexts: `type:name` ([contexts & graphs](https://docs-theta-gold-34.vercel.app/concepts/contexts-and-graphs)).

## Common types

| Type | Use | Example |
|------|-----|---------|
| `session` | Run / conversation | `session:20260320_evening_a1` |
| `task` | Concrete task | `task:weekly_grocery_run` |
| `skill` | Durable how-to | `skill:meal_planning_workflow` |
| `preference` | Personal prefs | `preference:dietary_constraints` |
| `fact` | Stable facts | `fact:school_calendar_ics` |
| `error` | Failure + fix | `error:vendor_api_timeout` |
| `agent` | Sub-agent namespace | `agent:planner`, `agent:executor`, `agent:reviewer`, `agent:builder` |
| `project` | Optional umbrella | `project:dobby_automation` |

## Graph

Recommended: **`dobby-personal`** (must match MCP / SDK binding).

## Builder + playbook (LocusGraph)

- **`agent:builder`** — decisions when creating/updating agents or skills.
- **`skill:agent_setup_playbook`** — conventions that **grow over time** (`reinforces`, `contradicts`, `extends`).

## Payload

```json
{ "topic": "short_label", "value": "human-readable detail" }
```

(MCP may use `payload.data.topic` / `payload.data.value` per client.)

## Links

`extends`, `reinforces`, `contradicts`, `related_to` — see [memory links](https://docs-theta-gold-34.vercel.app/concepts/memory-links).
