# Alternatives to this one-click setup (researched Nov 2026)

Ye repo **speed** ke liye hai (pi-H3 = MiniMax H3 ke 2–4 step adapters). Agar aapko
**ekdam best quality**, **Hindi/Marathi dialogue**, ya **poora production pipeline**
chahiye to ye options dekho. Links/source niche hain.

## 1. Quality leaderboard (Artificial Analysis, blind human votes)

[AA-Video-T2V v2.1](https://artificialanalysis.ai/video/leaderboard/text-to-video) —
audio ke saath text-to-video, Elo:

| Rank | Model | Elo | Kya hai |
|---|---|---|---|
| 1 | **Wan 3.0** (Alibaba) | 1175 | 30s, 1080p, multi-shot, native audio. **API/web-only** (wan30.io), weights nahi. ~$12/min |
| 2 | Utopai X | 1173 | No public API |
| 3 | **MiniMax H3 (768p)** | 1164 | **Best open weights** — is repo ka base model. ~$4.80/min API ya local |
| 5 | Dreamina Seedance 2.5 | 1154 | ~$34/min |
| 30 | Veo 3.1 | 964 | ab purana ho gaya is list me |

Image-to-video me #1 **MAGI-2** (Sand.ai, Elo 1163), phir Seedance 2.5 (1158);
open-weights me phir se MiniMax H3 (1135).

**Takeaway:** khud chalane ke liye MiniMax H3 ab bhi best open option hai. Is repo ka
`Kaggle_OneClick_Quality.ipynb` usi ka 768p + 4-step + VAE decoder variant hai.

> Wan 3.0 ka koi **public API** nahi mila (sirf [wan30.io](https://wan30.io) web app).
> Isliye yahan fake API wrapper nahi likha — browser se test karo.

## 2. Hindi / Marathi bolne ke liye

Koi bhi trending T2V model Hindi/Marathi dialogue **stably support nahi karta**:

- **MiniMax H3** official stable languages: ar, zh, en, fr, de, it, ja, ko, pt, ru, es.
- **LTX-2.5**: en, de, es, fr, ja, ko, zh, it, pt; Dub-It validated sirf en/fr/es/de/ru.
- **AURA-5B** card khud kehta hai: "trained and evaluated on English speech; other languages untested."

Isliye reliable pipeline:

```
Hindi/Marathi text  --Indic-Speak / IndicF5-->  WAV  --Lip-sync / audio-driven avatar-->  MP4
```

| Step | Option | License / note |
|---|---|---|
| Hindi+Marathi TTS | [bodhan-ai/indic-speak](https://huggingface.co/bodhan-ai/indic-speak) — 22 Indian langs, Hindi/Marathi production, ~200 ms | Indic Open Model License; gated |
| Chhota TTS | [ai4bharat/IndicF5](https://huggingface.co/ai4bharat/IndicF5) — 11 langs incl. Hindi/Marathi, 0.4B | MIT; gated |
| Lip-sync (existing video) | [ByteDance/LatentSync-1.5](https://huggingface.co/ByteDance/LatentSync-1.5) | language-agnostic |
| Audio → talking head | [LongCat-Video-Avatar-1.6](https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.6) — 2 GPU, INT8, MIT, human-eval #2 | Hindi validated nahi — audio-driven hona chahiye |
| Real-time, lightweight | [kyutai/AURA-1.3B](https://huggingface.co/kyutai/AURA-1.3B) — 1.3B, 4 steps, `generate.py --image --audio` | **non-commercial only** |
| Cinematic S2V (heavy) | [Wan2.2-S2V-14B](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B) | ~80 GB VRAM |

⚠️ XTTS-v2 me Hindi hai, **Marathi nahi**.

## 3. Model stores / hubs (Hugging Face ke alava)

- [ModelScope](https://www.modelscope.cn/models) — Alibaba ka hub; Wan/Qwen yahan pehle milte hain.
- [Kaggle Models](https://www.kaggle.com/models) — is repo ka setup yahin chal raha hai.
- [CivitAI](https://civitai.com/models) — checkpoints + video LoRAs (content filter rakho).
- API bina weights download kiye: [fal.ai](https://fal.ai/models), [Replicate](https://replicate.com/collections/video-generation), [WaveSpeed](https://wavespeed.ai).

## 4. GitHub par aur repos (video production / agents)

| Repo | Stars | Kya karta hai |
|---|---|---|
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | ~84k | Agentic video production system, 12 pipelines, 100+ tools |
| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | ~32k | Viral video clone workflow, 100 variants |
| [HBAI-Ltd/Toonflow-app](https://github.com/HBAI-Ltd/Toonflow-app) | ~23k | Open-source AI short-drama / motion-comic studio, self-hosted |
| [HKUDS/ViMax](https://github.com/HKUDS/ViMax) | ~13k | Director + screenwriter + producer + generator, all-in-one agent |
| [duixcom/Duix-Avatar](https://github.com/duixcom/Duix-Avatar) | ~16k | Offline digital-human / avatar cloning toolkit |
| [Tencent-Hunyuan/HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo) | ~13k | Video foundation model |
| [hao-ai-lab/FastVideo](https://github.com/hao-ai-lab/FastVideo) | ~5k | Video generation ko fast karne wala inference/training framework |
| [Alibaba-Quark/LiveAvatar](https://github.com/Alibaba-Quark/LiveAvatar) | ~2.5k | Real-time streaming audio-driven avatar (ECCV 2026) |
| [Francis-Rings/StableAvatar](https://github.com/Francis-Rings/StableAvatar) | ~1.3k | Infinite-length audio-driven avatar, MIT |
| [MeiGen-AI/llia](https://github.com/MeiGen-AI/llia) | ~153 | Low-latency interactive avatar |

Hindi TTS repos: [svayatta/pratidhvani](https://github.com/svayatta/pratidhvani) (Indian language voice cloning, watermark),
[Prahaladha-Reddy/hima-finetune](https://github.com/Prahaladha-Reddy/hima-finetune) (Telugu/Hindi voice training on free T4),
[927tanmay/react-ai-voice-avatar](https://github.com/927tanmay/react-ai-voice-avatar) (Hindi-tagged browser avatar).

> Ye list research snapshot hai — stars/Elo badalte rehte hain. Koi bhi model Hindi/Marathi
> dialogue ke liye "validated" nahi hai; apne text se ek chhota test zaroor karein.
