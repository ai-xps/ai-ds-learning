"""JSON Schema validation."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import jsonschema

from learn.paths import SCHEMA


def _load_schema(name: str) -> dict[str, Any]:
    path = SCHEMA / name
    return json.loads(path.read_text(encoding="utf-8"))


def validate_concept(meta: dict[str, Any]) -> list[str]:
    schema = _load_schema("concept.schema.json")
    errors: list[str] = []
    validator = jsonschema.Draft202012Validator(schema)
    for err in sorted(validator.iter_errors(meta), key=lambda e: list(e.path)):
        loc = ".".join(str(p) for p in err.path) or "(root)"
        errors.append(f"{loc}: {err.message}")
    return errors


def validate_source(meta: dict[str, Any]) -> list[str]:
    schema = _load_schema("source.schema.json")
    errors: list[str] = []
    validator = jsonschema.Draft202012Validator(schema)
    for err in sorted(validator.iter_errors(meta), key=lambda e: list(e.path)):
        loc = ".".join(str(p) for p in err.path) or "(root)"
        errors.append(f"{loc}: {err.message}")
    return errors
