# Scout Report: April 2026 arXiv Video Generation Papers

## Re2Pix (2604.11707) — Representations Before Pixels
- **Status:** Code NOT yet released. GitHub page says "Code and pretrained models will be released soon."
- **Approach:** Two-stage — predict semantic features from VFM (frozen vision foundation model), then use latent diffusion to render RGB frames. Addresses train-test mismatch with nested dropout + mixed supervision.
- **Key insight:** Semantic feature guidance reduces temporal drift (related to CNLSA mechanism). Designed for autonomous driving.
- **GitHub:** github.com/Sta8is/Re2Pix (MIT license, arXiv announced Apr 13 2026)

## Hybrid Forcing (2604.10103) — Long-Horizon Streaming Video Generation
- **Status:** FULLY RELEASED — paper, project page, AND code all available.
- **Project page:** leeruibin.github.io/HybridForcing.github.io/ (live demo video)
- **GitHub:** github.com/leeruibin/hybrid-forcing
- **Approach:** Hybrid attention = linear temporal attention (long-range, low-cost) + block-sparse SWA (local efficiency). Decoupled distillation: dense attention init → hybrid attention streaming. Real-time 29.5 FPS at 832x480 on single H100.
- **Built on:** Wan2.1, CausVid, Self Forcing, Rolling Forcing, SLA

## Other April 2026 Video Generation Papers (2604.*)
- AnyRecon (Apr 21): Arbitrary-view 3D reconstruction via video diffusion
- CityRAG (Apr 21): Spatially-grounded video generation for real city simulation
- UniT (Apr 21): Unified physical language for humanoid policy + world modeling
- ReImagine (Apr 21): Controllable high-quality human video via image-first synthesis
- Mask World Model (Apr 21): Predicting what matters for robot policy learning

## Summary
Re2Pix code is still pending release (promised "soon"). Hybrid Forcing is the standout — fully released with project page, demo video, and GitHub code. Several other strong April 2026 papers emerging around 3D/grounded generation and robotics.
