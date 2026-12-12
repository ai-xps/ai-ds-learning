# Local compute policy

Labs and demos run on **this Mac**, using Apple Silicon **unified memory** when available. Everyday note commands never require a GPU.

## Principles

1. **Local first.** This machine, then stop. Cloud GPU is off unless you explicitly ask later.
2. **Unified memory.** CPU and GPU share one RAM pool on Apple Silicon. Prefer `torch.device("mps")` when available.
3. **Do not bounce tensors.** Keep tensors on MPS in the inner loop. Avoid `.cpu()` / `.numpy()` per step — copies defeat unified memory.
4. **Budget the pool.** Default cap: 50% of reported unified memory. Labs refuse or shrink batch size if over budget.
5. **Record fallbacks.** If an op falls back to CPU, the lab result JSON must say so.
6. **Optional extra.** `pip install -e ".[compute]"` pulls torch. Core CLI never imports torch.
7. **No silent cloud inference.** Local LLM/embedding drafts are deferred.

## Device probe

```bash
python -m learn device
```

Prints:

- Backend: `mps` | `cpu` | `unavailable`
- Unified RAM (GB)
- Whether `[compute]` extra is installed
- MPS availability (if torch present)

Always works without torch installed.

## Lab result schema

Each `vault/labs/results/*.json` includes:

```json
{
  "lab_id": "gradient-descent",
  "concept_id": "gradient-descent",
  "device": "mps",
  "ram_gb": 128.0,
  "memory_budget_fraction": 0.5,
  "batch_size": 1,
  "fallback_to_cpu": false,
  "metrics": {},
  "timestamp": "ISO-8601"
}
```

## Seed lab: gradient-descent

Tiny 2-D loss surface, a few gradient steps on MPS (or CPU fallback). Proves the path; not a training framework.

```bash
pip install -e ".[compute]"
python -m learn lab run gradient-descent
```

Links to the `gradient-descent` concept via `lab_ids`.

## Limitations

- MPS is not CUDA. Some ops are unsupported or slower.
- MLX adapter is deferred; same result schema when added.
- Large overnight training belongs in dedicated repos (e.g. `world_models`), not this learning vault.

## Assumptions

- Apple Silicon Mac with sufficient unified RAM
- PyTorch with MPS support when using `[compute]`
