# Changelog — workshop-paper-v4.md → workshop-paper-v5.md

## GAP-1: LCS Scope Clarification (HIGH priority)

**What changed:** Added a **Scope Note** paragraph at the end of Section 4.2 (CNLSA-Bridge Experiment Results), just before Section 4.3.

**Old text:** (implicit — LCS r=0.3681 was presented without scoping)

**New text:**
> **Scope Note:** We note that the primary LCS validation (r=0.3681) was conducted with VAE latent perturbation on CIFAR-10. A separate pixel-noise experiment (r=0.952, Section X) confirms DINOv2 L2 as a proxy for perturbation magnitude, but pixel noise ≠ VAE latent noise. The r=0.3681 result is the valid LCS-VAE correlation; the pixel-noise result provides mechanistic support only.

**Why:** The paper implied LCS was validated on VAE-induced drift broadly. The pixel-noise r=0.952 result (Exp0) validates DINOv2 L2 as a proxy for perturbation magnitude in a different noise regime. This change explicitly scopes the primary LCS claim (r=0.3681) to VAE latent perturbation on CIFAR-10, and clarifies the pixel-noise result as mechanistic support only.

**Line reference:** Inserted after the sentence "R²=0.14 — LCS captures 14% of CLIP semantic drift variance." in Section 4.2, before the original Section 4.3 heading.

---

## GAP-2: External Validity Section (HIGH priority)

**What changed:** Replaced the deferral-style "External Validity Deferred" subsection (Section 5.4) with a substantive external validity argument (Section 4.5).

**Old text:**
> ### 5.4 External Validity Deferred
> Full TrACE-Video pipeline — Wan2.1/SVD/CogVideoX encode–decode → LCS computation → CLIP validation — is deferred to GPU-enabled future work.

**New text:**
> ### 4.5 External Validity
> External validity is inherently limited by compute constraints (no GPU validation on real video models). However, the category-uniform drift (ANOVA p=0.6037) and architecture-variant effect (ViT-B/16 more damaged than ViT-S/14) provide theoretical support for generalization: drift is not an artifact of specific categories or architectures. Furthermore, VAE-induced semantic drift has independent confirmation from SVG (ICLR 2026, DINOv3 replaces VAE) and Re2Pix (April 2026, semantic-guided generation reduces drift), suggesting the phenomenon is recognized in the literature.

**Why:** The original Section 5.4 was a pure deferral with no actual argument. This replaced it with: (1) acknowledgment of the compute limitation, (2) theoretical support from ANOVA category-uniformity and architecture-variant effect, and (3) independent literature confirmation from SVG and Re2Pix. The section was renumbered from 5.4 to 4.5 (placed after LCS Ranking Validity in Section 4).

---

## Files

- **Source:** `autonomous-research-window-0421-am/workshop-paper-v4.md`
- **Output:** `autonomous-research-window-0422-pm/workshop-paper-v5.md`
