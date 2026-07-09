# Dobby

## Not every event is worth keeping. Dobby decides which ones are.

Here is what happens without a filter.

An agent runs long enough and its memory layer fills with noise — repeated observations, contradictory corrections, half-confirmed guesses sitting alongside hard facts with no way to tell them apart. Similarity search pulls it all back equally. The agent treats stale intuition the same as battle-tested knowledge.

The problem was never just storage. It was judgment.

Dobby is the admission and graduation engine inside LocusGraph. It's the component that applies the discipline — deciding what goes in, what gets promoted, and what gets retired as evidence changes.

---

## Two Processes, One Purpose

**Admission** is intake. When a raw agent event arrives, Dobby evaluates it against what the agent already knows:

- Is this new, or does it reinforce something already established?
- Does it contradict existing knowledge — and if so, which side holds more evidence?
- What type of knowledge is this? A constraint. A preference. A confirmed fact about the environment.

Events that pass admission don't graduate immediately. They enter as candidates.

**Graduation** is how candidates earn their place. A piece of knowledge graduates when it has been confirmed by enough signal — corroborating events, successful applications, explicit reinforcement. Until then, it stays provisional. The agent can act on it, but it knows how much weight to give it.

Graduation is what gives LocusGraph's knowledge base its confidence scores. An agent doesn't just know something — it knows *how certain to be*, and that certainty is grounded in evidence, not recency.

---

## The Difference This Makes

A log file keeps everything. A knowledge base keeps what matters, in a form that can be used.

Dobby is what separates the two. It sits between the raw event stream and the LocusGraph knowledge layer — acting as filter and forge. What comes through is lean, typed, and accurate rather than bloated and noisy.

The longer an agent runs, the more signal Dobby has to work with. Confidence scores tighten. Contradictions resolve. What the agent knows gets more reliable, not more cluttered.

---

## Where Dobby Fits

Dobby is one component in the LocusGraph ecosystem. It doesn't store knowledge — it shapes it before storage. The knowledge layer holds what Dobby has already processed and cleared.

If you're building on top of LocusGraph, Dobby is what you rely on to keep the knowledge base trustworthy over time.

---

Part of [LocusGraph](https://locusgraph.com) — the knowledge layer for long-running agents. If you're thinking seriously about what agents should retain between sessions and how that knowledge should be structured, the conversation is at locusgraph.com.
