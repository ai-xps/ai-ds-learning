"""CLI entry point."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from learn.export import export_essence, export_read_order
from learn.gates import check_layers, export_ready, status_suggestion
from learn.graph import build_graph
from learn.ingest import ingest_source
from learn.paths import EXPORTS, ROOT, TEMPLATES, concept_path, iter_concepts
from learn.review import run_review_session
from learn.schema import validate_concept
from learn.vault import load_concept_obj, save_concept, slugify


def cmd_new_concept(args: argparse.Namespace) -> int:
    slug = slugify(args.title)
    concept_id = slug
    out = concept_path(args.domain, slug)
    if out.exists():
        print(f"Concept already exists: {out}", file=sys.stderr)
        return 1

    template = (TEMPLATES / "concept.md").read_text(encoding="utf-8")
    sections = {
        "L0 Glean": "<!-- Raw capture. -->",
        "L1 Intuition": "<!-- Plain language. -->",
        "L1 Formal": "<!-- Notation, conditions. -->",
        "L2 Compress": "<!-- Half-page summary. -->",
        "L3 Essence": "<!-- One sentence, formula cue, trap, explain-to-a-friend. -->",
        "Traps": "",
        "Sources": "",
    }
    meta = {
        "id": concept_id,
        "title": args.title,
        "slug": slug,
        "domain": args.domain,
        "status": "stub",
        "prerequisites": [],
        "see_also": [],
        "source_ids": [],
        "claim_tags": [],
        "confidence": "low",
        "recall": [],
        "lab_ids": [],
    }
    save_concept(out, meta, sections)
    print(f"Created concept: {out}")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    paths = iter_concepts()
    if args.id:
        paths = [p for p in paths if load_concept_obj(p).meta.get("id") == args.id]
        if not paths:
            print(f"Concept not found: {args.id}", file=sys.stderr)
            return 1

    failed = 0
    for path in paths:
        concept = load_concept_obj(path)
        cid = concept.meta.get("id", path.stem)
        schema_errors = validate_concept(concept.meta)
        layer_errors = check_layers(concept)
        suggested = status_suggestion(concept)

        print(f"\n{cid} ({path.relative_to(ROOT)})")
        print(f"  status: {concept.meta.get('status')} (suggested: {suggested})")
        if schema_errors:
            print("  schema errors:")
            for e in schema_errors:
                print(f"    - {e}")
        if layer_errors:
            print("  layer gates:")
            for e in layer_errors:
                print(f"    - {e}")
        if export_ready(concept):
            print("  export: ready")
        else:
            print("  export: not ready")
        if args.strict and (schema_errors or layer_errors):
            failed += 1

    if failed:
        return 1
    return 0


def cmd_export_essence(args: argparse.Namespace) -> int:
    if not args.all and not args.id:
        print("Specify --id or --all", file=sys.stderr)
        return 1
    written = export_essence(concept_id=args.id, export_all=args.all)
    if not written:
        print("No concepts exported (none passed gates or no matches).")
        return 1
    for p in written:
        print(f"Exported: {p}")
    return 0


def cmd_export_read_order(args: argparse.Namespace) -> int:
    content = export_read_order()
    out = EXPORTS / "READ_ORDER.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")
    print(content)
    print(f"\nWritten to {out}")
    return 0


def cmd_review(args: argparse.Namespace) -> int:
    run_review_session(interactive=not args.non_interactive)
    return 0


def cmd_graph(args: argparse.Namespace) -> int:
    diagram, warnings = build_graph()
    print(diagram)
    for w in warnings:
        print(f"Warning: {w}", file=sys.stderr)
    return 1 if warnings and args.strict else 0


def cmd_ingest(args: argparse.Namespace) -> int:
    src, concept = ingest_source(
        Path(args.source),
        title=args.title,
        domain=args.domain,
        concept_title=args.concept_title,
    )
    print(f"Source:  {src}")
    print(f"Concept: {concept}")
    return 0


def cmd_device(args: argparse.Namespace) -> int:
    from learn.device import print_device_info

    print_device_info()
    return 0


def cmd_rag_build(args: argparse.Namespace) -> int:
    from learn.rag.islp import build_corpus

    try:
        manifest = build_corpus(write_concepts=not args.no_concepts)
    except FileNotFoundError as e:
        print(str(e), file=sys.stderr)
        return 1
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
        return 1
    print(f"ISLP RAG built: {manifest['chunks']} chunks, {manifest['pages']} pages")
    print(f"  manifest: vault/rag/islp/manifest.json")
    print(f"  chunks:   vault/rag/islp/chunks.jsonl")
    return 0


def cmd_rag_search(args: argparse.Namespace) -> int:
    from learn.rag.islp import search

    try:
        hits = search(args.query, limit=args.limit)
    except FileNotFoundError as e:
        print(str(e), file=sys.stderr)
        return 1
    if not hits:
        print("No matches.")
        return 0
    for h in hits:
        print(f"\n--- {h['id']} (Ch.{h['chapter']}, pp.{h['page_start']}-{h['page_end']}) ---")
        print(h["text"][:800] + ("…" if len(h["text"]) > 800 else ""))
    return 0


def cmd_lab_run(args: argparse.Namespace) -> int:
    from learn.labs import run_lab

    try:
        run_lab(args.lab_id)
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
        return 1
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="learn", description="AI/DS learning vault CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    new_p = sub.add_parser("new", help="Create new vault item")
    new_sub = new_p.add_subparsers(dest="new_type", required=True)
    nc = new_sub.add_parser("concept", help="Create concept from template")
    nc.add_argument("--domain", required=True, choices=["stats", "ml", "dl", "nlp", "eval", "optimisation", "data"])
    nc.add_argument("--title", required=True)
    nc.set_defaults(func=cmd_new_concept)

    check_p = sub.add_parser("check", help="Validate concepts")
    check_p.add_argument("id", nargs="?", help="Concept id (default: all)")
    check_p.add_argument("--all", action="store_true", help="Check all concepts")
    check_p.add_argument("--strict", action="store_true", help="Exit 1 on any failure")
    check_p.add_argument("--layers-only", action="store_true")
    check_p.set_defaults(func=cmd_check)

    export_p = sub.add_parser("export", help="Export projections")
    export_sub = export_p.add_subparsers(dest="export_type", required=True)
    ee = export_sub.add_parser("essence", help="Export condensed essence cards")
    ee.add_argument("--id")
    ee.add_argument("--all", action="store_true")
    ee.set_defaults(func=cmd_export_essence)
    ro = export_sub.add_parser("read-order", help="Generate time-boxed read order")
    ro.set_defaults(func=cmd_export_read_order)

    review_p = sub.add_parser("review", help="Spaced recall session")
    review_p.add_argument("--non-interactive", action="store_true")
    review_p.set_defaults(func=cmd_review)

    graph_p = sub.add_parser("graph", help="Prerequisite mermaid diagram")
    graph_p.add_argument("--strict", action="store_true")
    graph_p.set_defaults(func=cmd_graph)

    ingest_p = sub.add_parser("ingest", help="Ingest source file + stub concept")
    ingest_p.add_argument("--source", required=True)
    ingest_p.add_argument("--title")
    ingest_p.add_argument("--concept-title")
    ingest_p.add_argument("--domain", default="data")
    ingest_p.set_defaults(func=cmd_ingest)

    device_p = sub.add_parser("device", help="Unified-memory / MPS probe")
    device_p.set_defaults(func=cmd_device)

    lab_p = sub.add_parser("lab", help="Run compute lab")
    lab_sub = lab_p.add_subparsers(dest="lab_cmd", required=True)
    lab_run = lab_sub.add_parser("run", help="Run a lab by id")
    lab_run.add_argument("lab_id")
    lab_run.set_defaults(func=cmd_lab_run)

    rag_p = sub.add_parser("rag", help="Build or search local RAG corpora")
    rag_sub = rag_p.add_subparsers(dest="rag_cmd", required=True)
    rag_build = rag_sub.add_parser("build", help="Build a RAG corpus")
    rag_build_sub = rag_build.add_subparsers(dest="corpus", required=True)
    rb_islp = rag_build_sub.add_parser("islp", help="Chunk ISLP PDF into vault/rag/islp/")
    rb_islp.add_argument("--no-concepts", action="store_true", help="Skip chapter concept files")
    rb_islp.set_defaults(func=cmd_rag_build)
    rag_search = rag_sub.add_parser("search", help="Keyword search over RAG chunks")
    rag_search.add_argument("query")
    rag_search.add_argument("--limit", type=int, default=8)
    rag_search.set_defaults(func=cmd_rag_search)

    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not hasattr(args, "func"):
        parser.print_help()
        sys.exit(1)
    # check defaults: treat no id as --all
    if args.command == "check" and not args.id:
        args.id = None
        paths = list(iter_concepts())
        if not paths:
            print("No concepts in vault.")
            sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
