"""Unified-memory device probe — no torch import at module level."""

from __future__ import annotations

import platform
import subprocess
from dataclasses import dataclass
from typing import Any


DEFAULT_MEMORY_BUDGET_FRACTION = 0.5


@dataclass
class DeviceInfo:
    backend: str  # mps | cpu | unavailable
    ram_gb: float
    compute_installed: bool
    mps_available: bool
    platform_machine: str
    notes: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "backend": self.backend,
            "ram_gb": self.ram_gb,
            "compute_installed": self.compute_installed,
            "mps_available": self.mps_available,
            "platform_machine": self.platform_machine,
            "memory_budget_fraction": DEFAULT_MEMORY_BUDGET_FRACTION,
            "notes": self.notes,
        }


def _probe_ram_gb() -> float:
    try:
        if platform.system() == "Darwin":
            out = subprocess.check_output(["sysctl", "-n", "hw.memsize"], text=True).strip()
            return round(int(out) / (1024**3), 1)
    except (subprocess.CalledProcessError, FileNotFoundError, ValueError):
        pass
    try:
        import os

        page_size = os.sysconf("SC_PAGE_SIZE")
        n_pages = os.sysconf("SC_PHYS_PAGES")
        return round((page_size * n_pages) / (1024**3), 1)
    except (AttributeError, ValueError, OSError):
        return 0.0


def _torch_status() -> tuple[bool, bool]:
    try:
        import torch
    except ImportError:
        return False, False
    mps = bool(getattr(torch.backends, "mps", None) and torch.backends.mps.is_available())
    return True, mps


def probe_device() -> DeviceInfo:
    notes: list[str] = []
    ram = _probe_ram_gb()
    compute_installed, mps_available = _torch_status()
    machine = platform.machine()

    if compute_installed and mps_available:
        backend = "mps"
        notes.append("MPS available — labs will use unified memory on Apple Silicon.")
    elif compute_installed:
        backend = "cpu"
        notes.append("Torch installed but MPS unavailable — labs fall back to CPU.")
    else:
        backend = "unavailable"
        notes.append("Install compute extra: pip install -e '.[compute]'")

    if ram > 0:
        budget = ram * DEFAULT_MEMORY_BUDGET_FRACTION
        notes.append(f"Memory budget cap: {budget:.1f} GB ({DEFAULT_MEMORY_BUDGET_FRACTION:.0%} of {ram:.1f} GB unified RAM).")

    return DeviceInfo(
        backend=backend,
        ram_gb=ram,
        compute_installed=compute_installed,
        mps_available=mps_available,
        platform_machine=machine,
        notes=notes,
    )


def memory_budget_gb(ram_gb: float, fraction: float = DEFAULT_MEMORY_BUDGET_FRACTION) -> float:
    """Unified-memory cap for labs (default 50% of reported RAM)."""
    if ram_gb <= 0:
        return 0.0
    return round(ram_gb * fraction, 1)


def check_memory_budget(
    estimated_gb: float,
    ram_gb: float,
    fraction: float = DEFAULT_MEMORY_BUDGET_FRACTION,
) -> tuple[bool, float]:
    """
    Return (allowed, budget_gb). Labs should refuse or shrink when allowed is False.
    """
    budget = memory_budget_gb(ram_gb, fraction)
    if budget <= 0:
        return True, budget
    return estimated_gb <= budget, budget


def resolve_torch_device():
    """Return torch.device — only call when compute extra is installed."""
    import torch

    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def print_device_info() -> DeviceInfo:
    info = probe_device()
    print("Device probe")
    print("------------")
    for k, v in info.to_dict().items():
        if k != "notes":
            print(f"  {k}: {v}")
    for note in info.notes:
        print(f"  • {note}")
    return info
