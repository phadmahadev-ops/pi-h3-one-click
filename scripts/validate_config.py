#!/usr/bin/env python3
"""Validate a pi-H3 config JSON *before* an expensive Kaggle run.

Stdlib only, so it also runs on your own machine (Windows included):

    python scripts/validate_config.py --config config_fast.json

Or import it from the notebook:

    from validate_config import validate
    errors, warnings = validate(cfg)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# Same values as the engine (notebooks/pi-H3-original.ipynb, Step 2).
RESOLUTIONS = {
    "480p (0.4 MP) ⚡ fastest",
    "576p (0.6 MP)",
    "768p (1 MP, native) 🐢 slower",
}
ASPECTS = {"16:9", "9:16", "1:1", "4:3", "3:4", "21:9"}
STEPS = {
    "⚡ 2 steps (fastest)",
    "💎 4 steps (more detail)",
    "🎨 2 steps + VAE decoder (cleaner frames)",
    "🎨 4 steps + VAE decoder (best quality)",
}
ATTENTION = {"Fast (Kitchen INT8)", "Exact (FP16)"}
FRAMES = {124, 175, 243, 294, 345}  # FPS = 24
REQUIRED = (
    "prompt", "resolution", "aspect", "duration",
    "steps_label", "attention", "seeds", "output_dir",
)


def validate(cfg):
    """Return (errors, warnings). Empty errors means the engine can use this config."""
    errors, warnings = [], []
    if not isinstance(cfg, dict):
        return ["config must be a JSON object"], warnings

    missing = [key for key in REQUIRED if key not in cfg]
    if missing:
        return ["missing required key(s): " + ", ".join(missing),
                "copy config_fast.json / config_best.json from the repo and edit that copy"], warnings

    # --- prompt / dialogue -------------------------------------------------
    prompt = cfg["prompt"]
    if not isinstance(prompt, str) or not prompt.strip():
        errors.append("prompt must be a non-empty string")
    else:
        if "integrated_multimodal_description:" not in prompt:
            warnings.append("prompt has no 'integrated_multimodal_description:' header "
                            "(H3 expects the structured format - see README)")
        langs = re.findall(r"<d>\s*\[([^\]]+)\]", prompt)
        if not langs:
            warnings.append("no <d>[English] ...</d> dialogue found: the clip will have no speech")
        for lang in langs:
            if lang.strip().lower() != "english":
                warnings.append(f"dialogue language [{lang}] - H3 only speaks English; "
                                "write English here and dub with TTS afterwards")
        if (re.search(r"reference first frame|same person|same face|preserve the exact",
                      prompt, re.I) and not str(cfg.get("first_image_url", "")).strip()):
            warnings.append("prompt asks to preserve a reference face but first_image_url is "
                            "empty - expect identity drift (add a public photo URL)")

    # --- enum-like fields --------------------------------------------------
    for key, allowed in (("resolution", RESOLUTIONS), ("aspect", ASPECTS),
                         ("steps_label", STEPS), ("attention", ATTENTION)):
        value = cfg[key]
        if value not in allowed:
            errors.append(f"{key}={value!r} is not one of: " + " | ".join(sorted(allowed)))

    # Duration labels are generated as f"{frames/24:.1f} s · {frames} frames";
    # read the frame count so rounding differences (12.2 vs 12.3) do not false-alarm.
    duration = str(cfg["duration"])
    match = re.search(r"(\d+)\s*frames", duration)
    if not match or int(match.group(1)) not in FRAMES:
        errors.append(f"duration={duration!r} is invalid; use 124 / 175 / 243 / 294 / 345 frames")

    # --- seeds -------------------------------------------------------------
    seeds = cfg["seeds"]
    if not isinstance(seeds, list) or not seeds:
        errors.append("seeds must be a non-empty list of integers, e.g. [123456789, 42]")
    else:
        for seed in seeds:
            if isinstance(seed, bool) or not isinstance(seed, int) or not 0 <= seed < 2 ** 32:
                errors.append(f"invalid seed {seed!r}: use integers from 0 to 4294967295")
        if len(seeds) > 4:
            warnings.append(f"{len(seeds)} seeds = {len(seeds)} full generations "
                            "(each take costs several minutes)")

    # --- first frame -------------------------------------------------------
    ref = str(cfg.get("first_image_url", "") or "").strip()
    if ref and not ref.lower().startswith(("http://", "https://")):
        errors.append("first_image_url must be a public http(s) URL (or empty)")
    elif ref and not re.search(r"\.(png|jpe?g|webp|gif)(\?|$)", ref, re.I):
        warnings.append("first_image_url has no image extension - make sure it returns an image")

    # --- output ------------------------------------------------------------
    out = str(cfg["output_dir"])
    if not out.startswith("/kaggle/working"):
        warnings.append(f"output_dir={out!r} is outside /kaggle/working; the Kaggle sidebar "
                        "may not show the videos")

    return errors, warnings


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate a pi-H3 config JSON")
    parser.add_argument("--config", default="config_fast.json",
                        help="path to config_fast.json / config_best.json")
    args = parser.parse_args(argv)

    path = Path(args.config)
    try:
        cfg = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"❌ Config not found: {path}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"❌ Invalid JSON in {path}: {exc}", file=sys.stderr)
        return 1

    errors, warnings = validate(cfg)
    for warning in warnings:
        print("⚠️ ", warning)
    for error in errors:
        print("❌", error)
    if not errors:
        print(("✅ Config OK (with warnings)" if warnings else "✅ Config OK") + f" - {path}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
