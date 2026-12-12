"""SM-2 lite spaced repetition."""

from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path
from typing import Any

from learn.paths import REVIEWS, iter_concepts
from learn.vault import load_concept_obj

STATE_PATH = REVIEWS / "state.json"

# SM-2 lite quality mapping: again=0, hard=2, good=4, easy=5
QUALITY_MAP = {"again": 0, "hard": 2, "good": 4, "easy": 5}


def load_state() -> dict[str, Any]:
    if not STATE_PATH.exists():
        return {"version": 1, "cards": {}, "mistakes": []}
    return json.loads(STATE_PATH.read_text(encoding="utf-8"))


def save_state(state: dict[str, Any]) -> None:
    REVIEWS.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def card_key(concept_id: str, recall_id: str) -> str:
    return f"{concept_id}::{recall_id}"


def _default_card() -> dict[str, Any]:
    return {
        "interval": 0,
        "repetitions": 0,
        "ease_factor": 2.5,
        "due": date.today().isoformat(),
    }


def get_due_cards(state: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    state = state or load_state()
    today = date.today()
    due: list[dict[str, Any]] = []

    for path in iter_concepts():
        concept = load_concept_obj(path)
        cid = concept.meta.get("id", path.stem)
        for item in concept.meta.get("recall", []):
            rid = item["id"]
            key = card_key(cid, rid)
            card = state["cards"].get(key, _default_card())
            due_date = date.fromisoformat(card["due"])
            if due_date <= today:
                due.append(
                    {
                        "key": key,
                        "concept_id": cid,
                        "concept_title": concept.meta.get("title", cid),
                        "recall_id": rid,
                        "prompt": item["prompt"],
                        "answer": item["answer"],
                        "kind": item.get("kind", "check"),
                        "card": card,
                    }
                )
    due.sort(key=lambda d: d["card"]["due"])
    return due


def update_card(state: dict[str, Any], key: str, quality_label: str) -> None:
    q = QUALITY_MAP.get(quality_label, 4)
    card = state["cards"].get(key, _default_card())
    ef = card["ease_factor"]
    reps = card["repetitions"]
    interval = card["interval"]

    if q < 3:
        reps = 0
        interval = 1
        ef = max(1.3, ef - 0.2)
    else:
        if reps == 0:
            interval = 1
        elif reps == 1:
            interval = 3
        else:
            interval = max(1, round(interval * ef))
        reps += 1
        ef = ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))

    card["repetitions"] = reps
    card["interval"] = interval
    card["ease_factor"] = round(ef, 2)
    card["due"] = (date.today() + timedelta(days=interval)).isoformat()
    state["cards"][key] = card


def record_mistake(
    state: dict[str, Any],
    concept_id: str,
    recall_id: str,
    prompt: str,
) -> None:
    state["mistakes"].append(
        {
            "concept_id": concept_id,
            "recall_id": recall_id,
            "prompt": prompt,
            "date": date.today().isoformat(),
        }
    )


def run_review_session(interactive: bool = True) -> int:
    state = load_state()
    due = get_due_cards(state)
    if not due:
        print("No cards due today.")
        return 0

    print(f"\n{len(due)} card(s) due.\n")
    reviewed = 0
    for item in due:
        print(f"--- {item['concept_title']} ({item['kind']}) ---")
        print(f"Q: {item['prompt']}\n")
        if interactive:
            try:
                input("Press Enter to reveal answer...")
            except EOFError:
                print("(non-interactive: revealing answer)")
        print(f"A: {item['answer']}\n")
        if interactive:
            rating = input("Rate [again/hard/good/easy] (default good): ").strip().lower() or "good"
            if rating not in QUALITY_MAP:
                rating = "good"
        else:
            rating = "good"
        update_card(state, item["key"], rating)
        if rating in ("again", "hard"):
            record_mistake(state, item["concept_id"], item["recall_id"], item["prompt"])
        reviewed += 1
        print()

    save_state(state)
    print(f"Reviewed {reviewed} card(s). State saved to {STATE_PATH}")
    return reviewed
