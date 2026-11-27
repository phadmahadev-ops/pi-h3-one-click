# ⚡ pi-H3 — Kaggle One-Click (2–4 steps, video + audio)

[pi-H3](https://huggingface.co/Lakonik/pi-H3) (Stanford / Luma AI) MiniMax H3 ko
**sirf 2–4 steps** me video + synced audio banata hai. DWD adapters last step me
frames directly predict karte hain — VAE decoder skip, isliye bahut tez.

Is repo me upstream Kaggle notebook (`unlockbulk/pi-h3-video-audio-in-2-to-4-steps`,
by AIQUEST) ka **one-click auto version** hai: **ek cell, Run All** → khud setup,
khud weights download, khud video generate, aur Gradio + Cloudflare UI bhi chaloo.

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

2. Settings → **Accelerator: GPU T4 × 2** (two GPUs zaroori), **Internet: On**.
   Optional: pehle se weights ho to unhe Kaggle Dataset me daal ke **Add Input** karo —
   Step 1 unhe reuse karega, 48 GB download bachega.
3. **Run All**. Pehli baar weights + setup me ~7–10 min, model load ~4 min.
   Uske baad video auto generate hota hai aur cell me `✅ AUTO DONE` aata hai.
4. Output: `/kaggle/working/output/` (Kaggle right sidebar se download).
   UI links bhi print hote hain: Gradio share URL + Cloudflare `<link>/aiq_video`
   (direct MP4) aur `<link>/aiq_progress` (live progress).

## ⚙️ Settings badalna (GitHub par)

Sirf **`config_fast.json`** ya **`config_best.json`** edit karo (pencil icon):

| Field | Matlab |
|---|---|
| `prompt` | Structured H3 prompt. Exact dialogue `<d>[English] ...</d>` me likho. |
| `first_image_url` | Character/face match ke liye clear front photo ka public URL. Ye **first frame** banega. |
| `resolution` | `"480p (0.4 MP) ⚡ fastest"` · `"576p (0.6 MP)"` · `"768p (1 MP, native) 🐢 slower"` |
| `duration` | `"5.2 s · 124 frames"` (aur options: 7.3s/175, 10.1s/243, 12.3s/294, 14.4s/345) |
| `steps_label` | `"⚡ 2 steps (fastest)"` · `"💎 4 steps (more detail)"` · `"🎨 4 steps + VAE decoder (best quality)"` |
| `attention` | `"Fast (Kitchen INT8)"` (tez) ya `"Exact (FP16)"` (quality) |
| `seeds` | Ek se zyada seed = utne takes, sab save hote hain |

Kaggle cell har run par GitHub se latest config pull karta hai — local edit nahi karna.

## 🎯 Best quality vs fast

| | `Kaggle_OneClick.ipynb` | `Kaggle_OneClick_v2_BEST.ipynb` |
|---|---|---|
| Steps | 2 (DWD) | 4 + VAE decoder |
| Resolution | 480p | 576p |
| Seeds | 1 | 2 (best pick karo) |
| Speed | ⚡ ~1 min | ~2–4 min |

Face/character match ke liye `first_image_url` me apni photo ka URL do aur BEST
notebook chalao. H3 Hindi dialogue support nahi karta — English me likho, baad me
TTS se dub karo.

## 📂 Files

| File | Kaam |
|---|---|
| `Kaggle_OneClick.ipynb` | Fast one-click notebook (1 cell) |
| `Kaggle_OneClick_v2_BEST.ipynb` | Updated/best one-click notebook (1 cell) |
| `config_fast.json` | Fast profile settings 👈 edit |
| `config_best.json` | Best profile settings 👈 edit |
| `notebooks/pi-H3-original.ipynb` | Original 7-cell UI notebook (backup/reference) |
| `auto_block.txt` | Auto-generation code injected into the engine |

## 🔗 Credits & links

- Original Kaggle notebook: [unlockbulk/pi-h3-video-audio-in-2-to-4-steps](https://www.kaggle.com/code/unlockbulk/pi-h3-video-audio-in-2-to-4-steps) (AIQUEST Academy)
- Model: [Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3) · [paper](https://arxiv.org/abs/2611.22287)
- ComfyUI nodes: [Lakonik/ComfyUI-piFlow](https://github.com/Lakonik/ComfyUI-piFlow)
- License: MiniMax H3 Community License Agreement — commercial use se pehle terms check karo.

> Responsible use: sirf apne rights wali photos animate karo, real person ko bina
> permission video me na daalo, aur output ko AI-generated label karo.
