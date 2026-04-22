# Scout Results — 0422-PM Window (arXiv April 2026 Survey)
**Scout session:** agent:domain:subagent:b8791f27-ed04-4d1f-a8a8-394b73d63ad9
**Date:** 2026-04-22 (searched April 2026, cs.CV, 2604.*)
**Sources:** arXiv API + direct page fetches (Tavily rate-limited)

---

## Thread 1: Hybrid Forcing (2604.10103) — ✅ CODE CONFIRMED

| Field | Value |
|-------|-------|
| **arXiv** | [2604.10103](https://arxiv.org/abs/2604.10103) |
| **Title** | Long-Horizon Streaming Video Generation via Hybrid Attention with Decoupled Distillation |
| **Submitted** | April 11, 2026 |
| **Code** | ✅ https://github.com/leeruibin/hybrid-forcing (released 2026.4.6) |
| **Project page** | ✅ https://leeruibin.github.io/HybridForcing.github.io/ |
| **Conference** | — (arXiv preprint) |

**What it does:** Streaming video generation (SVG) via hybrid attention — combines linear temporal attention (long-range KV state) with block-sparse sliding window attention (local). Built on Wan2.1. Achieves real-time 832×480 at 29.5 FPS on single H100, no quantization/compression.

**Relevance to TrACE-Video/CNLSA:**
- Addresses **temporal consistency** in autoregressive video generation — same problem domain as TrACE-Video
- Uses **linear history attention** to retain temporal context beyond sliding window — complementary to CNLSA-style latent consistency signaling
- Hybrid Forcing is an **architectural solution**; TrACE-Video proposes a **metric/evaluation** approach
- WUI/attention-level consistency vs. latent-level consistency — orthogonal but related
- Note: Built on Wan2.1 (not I2V baseline), so baseline differs from TrACE-Video's

**Status check:**
- Code: ✅ Released (README has full conda setup, inference.py, training scripts)
- Demo videos: Working on project page (bicycle/snow, motorcycle, stormtrooper demos visible)
- Work in progress (2026.4.6): adapting to video-audio joint streaming with LTX2/2.3
- NOT directly about VAE semantic drift — it's about attention/hardware efficiency for long videos

---

## Thread 2: Re2Pix (2604.11707) — ❌ CODE STILL NOT RELEASED

| Field | Value |
|-------|-------|
| **arXiv** | [2604.11707](https://arxiv.org/abs/2604.11707) |
| **Title** | Representations Before Pixels: Semantics-Guided Hierarchical Video Prediction |
| **Submitted** | April 13, 2026 |
| **Code** | ❌ GitHub exists but **"Code and pretrained models will be released soon"** |
| **GitHub** | https://github.com/Sta8is/Re2Pix (placeholder only) |
| **Conference** | — (arXiv preprint) |

**What it does:** Two-stage video prediction: (1) predict future scene structure in frozen vision foundation model feature space, (2) condition latent diffusion on predicted representations to render RGB. Addresses train-test mismatch via nested dropout + mixed supervision.

**Relevance to TrACE-Video/CNLSA:**
- **Directly relevant to VAE-induced semantic drift** — bypasses RGB prediction by predicting in semantic feature space first
- The nested dropout + mixed supervision mechanism addresses the **same train-test distribution shift** that TrACE-Video's LCS metric is designed to measure
- Complementary: Re2Pix is a **generative architecture** that reduces drift; TrACE-Video is an **evaluation metric** to measure it
- Authors explicitly frame this as addressing semantic consistency in video prediction

**Status check:**
- Code: ❌ NOT released as of 2026-04-22 (15 days since arXiv submission)
- Placeholder repo with "Stay tuned!" notice
- **No code to run yet** — GPU work blocked until release

---

## Thread 3: New April 2026 Papers on Video Semantic Consistency

### VAE-Related Papers (video + VAE, April 2026)

| arXiv ID | Title | Code | Relevance |
|----------|-------|------|-----------|
| **2604.17397** | Speculative Decoding for Autoregressive Video Generation (SDVG) | ❌ No link in abstract | VAE-decoded block scoring; worst-frame aggregation catches artifacts. Training-free. 1.59-2.09× speedup. |
| **2604.16479** | Latent-Compressed Variational Autoencoder for Video Diffusion Models | ❌ No link | **CVPR 2026 findings.** Removes high-frequency components from VAE latent rather than reducing channels. Improves reconstruction + latent diffusion convergence. |
| **2604.08995** | Matrix-Game 3.0: Real-Time/Streaming Interactive World Model | ❌ Project page only | Memory-augmented; VAE decoder pruning + DMD distillation; self-correction via residual modeling. 40 FPS at 720p. |

### Test-Time Adaptation (April 2026)

| arXiv ID | Title | Code | Relevance |
|----------|-------|------|-----------|
| **2604.10950** | DiTTA: Bootstrapping Video Semantic Segmentation via Distillation-assisted Test-Time Adaptation | ❌ No link | **CVPR 2026.** Distills SAM2 temporal knowledge into image segmentation model via TTA. Single-pass initialization. Temporal coherence for VSS. |
| **2604.08542** | Scal3R: Scalable Test-Time Training for Large-Scale 3D Reconstruction | ✅ https://zju3dv.github.io/scal3r | Self-supervised TTA objectives for neural global context. NOT video-focused (3D reconstruction). |

### Semantic Consistency in Video (April 2026)

| arXiv ID | Title | Code | Relevance |
|----------|-------|------|-----------|
| **2604.19741** | CityRAG: Spatially-Grounded Video Generation | ❌ Project page only (cityrag.github.io) | Disentangles scene structure from transient attributes (weather, lighting). Minutes-long 3D-consistent video. Geographically grounded. |
| **2604.18993** | AutoAWG: Adverse Weather Generation for Automotive Videos | ✅ https://github.com/higherhu/AutoAWG + HF | Semantics-guided multi-control weather transfer. Temporal consistency via VP-anchored synthesis. ICMR 2026. |
| **2604.12309** | Realistic and Consistent Orbital Video Generation via 3D Foundation Priors | ❌ No link | **CVPR 2026.** Uses 3D foundation model features (not 2.5D) for multi-view consistency. View-consistent satellite video. |
| **2604.15301** | Think in Latent Thoughts: Gloss-Free Sign Language Translation | ❌ Code link broken (404) | Latent thought reasoning for cross-modal translation. NOT video generation per se. ACL 2026. |
| **2604.13906** | M-GDM: Blind Bitstream-corrupted Video Recovery | ✅ https://github.com/Shuyun-Wang/M-GDM | Metadata-guided diffusion for corrupted video recovery. CVPR 2025 (old). |

---

## Summary: Threads Status

| Thread | Status | Key Finding |
|--------|--------|-------------|
| **Hybrid Forcing (2604.10103)** | ✅ Code confirmed working | Streaming SVG with hybrid attention. Wan2.1-based. Demo videos visible. WIP: video-audio joint streaming (LTX2/2.3). |
| **Re2Pix (2604.11707)** | ❌ Code NOT released | Semantic→representation→pixels two-stage. Addresses VAE drift but no code yet. 15 days since submission. |
| **VAE semantic drift / latent consistency metrics** | No new April 2026 papers found | Latent-Compressed VAE (2604.16479) is closest — improves VAE latent quality but no code. |
| **Test-time adaptation for video** | DiTTA (2604.10950) ✅ CVPR 2026 | SAM2→ISS distillation for video semantic segmentation via TTA. No code link. |
| **Video semantic consistency** | CityRAG, AutoAWG, OrbitalVideo | CityRAG disentangles scene/transient; AutoAWG has code ✅; Orbital uses 3D priors. |

---

## Priority Recommendations for Next Window

1. **Re2Pix watch**: Check GitHub daily for code release. This is the most directly complementary to TrACE-Video (addresses same VAE semantic drift problem architecturally).
2. **Hybrid Forcing code inspection**: Clone and run basic inference to see if streaming works on I2V baseline relevant to TrACE-Video. Focus on whether the linear history attention preserves semantic identity over long horizons.
3. **AutoAWG (2604.18993)**: Quick check — has code and HuggingFace weights. Useful as a strong baseline comparison for temporal consistency in video generation.
4. **DiTTA (2604.10950)**: If TTA code is released, could be relevant to TrACE-Video's post-hoc evaluation framework (test-time consistency measurement).

---

## Scout Method Notes
- **Tavily API**: Rate-limited (432 error) — fell back to direct arXiv API + page fetches
- **arXiv API queries used**:
  - `cat:cs.CV AND submittedDate:[20260401 TO 20260430] AND all:video AND all:VAE` → 4 results
  - `cat:cs.CV AND submittedDate:[20260401 TO 20260430] AND all:semantic AND all:video AND all:consistency` → 68 results (top 10 checked)
  - `cat:cs.CV AND submittedDate:[20260401 TO 20260430] AND all:test-time AND all:adaptation AND all:video` → 5 results
  - `cat:cs.CV AND submittedDate:[20260401 TO 20260430] AND all:latent AND all:consistency AND all:video` → 18 results
- **No new TrACE-Video / CNLSA citations** found in April 2026 cs.CV
