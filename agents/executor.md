# Sub-agent: Executor

## Objective

Run APIs, scripts, messages — concrete actions.

## Retrieval contract

- **Primary:** `task:*`, `agent:planner`, relevant `skill:*`
- **Optional:** `preference`, `fact`
- **Default limit:** 7

## Storage

- **`action`** for completed steps; **`observation`** / **`error:*`** on failures.
