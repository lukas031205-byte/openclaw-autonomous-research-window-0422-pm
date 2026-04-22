"""
CIFAR-10 Idea-B validation: anchor-guided interpolation
r=0.75 was validated on COCO val2017 with DINOv2 L2.
This is a CPU sanity check on CIFAR-10.

Protocol:
- For each pair of CIFAR-10 images (img_A, img_B), compute alpha=0.5 interpolation
  using direct pixel blend (simulating what a generative model would produce)
- Compute DINOv2 L2 features for original images and interpolated frame
- Compute CLIP semantic features
- Measure: does interpolated frame's DINOv2 cluster with A and B?
- Pearson r across pairs: correlation of DINOv2-L2 similarity vs CLIP-CLIP similarity
"""

import torch
import numpy as np
import open_clip
from PIL import Image
import torchvision.transforms as T
from scipy.stats import pearsonr
import os, glob

# --- Setup ---
device = "cpu"
print(f"Device: {device}")

# Load DINOv2 (via OpenCLIP's ViT)
print("Loading DINOv2 (ViT-L/14)...")
clip_model, _, clip_preprocess = open_clip.create_model_and_transforms(
    'ViT-L-14', pretrained='datacomp_xl_s13b_b90k', device=device
)
clip_model.eval()
print("DINOv2 loaded.")

# CIFAR-10 labels for reference
cifar10_labels = ['airplane', 'automobile', 'bird', 'cat', 'deer',
                  'dog', 'frog', 'horse', 'ship', 'truck']

# Load images
img_dir = "/home/kas/.openclaw/workspace-domain/research/autonomous-research-window-0422-pm/cifar10_pairs"
img_files = sorted(glob.glob(f"{img_dir}/img_*.png"))
print(f"Found {len(img_files)} images")

# Build 20 pairs: (0,1), (2,3), ..., (38,39)
pairs = [(2*i, 2*i+1) for i in range(20)]
print(f"Using {len(pairs)} pairs")

def get_dino_features(img_pil):
    """Extract DINOv2 L2-norm features using OpenCLIP ViT-L/14"""
    x = clip_preprocess(img_pil).unsqueeze(0).to(device)
    with torch.no_grad():
        feat = clip_model.encode_image(x)
        feat = feat / feat.norm(dim=-1, keepdim=True)
    return feat.squeeze(0).float().numpy()

def get_clip_text_features(labels):
    """Get CLIP text features for labels"""
    text = open_clip.tokenize(labels).to(device)
    with torch.no_grad():
        feat = clip_model.encode_text(text)
        feat = feat / feat.norm(dim=-1, keepdim=True)
    return feat.float().numpy()

# Get CLIP text features for all CIFAR labels
text_feats = get_clip_text_features(cifar10_labels)
print("Text CLIP features computed")

results = []

for idx, (i, j) in enumerate(pairs):
    img_a = Image.open(img_files[i]).convert('RGB')
    img_b = Image.open(img_files[j]).convert('RGB')
    
    # Pixel-space interpolation at alpha=0.5
    arr_a = np.array(img_a).astype(np.float32)
    arr_b = np.array(img_b).astype(np.float32)
    arr_interp = (arr_a + arr_b) / 2.0
    img_interp = Image.fromarray(arr_interp.astype(np.uint8))
    
    # DINOv2 features
    feat_a = get_dino_features(img_a)
    feat_b = get_dino_features(img_b)
    feat_interp = get_dino_features(img_interp)
    
    # Cosine similarity between interpolated and each endpoint
    sim_interp_a = np.dot(feat_interp, feat_a)
    sim_interp_b = np.dot(feat_interp, feat_b)
    
    # DINOv2 L2 distance between interp and each endpoint
    dist_interp_a = np.linalg.norm(feat_interp - feat_a)
    dist_interp_b = np.linalg.norm(feat_interp - feat_b)
    
    # Semantic consistency: CLIP cosine similarity between endpoints
    label_idx_a = int(img_files[i].split('_')[-1].split('.')[0]) // 4
    label_idx_b = int(img_files[j].split('_')[-1].split('.')[0]) // 4
    label_idx_a = label_idx_a % 10
    label_idx_b = label_idx_b % 10
    
    # CLIP cosine between A and B
    sim_clip_a_b = np.dot(text_feats[label_idx_a], text_feats[label_idx_b])
    
    # Average DINOv2 similarity of interp to both endpoints
    avg_sim = (sim_interp_a + sim_interp_b) / 2.0
    
    results.append({
        'pair_idx': idx,
        'img_a_idx': i,
        'img_b_idx': j,
        'label_a': label_idx_a,
        'label_b': label_idx_b,
        'sim_interp_a': float(sim_interp_a),
        'sim_interp_b': float(sim_interp_b),
        'avg_sim': float(avg_sim),
        'dist_interp_a': float(dist_interp_a),
        'dist_interp_b': float(dist_interp_b),
        'clip_sim_a_b': float(sim_clip_a_b),
    })
    
    if idx < 3:
        print(f"  Pair {idx}: label_A={label_idx_a}({cifar10_labels[label_idx_a]}) "
              f"label_B={label_idx_b}({cifar10_labels[label_idx_b]}) "
              f"sim_interp_a={sim_interp_a:.3f} sim_interp_b={sim_interp_b:.3f} "
              f"clip_sim(A,B)={sim_clip_a_b:.3f}")

# Compute Pearson r: avg_sim (DINOv2 consistency) vs clip_sim_a_b (semantic relatedness)
avg_sims = [r['avg_sim'] for r in results]
clip_sims = [r['clip_sim_a_b'] for r in results]

r_stat, p_val = pearsonr(avg_sims, clip_sims)
print(f"\n=== CIFAR-10 Idea-B Validation ===")
print(f"Pearson r (DINOv2 avg_sim vs CLIP semantic sim): r={r_stat:.4f}, p={p_val:.4e}")
print(f"n={len(pairs)} pairs")
print(f"Mean DINOv2 sim (interp to endpoints): {np.mean(avg_sims):.4f} ± {np.std(avg_sims):.4f}")
print(f"Mean CLIP sim (A to B): {np.mean(clip_sims):.4f} ± {np.std(clip_sims):.4f}")

# Idea-B hypothesis: semantic consistency of interpolated frame
# correlates with semantic relatedness of endpoints
# If r > 0 and significant: Idea-B confirmed on CIFAR-10
if p_val < 0.05:
    print(f"\nResult: {'CONFIRMED' if r_stat > 0 else 'CHALLENGED'} (p < 0.05)")
else:
    print(f"\nResult: INCONCLUSIVE (p >= 0.05)")

# Save results
import json
with open("/home/kas/.openclaw/workspace-domain/research/autonomous-research-window-0422-pm/cifar10_idea_b_results.json", "w") as f:
    json.dump({
        'pearson_r': float(r_stat),
        'p_value': float(p_val),
        'n_pairs': len(pairs),
        'mean_dino_sim': float(np.mean(avg_sims)),
        'mean_clip_sim': float(np.mean(clip_sims)),
        'per_pair': results
    }, f, indent=2)
print("\nResults saved to cifar10_idea_b_results.json")
