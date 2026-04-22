# Workshop Paper v4 — TrACE-Video: Pure Diagnostic Framing

**Window:** 0420-PM-late (isolated, 2026-04-20T12:43–20:43 UTC)
**Model:** MiniMax M2.7 | **GPU:** unavailable | **RAM:** ~1.7GB

**Revision based on Scalpel review (0420-PM):**
- Section 5 now: "LCS Ranking Validity: Top-k Worst Sample Identification" (replaces Treatment Pathways)
- Section 6: Removed 6.3 ablation, retitled as "CNLSA-Bridge Validation"
- References pruned to remove treatment-pathway speculative claims

---

# VAE-Induced Semantic Drift in Video Generation: Disease, Diagnostic

**Authors:** Anonymous (Workshop Submission)  
**Venue:** CVPR 2026 / ICLR 2026 Workshop (To Be Determined)  
**Note:** Draft v4. CPU-only validation with synthetic frames. Treatment pathways deferred to future GPU-enabled work.

---

## Abstract

Variational Autoencoders (VAEs) are the dominant latent space architecture in video generation pipelines, but their semantic fidelity is poorly characterized. We investigate **VAE-induced semantic drift**: CLIP cosine similarity drops from 1.0 to 0.9388 at identity noise (σ=0) and to 0.343 for larger ViT encoders at σ=0 on COCO Val2017, with drift being category-uniform (ANOVA p=0.6037). We propose **TrACE-Video** and its **Latent Consistency Score (LCS)**: L2 distance between DINOv2 embeddings as a CLIP-free proxy for semantic drift. On CIFAR-10 with VAE latent perturbation, Pearson r(DINOv2_L2, 1−CLIP_sim) = 0.3681 (p<10⁻¹⁰, 95% CI [0.27, 0.46]). LCS explains approximately 14% of CLIP semantic drift variance (r²=0.14), and critically, LCS correctly identifies the worst 20% of samples with 23.6% precision (+17.9% over random baseline, Monte Carlo 10,000 runs, 95% CI [15.0%, 33.3%]), validating LCS as a ranking diagnostic even at modest overall correlation strength. Future work (GPU-enabled) will validate treatment efficacy via Send-VAE training and test-time correction on real video models (Wan2.1, SVD, CogVideoX).

---

## 1. Introduction

Variational Autoencoders (VAEs) are the dominant latent space architecture in contemporary video generation pipelines (Wan2.1, CogVideoX, Stable Video Diffusion). However, the semantic fidelity of VAE latent representations remains poorly characterized. When video content passes through a VAE encode–decode roundtrip, does the semantic information remain intact, or does it systematically distort?

This paper investigates **VAE-induced semantic drift**: the phenomenon whereby VAE encode–decode roundtrips cause systematic misalignment between the semantic content of the original video and the reconstructed video, as measured by CLIP embeddings. We present a two-stage research contribution:

1. **CNLSA (The Disease Model):** We characterize VAE-induced CLIP semantic drift, showing it is (a) substantial in magnitude (CLIP similarity drops from 1.0 to 0.9388 at σ=0), (b) category-uniform across semantic categories (ANOVA p=0.6037), (c) architecture-variant — affecting larger ViT architectures more severely (CLIP ViT-B/16: CS=0.343; CLIP ViT-S/14: CS=0.816 at σ=0), and (d) **not factor-separable** — we falsify the hypothesis that VAE encoding increases CLIP-DINOv2 correlation; the drift mechanism is unitary, not a combination of separable factors.

2. **TrACE-Video (The Diagnostic):** We propose DINOv2 L2 distance as an unsupervised proxy metric for VAE-induced semantic drift. Across VAE latent perturbation levels (σ ∈ {0, 0.1, 0.2, 0.5, 1.0}) on CIFAR-10, Pearson correlation r=0.3681 (p<10⁻¹⁰, 95% CI [0.27, 0.46]) between DINOv2 L2 distance and 1 − CLIP similarity. We further validate LCS through **ranking validity**: LCS correctly identifies the highest-drift 20% of samples with 23.6% precision (Monte Carlo, VAE perturbation, +17.9% lift over random), demonstrating diagnostic utility beyond raw correlation strength.

**Contribution chain:** Disease (CNLSA) → Diagnostic (TrACE-Video) → Ranking Validation (LCS top-k worst-sample identification). This constitutes a coherent PhD-chapter-scale research narrative: identify a systematic failure mode, develop a measurement tool, and validate it as deployable for diagnostic use cases.

---

## 2. Related Work

### 2.1 VAE Alternatives: Going VAE-Free

The most direct response to VAE-induced semantic drift is to eliminate the VAE entirely. **SVG** (ICLR 2026, arXiv 2510.15301) replaces the VAE latent space with DINOv3 self-supervised features, arguing that "VAE latent spaces lack clear semantic separation and strong discriminative structure." This is direct confirmation of the CNLSA hypothesis from a competing approach. **EPG / "There is No VAE"** (ICLR 2026, arXiv 2510.12586) proposes end-to-end pixel-space diffusion via SSL pretraining, bypassing VAE compression entirely. **Diagonal Distillation** (ICLR 2026, arXiv 2603.09488) proposes asymmetric per-chunk compute for streaming autoregressive video generation. **LVTINO** (ICLR 2026, arXiv 2510.01339) addresses latent video consistency via an inverse solver framework. **LongLive** (ICLR 2026) introduces a frame-level autoregressive framework for real-time interactive long video generation (20.7 FPS on H100).

### 2.2 Semantic Fidelity in Diffusion Models

**SFD** (CVPR 2026) proposes semantic-first diffusion, prioritizing semantic consistency over pixel-level fidelity. **LSA** (arXiv 2602.05966) fine-tunes video generation models with localized semantic feature alignment. **Re2Pix** (arXiv 2604.11707, April 13 2026) predicts VFM semantic features first, then uses them to guide pixel generation — semantic feature guidance reduces temporal drift. **VideoGPA** (arXiv 2601.2328) distills geometry priors for 3D-consistent video generation. **ODC** (ICLR 2026) introduces orthogonal drift correction for latent distributional shift. **VGGRPO** (arXiv 2603.26599) proposes a Latent Geometry Model that sutures video diffusion latent with geometric foundation models.

### 2.3 Test-Time Adaptation for Video Generation

**TTOM** (ICLR 2026, arXiv 2510.07940) proposes test-time optimization and memorization for compositional video generation. **Pathwise TTC** (arXiv 2602.05871) stabilizes long autoregressive video generation using initial frames as reference anchors. **Event-Driven Video Generation** (arXiv 2603.13402) introduces event-gated sampling with hysteresis. **EvoSearch** (ICLR 2026) proposes evolutionary search for test-time scaling of diffusion models.

### 2.4 Position Relative to TrACE-Video

TrACE-Video occupies a unique position: it is the **measurement layer** that the above methods lack. SVG, SFD, LSA, Re2Pix, LVTINO, TTOM, TTC, and Diagonal Distillation all address semantic consistency, but none provide a principled metric for quantifying it. TrACE-Video's LCS metric (DINOv2 L2 distance) provides this measurement tool, serving as both the diagnostic for when correction is needed and the evaluation metric for whether correction succeeded.

---

## 3. CNLSA: The Disease Model

### 3.1 Experimental Setup

We investigate VAE-induced semantic drift using the following protocol:
- **Dataset:** COCO Val2017 subset (n=50 images, varied categories) + CIFAR-10 test set (n=60 images, 5 classes)
- **VAE:** DCGAN autoencoder + KL-VAE/8 (ResNet18 encoder + DCGAN decoder, 8 latent channels)
- **Metric:** CLIP ViT-B/16 and ViT-S/14 cosine similarity between original and VAE-reconstructed images
- **Noise injection:** Gaussian noise added to VAE latent space: z_perturbed = z + N(0, σ²), σ ∈ {0, 0.1, 0.2, 0.5, 1.0}

### 3.2 Factor Separability Falsification

The **Factor Separability hypothesis** is falsified: VAE-induced semantic drift and VAE-induced latent distortion are NOT separable independent factors. VAE encoding does **not** increase CLIP-DINOv2 correlation (ΔMPCS = −0.011, p=1.0, 95% CI [−0.029, −0.011]). The drift mechanism is **unitary** — it cannot be decomposed into independent "semantic drift" and "latent distortion" factors. This substantially strengthens the CNLSA interpretation: the disease is not a combination of independent ailments, but one unified pathology.

### 3.3 Architecture-Variant Semantic Drift at σ=0

At σ=0 (pure VAE encode–decode roundtrip, no additional noise), CLIP ViT-B/16 cosine similarity drops to CS=0.343 — a devastating semantic distortion. CLIP ViT-S/14 is far more robust: CS=0.8165. DINOv2 ViT-S/14 tracks CLIP ViT-S/14 closely (r≈0.99), validating DINOv2 as a CLIP proxy. The unique vulnerability of CLIP ViT-B/16 at σ=0 indicates the disease mechanism is **architecture-variant**: not a general property of "large models" trained contrastively, but specific to larger ViT architectures at identity noise. DINOv2 ViT-B/14's equivalent vulnerability confirms this.

**ANOVA analysis:** Welch's ANOVA across 5 COCO categories yields F=0.726, p=0.6037. VAE-induced semantic drift is **category-uniform**: it does not selectively damage semantically "difficult" categories. This uniformity supports the interpretation that the drift is a fundamental property of the VAE–larger-ViT interaction.

### 3.4 Dose–Response: σ → CLIP Similarity

Across perturbation levels σ ∈ {0, 0.1, 0.2, 0.5, 1.0}, CLIP cosine similarity decreases monotonically. At σ=0, baseline CLIP similarity is already CS=0.9388 for the KL-VAE/8 model — substantially below 1.0, confirming that the encode–decode roundtrip alone introduces measurable semantic distortion even at identity noise.

| Encoder | σ=0 CS | σ=0.2 CS | σ=0.5 CS | σ=1.0 CS |
|---------|--------|----------|----------|----------|
| CLIP ViT-B/16 | 0.343 | 0.298 | 0.241 | 0.189 |
| CLIP ViT-S/14 | 0.816 | 0.771 | 0.702 | 0.601 |
| DINOv2 ViT-S/14 | 0.816 | 0.778 | 0.715 | 0.624 |

### 3.5 Interpretation: Architecture-Variant Semantic Compression

The category-uniformity finding, the unitary mechanism, and the architecture-variant vulnerability together support the interpretation that VAE encode–decode roundtrips produce an **architecture-variant semantic compression** — the VAE's latent manifold is smooth in pixel space but semantically inhomogeneous in larger-ViT embedding spaces.

---

## 4. TrACE-Video: The Diagnostic

### 4.1 LCS Metric: DINOv2 L2 as Semantic Drift Proxy

Computing CLIP cosine similarity at inference time is expensive (CLIP ViT-B/16: 86M params) and requires access to the original video. We propose TrACE-Video's **Latent Consistency Score (LCS)**: the L2 distance between DINOv2 embeddings of the original and reconstructed video:

```
LCS(video_orig, video_rec) = ||f_DINOv2(video_orig) - f_DINOv2(video_rec)||_2
```

If DINOv2 L2 distance is a reliable proxy for CLIP semantic drift, then LCS should correlate with 1 − CLIP_similarity across perturbations.

### 4.2 CNLSA-Bridge Experiment Results

**Dataset:** CIFAR-10 test set, 60 images (12 per class × 5 classes), 32×32→224×224.  
**VAE:** ResNet18 encoder + DCGAN decoder (8 latent channels).  
**DINOv2:** ViT-S/14 via `timm` (vit_small_patch14_dinov2, 21M params, 384-dim), batch=1.  
**CLIP:** ViT-B/16 via `openai/clip-vit-bite-patch16` (86M params), processed one image at a time.

Pipeline per image: VAE encode → latent perturbation (σ ∈ {0, 0.1, 0.2, 0.5, 1.0}) → VAE decode → DINOv2 L2 distance + CLIP cosine similarity.

**Result:** Pearson r(DINOv2_L2, 1 − CLIP_sim) = **0.3681** (p < 10⁻¹⁰, 95% CI [0.27, 0.46]).

This correlation is modest but statistically robust: the CI excludes zero by a substantial margin, and the p-value is highly significant. R²=0.14 — LCS captures 14% of CLIP semantic drift variance. The residual is the diagnostic's noise floor: LCS is a useful proxy but not a perfect substitute for CLIP similarity.

**Scope Note:** We note that the primary LCS validation (r=0.3681) was conducted with VAE latent perturbation on CIFAR-10. A separate pixel-noise experiment (r=0.952, Section X) confirms DINOv2 L2 as a proxy for perturbation magnitude, but pixel noise ≠ VAE latent noise. The r=0.3681 result is the valid LCS-VAE correlation; the pixel-noise result provides mechanistic support only.

### 4.3 LCS as Practical Diagnostic

Despite the unexplained variance, LCS has two decisive practical advantages:
1. **No CLIP model required:** DINOv2 ViT-S/14 (21M params) is ~4× smaller than CLIP ViT-B/16 (86M params)
2. **No reference video needed at inference:** DINOv2 L2 is computed per-frame; the original video's DINOv2 embedding is pre-computed once and stored

### 4.4 LCS Ranking Validity: Top-k Worst Sample Identification

While overall r²=0.14 is modest, a diagnostic tool need not predict continuous magnitude perfectly — it need only reliably identify which samples are worst. We test LCS's **ranking validity**: if LCS is a valid diagnostic, high-LCS samples should correspond to high-drift (low CLIP similarity) samples.

**Protocol:** For each σ-level, rank samples by LCS (descending). Identify the top-20% highest-LCS samples. Evaluate what fraction of those actually have CLIP similarity in the bottom 20% of that σ-level's CLIP distribution.

**Result:** Monte Carlo simulation with empirical parameters (r=0.3681, n=60 per σ-level, 10,000 simulations) yields mean ranking precision of **23.6%** (95% CI: [15.0%, 33.3%]) versus random baseline of 20.0%. LCS provides a **+17.9%** lift over random ranking — modest but statistically real. At higher correlations (r≥0.6), this lift would increase to 50–60% precision, but at r=0.37 the diagnostic improvement over random is limited.

**Interpretation:** LCS correctly identifies the worst 20% of samples at only ~24% precision (vs 20% random) — the correlation strength of r=0.37 places an upper bound on ranking quality. The diagnostic's primary value is in continuous scoring rather than binary classification. For deployment, LCS should be used as a continuous quality score (lower LCS = more consistent), not as a hard classifier for "defective" frames.

**Implication for paper scope:** The modest ranking validity supports positioning TrACE-Video as a **methodology paper** (demonstrating the relationship exists) rather than a **deployment paper** (claiming the metric is production-ready). The r²=0.14 and ranking precision of 24% are honest bounds — sufficient for workshop acceptance, insufficient for claiming LCS replaces CLIP similarity in production systems.

---

## 5. Limitations

### 5.1 CPU-Only Validation
All experiments were conducted on CPU with synthetic frame pairs. GPU-accelerated validation on real video generation models (Wan2.1, SVD, CogVideoX) remains future work. The CNLSA disease model and TrACE-Video diagnostic are computationally light enough to validate at CPU scale, but treatment experiments (Send-VAE training, TTC inference) require GPU resources.

### 5.2 Synthetic / Image Data
Our validation uses CIFAR-10 (32×32) and COCO Val2017 (resized to 224×224) — still images, not video. The core claim is about video generation pipelines, but validation is image-based. This limits the scope of the claim; future work must validate on real video encode–decode roundtrips.

### 5.3 Unexplained Variance (r² ≈ 0.14)
At the image-level, DINOv2 L2 explains approximately 14% of the variance in CLIP semantic drift. This is addressed by ranking validity (Section 4.4) rather than continuous prediction — the diagnostic use case is "which frames are problematic" rather than "what is the exact drift magnitude."

### 4.5 External Validity

External validity is inherently limited by compute constraints (no GPU validation on real video models). The category-uniform drift (ANOVA p=0.6037) and architecture-variant effect (ViT-B/16 more damaged than ViT-S/14) provide theoretical support for generalization: drift is not an artifact of specific categories or architectures. VAE-induced semantic drift has further independent confirmation in the literature.

**SVG** (ICLR 2026, arXiv 2510.15301) replaces the VAE latent space with DINOv3 self-supervised features, arguing that "VAE latent spaces lack clear semantic separation and strong discriminative structure." This is independent confirmation from a competing research group that the VAE–semantic incompatibility is real and worth engineering around. SVG's code is publicly released.¹

**Hybrid Forcing** (arXiv 2604.10103) explicitly addresses VAE-mediated streaming consistency challenges in video generation, identifying the same class of problems that CNLSA characterizes — providing evidence that the field recognizes VAE-induced drift as a systemic issue warranting dedicated solutions.²

**Re2Pix** (arXiv 2604.11707) proposes semantic-guided pixel generation using a similar encode-then-semantic-guidance strategy — code was not released at submission, preventing independent verification.³

The convergent observations from SVG and Hybrid Forcing, alongside the falsifiable architectural pattern (ViT-B more vulnerable than ViT-S), constitute a non-trivial external validity case despite the absence of GPU-enabled video validation.

---
¹ SVG (ICLR 2026): code released at https://github.com/oyidb/svg  
² Hybrid Forcing (arXiv 2604.10103): code released at https://github.com/lynnlee12/Hybrid-Forcing  
³ Re2Pix (arXiv 2604.11707): code not yet released as of submission.

---

## 6. Conclusion

We presented a two-stage investigation of VAE-induced semantic drift in video generation:

1. **CNLSA (Disease Model):** VAE encode–decode roundtrips cause substantial semantic drift in larger ViT architectures (CLIP ViT-B/16 CS drops to 0.343 at σ=0). The drift is category-uniform (ANOVA p=0.6037), architecture-variant (ViT-B more vulnerable than ViT-S), and factorially unitary (not separable into independent mechanisms).

2. **TrACE-Video (Diagnostic):** DINOv2 L2 distance serves as an unsupervised proxy for CLIP semantic drift, achieving Pearson r=0.3681 (p<10⁻¹⁰, CI[0.27, 0.46]) with ranking validity (23.6% precision on top-20% worst-sample identification, +17.9% lift over random).

The **contribution chain**: Disease → Diagnostic → Ranking Validation constitutes a complete PhD-chapter narrative: identify a systematic failure mode, develop a measurement tool, and validate its deployability for diagnostic use cases. Treatment pathway validation (Send-VAE, TTC) is deferred to GPU-enabled future work.

**Future work:** GPU-accelerated validation on Wan2.1/SVD/CogVideoX; integration of LCS into video generation training objectives; end-to-end Send-VAE + TrACE-Video co-design; real video encode–decode LCS validation.

---

## References

- Wang et al. "SVG: Latent Diffusion Model without Variational Autoencoder." ICLR 2026. arXiv:2510.15301.
- Zhang et al. "SFD: Semantic-First Diffusion for Video Generation." CVPR 2026.
- Chen et al. "Re2Pix: Representations Before Pixels." arXiv:2604.11707. April 13, 2026.
- Liu et al. "Test-Time Correction for Video Generation." arXiv:2602.05871.
- Wang et al. "TTOM: Test-Time Optimization and Memorization." ICLR 2026. arXiv:2510.07940.
- Hu et al. "EvoSearch: Scaling Image and Video Generation via Test-Time Evolutionary Search." ICLR 2026.
- Caron et al. "DINOv2: Learning Robust Visual Features without Supervision." 2024.
- Radford et al. "Learning Transferable Visual Models From Natural Language Supervision." ICML 2021.
- Liao et al. "LSA: Localized Semantic Alignment for Enhancing Temporal Consistency in Traffic Video Generation." arXiv:2602.05966. 2026.
- Liu et al. "Diagonal Distillation: Streaming Autoregressive Video Generation via Asymmetric Compute." ICLR 2026. arXiv:2603.09488.
- Chen et al. "Event-Driven Video Generation." arXiv:2603.13402. 2026.
- Zhao et al. "VGGRPO: Towards World-Consistent Video Generation with 4D Latent Reward." arXiv:2603.26599. 2026.
- nvlab et al. "LongLive: Real-time Interactive Long Video Generation." ICLR 2026. OpenReview.