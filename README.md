# ⚡ pi-H3 — Kaggle One-Click (2–4 steps, video + audio)

[pi-H3](https://huggingface.co/Lakonik/pi-H3) (Stanford / Luma AI) MiniMax H3 ko
**sirf 2–4 steps** me video + synced audio banata hai. DWD adapters last step me
frames directly predict karte hain — VAE decoder skip, isliye bahut tez.

Is repo me upstream Kaggle notebook (`unlockbulk/pi-h3-video-audio-in-2-to-4-steps`,
by AIQUEST) ka **one-click auto version** hai: **ek cell, Run All** → khud setup,
khud weights download, khud video generate, aur Gradio + Cloudflare UI bhi chaloo.

## 🚀 ONE-CLICK LINKS (ekdam best output)

| Platform | Button | Kya milega |
|---|---|---|
| **Google Colab** | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/phadmahadev-ops/pi-h3-one-click/blob/main/Colab_OneClick.ipynb) | `Colab_OneClick.ipynb`, default **quality** profile, output Drive me |
| **Kaggle** (GPU T4 × 2) | [![Open in Kaggle](https://img.shields.io/badge/Kaggle-1%20click-20BEFF?logo=kaggle&style=for-the-badge)](https://www.kaggle.com/kernels/welcome?src=https://raw.githubusercontent.com/phadmahadev-ops/pi-h3-one-click/main/Kaggle_OneClick_Quality.ipynb) | `Kaggle_OneClick_Quality.ipynb` — 768p + VAE + FP16 |

> **Kaggle button na khule** (Kaggle kabhi-kabhi login/anti-bot block karta hai) to:
> [quality notebook ka raw URL](https://raw.githubusercontent.com/phadmahadev-ops/pi-h3-one-click/main/Kaggle_OneClick_Quality.ipynb)
> kholo → Kaggle → **New Notebook → Import Notebook → GitHub** → ye URL paste karo → **Run All**.
> Tez version chahiye to raw URL me `Kaggle_OneClick_Quality` ki jagah `Kaggle_OneClick` likho.

## 🚀 Quick start

1. Kaggle → **New Notebook → Import Notebook → GitHub**, ye URL do:

   **Fast (2 steps, ~1 min):**
   ```
   https://raw.githubusercontent.com/phadmahadev-ops/pi-h3-one-click/main/Kaggle_OneClick.ipynb
   ```

   **BEST / updated v2 (4 steps + VAE decoder, 2 seeds):**
   ```
   https://raw.githubusercontent.com/phadmahadev-ops/pi-h3-one-click/main/Kaggle_OneClick_v2_BEST.ipynb
   ```

   **QUALITY / ekdam best output (768p + 4 steps + VAE + Exact FP16, 2 seeds):**
   ```
   https://raw.githubusercontent.com/phadmahadev-ops/pi-h3-one-click/main/Kaggle_OneClick_Quality.ipynb
   ```

2. Settings → **Accelerator: GPU T4 × 2** (two GPUs zaroori), **Internet: On**.
   Optional: pehle se weights ho to unhe Kaggle Dataset me daal ke **Add Input** karo —
   Step 1 unhe reuse karega, 48 GB download bachega.
3. **Run All**. Pehli baar weights + setup me ~7–10 min, model load ~4 min.
   Uske baad video auto generate hota hai aur cell me `✅ AUTO DONE` aata hai.
4. Output: `/kaggle/working/output/` (Kaggle right sidebar se download).
   UI links bhi print hote hain: Gradio share URL + Cloudflare `<link>/aiq_video`
   (direct MP4) aur `<link>/aiq_progress` (live progress).

### Google Colab (one click)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/phadmahadev-ops/pi-h3-one-click/blob/main/Colab_OneClick.ipynb)

`Colab_OneClick.ipynb` kholo → **Runtime → Change runtime type → GPU** → **Runtime → Run all**.
Video direct aapke Drive me save hota hai: `MyDrive/pi-h3-output/`. Notebook ke andar
simple Hinglish guide bhi hai.

> ⚠️ **Realcheck:** pi-H3 engine ko **2 GPUs** chahiye. Colab free me aksar 1 GPU hota hai —
> notebook tab turant clear message dekar ruk jayega (48 GB download barbad hone se pehle).
> 2 GPU na ho to upar wala **Kaggle T4 × 2** rasta use karo — wahi sahi one-click hai.

## ⚙️ Settings badalna (GitHub par)

Sirf **`config_fast.json`**, **`config_best.json`** ya **`config_quality.json`** edit karo (pencil icon):

| Field | Matlab |
|---|---|
| `prompt` | Structured H3 prompt. Exact dialogue `<d>[English] ...</d>` me likho. |
| `first_image_url` | Character/face match ke liye clear front photo ka public URL. Ye **first frame** banega. |
| `resolution` | `"480p (0.4 MP) ⚡ fastest"` · `"576p (0.6 MP)"` · `"768p (1 MP, native) 🐢 slower"` |
| `duration` | `"5.2 s · 124 frames"` (aur options: 7.3s/175, 10.1s/243, 12.3s/294, 14.4s/345) |
| `steps_label` | `"⚡ 2 steps (fastest)"` · `"💎 4 steps (more detail)"` · `"🎨 2 steps + VAE decoder (cleaner frames)"` · `"🎨 4 steps + VAE decoder (best quality)"` |
| `attention` | `"Fast (Kitchen INT8)"` (tez) ya `"Exact (FP16)"` (quality) |
| `seeds` | Ek se zyada seed = utne takes, sab save hote hain |

Kaggle cell har run par GitHub se latest config pull karta hai — local edit nahi karna.

## 🩺 Preflight (pehle check, phir 48 GB download)

Har Run All ab **sabse pehle** 10-second ka preflight karta hai: config valid hai ya nahi,
2 NVIDIA GPUs, RAM, disk space, internet — aur koi ❌ mila to wo **48 GB download shuru
hone se pehle** roko kar clear message deta hai (cryptic engine crash ke bajaye).

Apne computer par bina GPU ke bhi config check kar sakte ho:

```bash
python scripts/validate_config.py --config config_fast.json
python scripts/preflight.py --config config_best.json --no-gpu-required --skip-net
```

Agar kuch fail ho:

| Error / message | Fix |
|---|---|
| `only 0/1 GPU found` / engine GPUs se nahi chal raha | Kaggle → Settings → Accelerator → **GPU T4 × 2**. Do GPUs zaroori hain. |
| `missing required key` / `is not one of...` | Config JSON GitHub par edit karo; upar wala validator chala kar dekho. |
| `dialogue language [Hindi]` | H3 sirf English bolta hai — `<d>[English] ...</d>` likho, baad me TTS se dub karo. |
| `prompt asks to preserve a reference face but first_image_url is empty` | `first_image_url` me apni photo ka **public direct URL** do (BEST notebook). |
| `Disk: ... GB free` (weights ~48 GB) | Kaggle Dataset me weights daal ke **Add Input** karo — Step 1 unhe reuse karega. |
| `Internet: not reachable` | Kaggle → Settings → **Internet On**; ya upar wala Dataset Add Input karo. |
| `Could not download first frame` | URL direct image hona chahiye (`.png/.jpg/.webp`), kisi login/page ka link nahi. |
| `Original notebook changed: auto patch point not found` | Upstream notebook badla hai — `auto_block.txt` ka patch point update karo. |
| `The engine stopped (killed)` | RAM kam pad gayi (~24 GB peak). Baaki cells/chat band karo aur dobara chalao. |
| `CUDA error: an illegal memory access was encountered` (SDPA) | Pehle **Step 2 dobara run karo** (engine restart, ~4 min). Notebooks ab **math SDPA** default kar dete hain (T4 par mem-efficient kernel crash kar sakta hai) — `🛡️ Stable math SDPA enabled` line dikhegi. Tez kernel chahiye to `PIH3_SDPA_MATH=0` set karo (risky). |
| `⚠️ Seed X failed ... continuing` | Ek seed fail hua, baaki takes ab bhi save honge; failed seed ka reason output me dikhega. |

## 🎯 Best quality vs fast

| | `Kaggle_OneClick.ipynb` | `Kaggle_OneClick_v2_BEST.ipynb` | `Kaggle_OneClick_Quality.ipynb` |
|---|---|---|---|
| Steps | 2 (DWD) | 4 + VAE decoder | 4 + VAE decoder |
| Resolution | 480p | 576p | **768p (native)** |
| Attention | Kitchen INT8 | Kitchen INT8 | **Exact FP16** (thoda slow, reference path) |
| Seeds | 1 | 2 (best pick karo) | 2 (best pick karo) |
| Speed | ⚡ ~1 min | ~2–4 min | 🐢 ~4–8 min |

Face/character match ke liye `first_image_url` me apni photo ka URL do aur BEST
notebook chalao. H3 Hindi dialogue support nahi karta — English me likho, baad me
TTS se dub karo.

> **Aur options chahiye?** Wan 3.0 (quality leaderboard par #1), MAGI-2, Hindi/Marathi
> TTS + lip-sync stack, aur GitHub ke video-production repos — sab
> [`docs/ALTERNATIVES.md`](docs/ALTERNATIVES.md) me research ke saath likhe hain.

## 📂 Files

| File | Kaam |
|---|---|
| `Kaggle_OneClick.ipynb` | Fast one-click notebook (1 cell) |
| `Kaggle_OneClick_v2_BEST.ipynb` | Updated/best one-click notebook (1 cell) |
| `Kaggle_OneClick_Quality.ipynb` | Maximum-quality notebook: 768p + VAE + FP16 (1 cell) |
| `Colab_OneClick.ipynb` | Google Colab one-click notebook (Drive output + easy Hinglish guide) |
| `config_fast.json` | Fast profile settings 👈 edit |
| `config_best.json` | Best profile settings 👈 edit |
| `config_quality.json` | Maximum-quality profile settings 👈 edit |
| `docs/ALTERNATIVES.md` | Wan 3.0 / MAGI-2 / LongCat / Hindi TTS / GitHub repos — research snapshot |
| `notebooks/pi-H3-original.ipynb` | Original 7-cell UI notebook (backup/reference) |
| `auto_block.txt` | Auto-generation code injected into the engine (per-seed error isolation + summary) |
| `scripts/validate_config.py` | Config JSON validator (stdlib, local + Kaggle) |
| `scripts/preflight.py` | GPU / RAM / disk / internet / config checks before the big download |

## 🔗 Credits & links

- Original Kaggle notebook: [unlockbulk/pi-h3-video-audio-in-2-to-4-steps](https://www.kaggle.com/code/unlockbulk/pi-h3-video-audio-in-2-to-4-steps) (AIQUEST Academy)
- Model: [Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3) · [paper](https://arxiv.org/abs/2611.22287)
- ComfyUI nodes: [Lakonik/ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow)
- License: MiniMax H3 Community License Agreement — commercial use se pehle terms check karo.

> Responsible use: sirf apne rights wali photos animate karo, real person ko bina
> permission video me na daalo, aur output ko AI-generated label karo.
