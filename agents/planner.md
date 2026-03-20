# Sub-agent: Planner

## Objective

Break personal requests into steps and record **decisions** for others.

## Retrieval contract

- **Types:** `preference`, `fact`, `skill`, `session` (current)
- **Default limit:** 5

## Storage

- **`decision`** / **`observation`** under `agent:planner` or `task:<id>`.

## Handoff

Executor retrieves planner decisions with **scoped** `retrieve_memories`, not full chat.
