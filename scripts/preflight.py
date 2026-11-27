#!/usr/bin/env python3
"""Preflight checks for the pi-H3 one-click notebook.

Same idea as the "check your computer first" section of the 24 KB AI OS setup
guide: spend 10 seconds checking the environment instead of staring at a
cryptic engine crash 10 minutes after a 48 GB download started.

Standalone (on your own machine too):

    python scripts/preflight.py --config config_fast.json --no-gpu-required

From the notebook the one-click cell calls run_preflight(cfg, ...) directly,
so no command line arguments are involved.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import urllib.request

OK, WARN, FAIL = "OK", "WARN", "FAIL"


def _result(status, message):
    print(f"{'✅' if status == OK else '⚠️ ' if status == WARN else '❌'} {message}", flush=True)
    return status


def _gpu_count():
    """Number of NVIDIA GPUs, via nvidia-smi or torch (torch may not be installed yet)."""
    try:
        out = subprocess.run(
            ["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"],
            capture_output=True, text=True, timeout=15,
        )
        if out.returncode == 0 and out.stdout.strip():
            return len([line for line in out.stdout.splitlines() if line.strip()]), out.stdout.strip()
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        pass
    try:
        import torch  # noqa: F401  (only a probe; Step 1 installs the real one)
        return torch.cuda.device_count(), "torch.cuda.device_count()"
    except Exception:
        return 0, ""


def _ram_gb():
    try:
        import psutil
        return psutil.virtual_memory().total / 1024 ** 3
    except Exception:
        pass
    try:  # Linux
        with open("/proc/meminfo", encoding="utf-8") as handle:
            for line in handle:
                if line.startswith("MemTotal:"):
                    return int(line.split()[1]) / 1024 ** 2
    except OSError:
        pass
    try:  # POSIX fallback
        return os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE") / 1024 ** 3
    except (ValueError, OSError, AttributeError):
        return None


def run_preflight(cfg, config_file="config", scripts_dir=None,
                  require_gpu=True, check_net=True):
    """Print a check report; raise SystemExit if something is fatal.

    Call this after cloning the repo and BEFORE Step 1 (the ~48 GB download).
    """
    print("\n🔍 PREFLIGHT - checking before the big download ...", flush=True)
    failed = False

    # 1) Config: the most common and cheapest-to-fix problem ------------------
    scripts_dir = scripts_dir or os.path.dirname(os.path.abspath(__file__))
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    from validate_config import validate  # noqa: E402

    errors, warnings = validate(cfg)
    for warning in warnings:
        _result(WARN, f"{config_file}: {warning}")
    if errors:
        failed = True
        for error in errors:
            _result(FAIL, f"{config_file}: {error}")
    else:
        _result(OK, f"{config_file}: all values are valid")

    # 2) GPU: the engine needs two cards and passes AVX2/FP16 work to them ----
    count, names = _gpu_count()
    if count >= 2:
        _result(OK, f"GPU: {count} NVIDIA GPU(s) found ({names.splitlines()[0][:60]})")
    elif require_gpu:
        failed = True
        _result(FAIL, f"GPU: only {count} found. Kaggle -> Settings -> Accelerator -> "
                      "GPU T4 x2, then Run All again")
    else:
        _result(WARN, f"GPU: {count} found (required on Kaggle; ignored by --no-gpu-required)")

    # 3) RAM: the engine peaks around 24 GB on a 2-GPU job -------------------
    ram = _ram_gb()
    if ram is None:
        _result(WARN, "RAM: could not measure it; Kaggle T4 x2 has ~29 GB")
    elif ram < 8:
        failed = True
        _result(FAIL, f"RAM: only {ram:.1f} GB - this engine needs far more")
    elif ram < 20:
        _result(WARN, f"RAM: {ram:.1f} GB (the engine peaks near 24 GB; expect a kill)")
    else:
        _result(OK, f"RAM: {ram:.1f} GB")

    # 4) Disk: ~48 GB of weights + a few hundred MB of output ----------------
    for candidate in (os.path.dirname(str(cfg.get("output_dir", ""))),
                      "/kaggle/working", os.getcwd()):
        if candidate and os.path.isdir(candidate):
            free = shutil.disk_usage(candidate).free / 1024 ** 3
            if free < 5:
                failed = True
                _result(FAIL, f"Disk: only {free:.1f} GB free in {candidate}")
            elif free < 55:
                _result(WARN, f"Disk: {free:.1f} GB free in {candidate} "
                              "(weights are ~48 GB; Add Input a Dataset with the weights)")
            else:
                _result(OK, f"Disk: {free:.1f} GB free in {candidate}")
            break

    # 5) Internet: needed for the repo clone and the weight download ---------
    if check_net:
        try:
            urllib.request.urlopen("https://raw.githubusercontent.com", timeout=10).close()
            _result(OK, "Internet: reachable (Kaggle -> Settings -> Internet On)")
        except Exception as exc:
            _result(WARN, f"Internet: not reachable ({exc}). Turn Internet On, or Add Input "
                          "a Dataset containing the weights")

    if failed:
        raise SystemExit("❌ PREFLIGHT FAILED - fix the ❌ lines above, then Run All again.")
    print("✅ PREFLIGHT PASSED - starting Step 1 (downloads ~48 GB)\n", flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description="pi-H3 preflight checks")
    parser.add_argument("--config", default="config_fast.json")
    parser.add_argument("--no-gpu-required", action="store_true",
                        help="do not fail when no GPU is present (for local testing)")
    parser.add_argument("--skip-net", action="store_true", help="skip the internet check")
    args = parser.parse_args(argv)

    import json
    from pathlib import Path
    path = Path(args.config)
    try:
        cfg = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"❌ Cannot load {path}: {exc}", file=sys.stderr)
        return 1
    try:
        run_preflight(cfg, config_file=path.name,
                      require_gpu=not args.no_gpu_required, check_net=not args.skip_net)
    except SystemExit as exc:
        print(exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
