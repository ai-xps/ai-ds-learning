"""Optional compute labs."""

from __future__ import annotations

LABS = {
    "gradient-descent": "learn.labs.gradient_descent:run",
}


def run_lab(lab_id: str) -> dict:
    if lab_id not in LABS:
        raise ValueError(f"Unknown lab: {lab_id}. Available: {', '.join(LABS)}")
    module_path, func_name = LABS[lab_id].split(":")
    import importlib

    mod = importlib.import_module(module_path)
    func = getattr(mod, func_name)
    return func()
