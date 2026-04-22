# Nova Ideation — 0422-PM

## Gap Analysis
- Idea-B (anchor-guided interpolation) is CONFIRMED with r=0.75 but only validated on algorithmic metrics
- TrACE-Video paper frames semantic drift as a disease — but no human perception evidence that drift is actually *perceived* as uncanny by humans
- Re2Pix: code blocked, can't run it
- Hybrid Forcing: GPU-only, 29.5 FPS streaming
- **Core gap**: Is VAE semantic drift actually salient to human observers? If not, the "disease" framing is overblown.

---

## Idea: "Perceptual Drift Threshold"

**Hypothesis**: VAE-induced semantic drift in generated video is largely *invisible* to lay human observers at typical frame interpolation ratios (2×, 4×), and only becomes salient when explicitly pointed to or when drift is severe (>40% pixel-level change between anchors).

**Minimal Experiment** (CPU, <30 min):
1. Take 3 anchor frame pairs from TrACE-Video/CNLSA test set
2. Generate 3 interpolation levels: native bilinear, Idea-B anchor-guided, aggressive drift (random latent perturbation)
3. Create a simple 3-alternative forced choice (3-AFC) UI: show 3 videos side-by-side, subject picks "most natural"
4. Recruit 10–20 participants via Prolific or in-lab (or crowdsourced via quick survey)
5. Measure: (a) detection rate above chance (33%), (b) which method is preferred

**Failure Condition**: If participants detect drift at >70% above chance even for the mild anchor-guided condition, then drift is perceptually salient and the "disease" framing is valid. If detection is near chance (<50%), the "disease" is subclinical — the paper's urgency claim is overstated and the contribution should be reframed as "看不出来的亚健康" rather than a disease requiring treatment.

**Why this matters for TrACE-Video**: If Scalpel is right that the paper overclaims clinical relevance, a perceptual study grounds the claim either way. A null result (people can't see the drift) forces the authors to either weaken the framing or find an objective task where drift *does* matter (e.g., downstream action recognition accuracy).
