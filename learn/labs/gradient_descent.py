"""Seed lab: 2-D gradient descent on MPS when available."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from learn.device import (
    DEFAULT_MEMORY_BUDGET_FRACTION,
    check_memory_budget,
    probe_device,
    resolve_torch_device,
)
from learn.paths import LABS, find_concept_by_id
from learn.vault import load_concept_obj, save_concept


def run() -> dict:
    info = probe_device()
    if not info.compute_installed:
        raise RuntimeError("Compute extra not installed. Run: pip install -e '.[compute]'")

    import torch

    device = resolve_torch_device()
    fallback = device.type == "cpu" and info.platform_machine in ("arm64", "aarch64")

    batch_size = 1
    # Tiny lab: ~negligible GB; still run budget gate for policy consistency.
    estimated_gb = 0.001
    allowed, budget_gb = check_memory_budget(estimated_gb, info.ram_gb)
    if not allowed:
        batch_size = 1
        raise RuntimeError(
            f"Lab exceeds memory budget ({estimated_gb} GB > {budget_gb} GB cap). "
            "Shrink batch_size or free unified memory."
        )

    # Simple quadratic bowl: f(x,y) = x^2 + 4y^2
    params = torch.tensor([3.0, 2.0], device=device, requires_grad=True)
    lr = 0.1
    steps = 50

    with torch.no_grad():
        initial_loss = float((params[0] ** 2 + 4 * params[1] ** 2).cpu().item())

    for _ in range(steps):
        loss = params[0] ** 2 + 4 * params[1] ** 2
        loss.backward()
        with torch.no_grad():
            params -= lr * params.grad
        params.grad.zero_()

    with torch.no_grad():
        final_loss = float((params[0] ** 2 + 4 * params[1] ** 2).cpu().item())

    final = params.detach().cpu().tolist()
    result = {
        "lab_id": "gradient-descent",
        "concept_id": "gradient-descent",
        "device": device.type,
        "ram_gb": info.ram_gb,
        "memory_budget_gb": budget_gb,
        "memory_budget_fraction": DEFAULT_MEMORY_BUDGET_FRACTION,
        "batch_size": batch_size,
        "fallback_to_cpu": fallback,
        "metrics": {
            "learning_rate": lr,
            "steps": steps,
            "initial_loss": initial_loss,
            "final_loss": final_loss,
            "final_params": final,
        },
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    LABS.mkdir(parents=True, exist_ok=True)
    out = LABS / "gd_seed.json"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Lab result written to {out}")
    print(f"  device={device.type}  final_loss={final_loss:.6f}  params={final}")

    # Link lab to concept if present
    concept_path = find_concept_by_id("gradient-descent")
    if concept_path:
        concept = load_concept_obj(concept_path)
        lab_ids = list(concept.meta.get("lab_ids", []))
        if "gd_seed" not in lab_ids:
            lab_ids.append("gd_seed")
            concept.meta["lab_ids"] = lab_ids
            save_concept(concept_path, concept.meta, concept.sections)
            print(f"  linked lab to concept: {concept_path}")

    return result
