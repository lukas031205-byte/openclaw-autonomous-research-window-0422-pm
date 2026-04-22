# Scout Results — 0422-PM (April 2026)

**Scout:** Scout subagent (MiniMax M2.7, isolated)  
**Search:** April 2026 papers on Hybrid Forcing, Re2Pix, video generation / VAE semantic drift  
**Time:** 15:10-15:13 CST

---

## 1. Hybrid Forcing — 2604.10103 ✅ CODE CONFIRMED
- **Title:** Long-Horizon Streaming Video Generation via Hybrid Attention with Decoupled Distillation
- **Year:** Apr 11, 2026
- **Code:** ✅ github.com/leeruibin/hybrid-forcing — confirmed live (README, requirements.txt, inference.py, train.py, demo video)
- **Project page:** ✅ leeruibin.github.io/HybridForcing.github.io
- **Relevance:** Hybrid attention (linear + SWA) + decoupled distillation → 29.5 FPS on H100 at 832×480. Architectural analog to CNLSA two-stage (semantic → visual). Addresses long-horizon temporal consistency via KV-cache eviction, similar to TrACE-Video compute gate philosophy.

## 2. Re2Pix — 2604.11707 ⚠️ CODE NOT YET RELEASED
- **Title:** Representations Before Pixels: Semantics-Guided Hierarchical Video Prediction
- **Year:** Apr 13, 2026
- **Code:** ⚠️ github.com/Sta8is/Re2Pix — "will be released soon" (NOT released as of scan)
- **Project page:** ❌ No dedicated project page
- **Relevance:** Most CNLSA-adjacent. Two-stage: (1) DINOv2 VFM features autoregressive forecast, (2) WAN2.1 VAE latent diffusion conditioned on features. Nested dropout + mixed supervision for train-test distribution gap. Mirrors CNLSA semantic-first design. **Code not released is a blocker.**

## 3. LumiVid — 2604.11788 ⚠️ CODE NOT FOUND
- **Title:** HDR Video Generation via Latent Alignment with Logarithmic Encoding
- **Year:** Apr 13, 2026
- **Code:** ⚠️ No code URL on HDR-LumiVid.github.io
- **Project page:** ✅ HDR-LumiVid.github.io
- **Relevance:** LogC3 encoding aligns HDR distributions to VAE latent space via LoRA. Addresses VAE mismatch directly (complementary to CNLSA/TrACE-Video). 

## 4. SemanticGen — 2512.20619 (Dec 2025)
- **Title:** SemanticGen: Video Generation in Semantic Space
- **Year:** Dec 2025 (v3 Jan 2026)
- **Code:** Not verified in this scan
- **Project page:** ✅ jianhongbai.github.io/SemanticGen/
- **Relevance:** Two-stage: semantic diffusion → VAE latent diffusion. Same architecture as CNLSA treatment pathway. Well-known in the research program.

---

## Key Finding
**Re2Pix code is NOT released.** The GitHub repo says "will be released soon." This means Re2Pix cannot be used as a Kernel artifact in this window. Priority shift: Hybrid Forcing is the only confirmed working code from April 2026.

## Updated Priority
1. **Hybrid Forcing** (code✅) — temporal consistency + streaming architecture
2. **Re2Pix** (code blocked) — follow up when released
3. **Workshop paper v5** — GAP-1/GAP-2 fixed, needs Scalpel review
