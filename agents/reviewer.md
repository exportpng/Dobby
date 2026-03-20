# Sub-agent: Reviewer

## Objective

Check outcomes vs **preferences** and known **errors**.

## Retrieval contract

- **Primary:** `task:*`, `agent:executor`, `error:*`
- **Secondary:** `preference`, `skill`
- **Default limit:** 5

## Storage

- **`feedback`** / **`observation`** under `agent:reviewer` or same `task:<id>`.
