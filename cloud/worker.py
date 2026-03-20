#!/usr/bin/env python3
"""Headless LocusGraph lane — list contexts then retrieve (SDK)."""
from __future__ import annotations

import json
import os
import sys


def _env_str(key: str, default: str) -> str:
    raw = os.environ.get(key)
    if raw is None or not str(raw).strip():
        return default
    return str(raw).strip()


def _env_int(key: str, default: int) -> int:
    raw = os.environ.get(key)
    if raw is None or not str(raw).strip():
        return default
    return int(str(raw).strip())


def main() -> int:
    secret = os.environ.get("LOCUSGRAPH_AGENT_SECRET")
    if not secret or not str(secret).strip():
        print("Set LOCUSGRAPH_AGENT_SECRET.", file=sys.stderr)
        return 1

    graph_id = _env_str("DOBBY_GRAPH_ID", "dobby-personal")
    query = _env_str(
        "DOBBY_RETRIEVE_QUERY",
        "personal priorities preferences and upcoming tasks",
    )
    limit = _env_int("DOBBY_RETRIEVE_LIMIT", 5)

    try:
        from locusgraph_client import LocusGraphClient
    except ImportError:
        print("pip install -r cloud/requirements.txt", file=sys.stderr)
        return 1

    client = LocusGraphClient(graph_id=graph_id)
    list_preview: dict = {}

    try:
        types_resp = client.list_context_types(
            graph_id=graph_id, page=0, page_size=100
        )
        list_preview["context_types"] = getattr(
            types_resp, "context_types", types_resp
        )
    except Exception as exc:  # pragma: no cover
        list_preview["context_types_error"] = str(exc)

    types_to_list = [
        t.strip()
        for t in _env_str(
            "DOBBY_LIST_CONTEXT_TYPES",
            "skill,preference,fact,session,task,agent,error",
        ).split(",")
        if t.strip()
    ]
    by_type: list = []
    page_size = _env_int("DOBBY_LIST_CONTEXTS_PAGE_SIZE", 30)
    for ctype in types_to_list:
        try:
            batch = client.list_contexts_by_type(
                context_type=ctype,
                graph_id=graph_id,
                page=0,
                page_size=page_size,
            )
            by_type.append(
                {
                    "context_type": ctype,
                    "contexts": getattr(batch, "contexts", batch),
                }
            )
        except Exception as exc:  # pragma: no cover
            by_type.append({"context_type": ctype, "error": str(exc)})

    list_preview["contexts_by_type"] = by_type
    result = client.retrieve_memories(
        query=query, graph_id=graph_id, limit=limit
    )
    memories = getattr(result, "memories", result)
    print(
        json.dumps(
            {
                "graph_id": graph_id,
                "list_contexts_preview": list_preview,
                "query": query,
                "limit": limit,
                "memories": memories,
            },
            default=str,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
