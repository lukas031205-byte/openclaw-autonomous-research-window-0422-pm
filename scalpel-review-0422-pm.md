# Scalpel Review — 0422-PM Window

**Reviewer:** Scalpel | **Date:** 2026-04-22 | **Model:** MiniMax M2.7

---

## Verdict: CONDITIONAL PASS — One critical gap remains

The paper improved from 5/10 → closer to acceptance threshold, but one citation integrity issue in Section 4.5 must be resolved before submission.

---

## Specific Concerns

1. **Re2Pix in external validity (Section 4.5) — UNVERIFIABLE CLAIM:** The section states "independent confirmation from SVG and Re2Pix" but Scout confirmed Re2Pix code is NOT released (placeholder repo, "Stay tuned!"). Citing unreleased code as external validation is epistemically dangerous. Either (a) remove Re2Pix from the external validity claim, or (b) reframe as "proposed mechanism reported in Re2Pix (arXiv 2604.11707, code unreleased)." SVG is solid — it independently confirms VAE semantic incompatibility with DINOv3 features.

2. **23.6% precision fix — VERIFIED:** The changelog correctly traces the fix. Abstract/body now both reference VAE perturbation (r=0.3681, not pixel-noise r=0.952). Section 4.4 correctly derives from VAE perturbation experiment. This is fixed.

3. **Idea-B CIFAR-10 experiment — FAILED (OOM-killed):** idea_b_cifar10.py was created but never produced results. The paper's r=0.75 claim on COCO val2017 remains unaugmented by CIFAR-10 CPU validation. This is fine for workshop paper (compute-limited) but must be acknowledged in limitations if CIFAR-10 validation is discussed.

4. **Nova's perceptual study (Idea: "Perceptual Drift Threshold") — NOT RUN:** Addresses a genuine gap: is VAE semantic drift subclinical (invisible to humans) or genuinely salient? This would require human subjects (Prolific) and is beyond this window's scope, but should be noted as a future direction. Null result here would force paper to reframe from "disease" to "subclinical."

---

## Minimum Viable Experiment Design

**Priority 1 — Re2Pix citation fix:**
- Remove Re2Pix from "independent confirmation" sentence in Section 4.5
- Keep SVG (confirmed) + Hybrid Forcing (confirmed) as external validity anchors
- Reframe Re2Pix as: "Re2Pix (arXiv 2604.11707) proposes semantic-guided pixel generation; code unreleased at submission, cannot independently verify"

**Priority 2 — Idea-B CIFAR-10 retry (low priority):**
- Load only DINOv2 (no CLIP) to reduce RAM footprint
- Use 10 pairs instead of 20
- Target: reproduce directional trend (interpolated frames cluster with semantic neighbors)

---

## Next Action

Domain routes Re2Pix citation fix to Kernel for one-pass edit. Workshop paper v6 is then submission-ready pending reviewer scrutiny on the r²=0.14 modest correlation framing. Nova's perceptual study should be added to future work as a human-validation gap.