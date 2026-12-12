"""Prerequisite graph as mermaid."""

from __future__ import annotations

from learn.paths import iter_concepts
from learn.vault import load_concept_obj


def build_graph() -> tuple[str, list[str]]:
    """Return mermaid diagram and list of warnings."""
    nodes: dict[str, dict] = {}
    edges: list[tuple[str, str]] = []
    warnings: list[str] = []

    for path in iter_concepts():
        concept = load_concept_obj(path)
        cid = concept.meta.get("id", path.stem)
        nodes[cid] = {
            "title": concept.meta.get("title", cid),
            "domain": concept.meta.get("domain", "?"),
            "status": concept.meta.get("status", "stub"),
        }
        for prereq in concept.meta.get("prerequisites", []):
            edges.append((prereq, cid))

    # Orphans: no prerequisites and nobody depends on them (except if only node)
    referenced = {e[0] for e in edges} | {e[1] for e in edges}
    if len(nodes) > 1:
        for cid in nodes:
            has_prereq = any(e[1] == cid for e in edges)
            is_prereq = any(e[0] == cid for e in edges)
            if not has_prereq and not is_prereq:
                warnings.append(f"Orphan concept (no links): {cid}")

    # Missing prerequisite nodes
    for src, dst in edges:
        if src not in nodes:
            warnings.append(f"Missing prerequisite node: {src} (required by {dst})")

    # Cycle detection (DFS)
    adj: dict[str, list[str]] = {cid: [] for cid in nodes}
    for src, dst in edges:
        if src in adj:
            adj[src].append(dst)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = {cid: WHITE for cid in nodes}
    cycle_nodes: list[str] = []

    def dfs(u: str, stack: list[str]) -> bool:
        color[u] = GRAY
        stack.append(u)
        for v in adj.get(u, []):
            if v not in color:
                continue
            if color[v] == GRAY:
                cycle_nodes.extend(stack[stack.index(u) :] + [v])
                return True
            if color[v] == WHITE and dfs(v, stack):
                return True
        stack.pop()
        color[u] = BLACK
        return False

    for cid in nodes:
        if color[cid] == WHITE:
            dfs(cid, [])

    if cycle_nodes:
        warnings.append(f"Cycle detected: {' -> '.join(dict.fromkeys(cycle_nodes))}")

    lines = ["```mermaid", "flowchart TD"]
    for cid, info in sorted(nodes.items()):
        label = f"{info['title']}<{info['domain']}>"
        safe_id = cid.replace("-", "_")
        lines.append(f'  {safe_id}["{label}"]')
    for src, dst in edges:
        if src in nodes and dst in nodes:
            lines.append(f"  {src.replace('-', '_')} --> {dst.replace('-', '_')}")
    lines.append("```")
    return "\n".join(lines), warnings
