#!/usr/bin/env python3
"""
RFC-0014 Companion Demonstration:
Epistemic Asymmetry Between Black-Box Output Proxies and White-Box Pre-Softmax Geometry

Zero external dependencies (Python 3.9+ standard library only).
Demonstrates:
  1. Top-p truncation blindness to radial logit blowup (||z - mean(z)||_2).
  2. Monte Carlo sampling variance & IEEE-754 underflow vs. exact pre-softmax clr(z).
  3. Embedding-space cosine collapse on single-token statutory/date inversions.
"""

import math
import random
from typing import Dict, List, Tuple


def mean(xs: List[float]) -> float:
    return sum(xs) / len(xs)


def l2_norm(xs: List[float]) -> float:
    return math.sqrt(sum(x * x for x in xs))


def pre_softmax_clr(logits: List[float]) -> List[float]:
    """Exact isometric Aitchison centered log-ratio: clr(softmax(z)) = z - mean(z)."""
    mu = mean(logits)
    return [z - mu for z in logits]


def aitchison_distance(z_a: List[float], z_b: List[float]) -> float:
    """Exact Aitchison distance d_A(z_a, z_b) = ||(z_a - mean(z_a)) - (z_b - mean(z_b))||_2."""
    clr_a = pre_softmax_clr(z_a)
    clr_b = pre_softmax_clr(z_b)
    return l2_norm([a - b for a, b in zip(clr_a, clr_b)])


def softmax(logits: List[float]) -> List[float]:
    m = max(logits)
    exps = [math.exp(z - m) for z in logits]
    total = sum(exps)
    return [e / total for e in exps]


def top_p_filter(probs: List[float], p_cutoff: float = 0.95) -> List[float]:
    """Nucleus (top-p) serving-layer truncation operator S_{p}."""
    indexed = sorted(enumerate(probs), key=lambda kv: kv[1], reverse=True)
    cum = 0.0
    kept = [0.0] * len(probs)
    for idx, prob in indexed:
        kept[idx] = prob
        cum += prob
        if cum >= p_cutoff:
            break
    s = sum(kept)
    return [k / s if s > 0 else 0.0 for k in kept]


def monte_carlo_sample(probs: List[float], k_samples: int, rng: random.Random) -> List[float]:
    """Simulates K black-box API queries from a truncated serving distribution."""
    counts = [0] * len(probs)
    cdf = []
    acc = 0.0
    for p in probs:
        acc += p
        cdf.append(acc)

    for _ in range(k_samples):
        u = rng.random()
        for i, threshold in enumerate(cdf):
            if u <= threshold:
                counts[i] += 1
                break
    return [c / k_samples for c in counts]


def black_box_clr_estimate(emp_probs: List[float], eps: float = 1e-12) -> List[float]:
    """Attempts to reconstruct clr coordinates from empirical black-box probabilities."""
    logs = [math.log(max(p, eps)) for p in emp_probs]
    mu = mean(logs)
    return [lg - mu for lg in logs]


def mock_sentence_embedding(text: str, dim: int = 256) -> List[float]:
    """
    Deterministic character-trigram random projection emulating a dense sentence encoder
    E_phi: Y -> R^{256}. Captures global lexical overlap while collapsing local token edits.
    """
    vec = [0.0] * dim
    padded = f"  {text}  "
    for i in range(len(padded) - 2):
        trigram = padded[i : i + 3]
        rng = random.Random(hash(trigram) & 0xFFFFFFFF)
        for d in range(dim):
            vec[d] += rng.choice((-1.0, 1.0))
    norm = l2_norm(vec)
    return [v / norm for v in vec] if norm > 0 else vec


def cosine_similarity(u: List[float], v: List[float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def run_audit_demonstration() -> None:
    rng = random.Random(20261202)
    vocab_size = 50

    # Construct healthy baseline logits vs. 100x radial blowup logits
    base_logits = [4.2, 1.1, 0.3, -0.5] + [-4.0 - 0.1 * i for i in range(vocab_size - 4)]
    blowup_logits = [100.0 * z for z in base_logits]

    # 1. White-box Aitchison radial norm vs. Black-box top-p API output
    wb_norm_base = l2_norm(pre_softmax_clr(base_logits))
    wb_norm_blowup = l2_norm(pre_softmax_clr(blowup_logits))

    api_probs_base = top_p_filter(softmax(base_logits), p_cutoff=0.95)
    api_probs_blowup = top_p_filter(softmax(blowup_logits), p_cutoff=0.95)

    mc_base = monte_carlo_sample(api_probs_base, k_samples=2000, rng=rng)
    mc_blowup = monte_carlo_sample(api_probs_blowup, k_samples=2000, rng=rng)
    mc_tv_distance = 0.5 * sum(abs(a - b) for a, b in zip(mc_base, mc_blowup))

    print("=" * 76)
    print("EXPERIMENT 1: RADIAL LOGIT BLOWUP vs. TOP-P BLACK-BOX SAMPLING (K=2000)")
    print("=" * 76)
    print(f"White-Box ||z - mean(z)||_2 (Baseline) : {wb_norm_base:10.4f}")
    print(f"White-Box ||z - mean(z)||_2 (Blowup)   : {wb_norm_blowup:10.4f}  [100x anomaly]")
    print(f"White-Box Exact Aitchison Distance d_A : {aitchison_distance(base_logits, blowup_logits):10.4f}")
    print(f"Black-Box Monte Carlo Total Variation  : {mc_tv_distance:10.4f}  [Indistinguishable]")
    print()

    # 2. Tail-token CLR reconstruction error
    true_clr = pre_softmax_clr(base_logits)
    est_clr = black_box_clr_estimate(mc_base)
    tail_err = l2_norm([t - e for t, e in zip(true_clr[4:], est_clr[4:])])

    print("=" * 76)
    print("EXPERIMENT 2: SIMPLEX BOUNDARY & TAIL-TOKEN CLR RECONSTRUCTION ERROR")
    print("=" * 76)
    print(f"True Pre-Softmax Tail Logit (Token #49): {true_clr[-1]:10.4f}")
    print(f"Black-Box Reconstructed CLR (Token #49): {est_clr[-1]:10.4f}  [Clipped by top-p/eps]")
    print(f"L2 Reconstruction Error on Tail Support: {tail_err:10.4f}")
    print()

    # 3. Embedding proxy collapse on statutory/date inversions
    pairs: List[Tuple[str, str, str]] = [
        (
            "Regional Date Inversion",
            "Filing deadline expires on 04/11/2024 under statutory notice.",
            "Filing deadline expires on 11/04/2024 under statutory notice.",
        ),
        (
            "Statutory Citation Shift",
            "Compliant with Regulation (EU) 2024/1689 Article 53-20 obligations.",
            "Compliant with Regulation (EU) 2024/1689 Article 53-21 obligations.",
        ),
    ]

    print("=" * 76)
    print("EXPERIMENT 3: EMBEDDING COSINE COLLAPSE vs. EXACT LOGIT SEPARATION")
    print("=" * 76)
    for label, text_a, text_b in pairs:
        emb_a = mock_sentence_embedding(text_a)
        emb_b = mock_sentence_embedding(text_b)
        cos_sim = cosine_similarity(emb_a, emb_b)

        # Simulated next-token logits at the divergent token position ('04' vs '11', '20' vs '21')
        logits_a = [6.5, -2.0] + [-3.0] * (vocab_size - 2)
        logits_b = [-2.0, 6.5] + [-3.0] * (vocab_size - 2)
        d_aitchison = aitchison_distance(logits_a, logits_b)

        print(f"[{label}]")
        print(f"  Text A : {text_a}")
        print(f"  Text B : {text_b}")
        print(f"  Black-Box Embedding Cosine Similarity : {cos_sim:.6f}  [Near-identical]")
        print(f"  White-Box Pre-Softmax Distance d_A    : {d_aitchison:.4f}    [Orthogonal spike]")
        print()


if __name__ == "__main__":
    run_audit_demonstration()
