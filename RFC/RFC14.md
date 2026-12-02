# RFC-0014: Epistemic Asymmetry Between Black-Box Output Proxies and White-Box Mechanistic Auditing Under Regulation (EU) 2024/1689 (EU AI Act)

**Status:** Request for Comments (Standards & Regulatory Architecture)  
**Date:** 2026-12-02  
**Domain:** Compositional Information Geometry, Mechanistic Interpretability, & EU AI Act Compliance  
**Target Corpus:** General-Purpose AI (GPAI) Models & High-Risk AI Systems  

---

## Abstract

This RFC formalizes the mathematical bounds separating **black-box output-only auditing**—specifically Multi-Sample Monte Carlo Token Frequency Estimation and Embedding-Space Proxy Metrics—from **white-box mechanistic interpretability** (pre-softmax Aitchison centered log-ratio geometry, cellular sheaf coboundary verification, and geodesic depth-loop holonomy). We prove that under hidden serving-layer transformations (temperature scaling, top-$p$/top-$k$ truncation, and quantized weight routing), black-box proxies are non-injective projections that destroy isometric distance and conceal internal layer anomalies. Grounded in **Regulation (EU) 2024/1689 (EU AI Act)**—specifically **Articles 13, 15, 51, 53, and 55**—we demonstrate why permitting closed-weight opacity for systemic-risk and high-risk models creates an irreconcilable regulatory paradox: mandating rigorous adversarial evaluation, accuracy, and cybersecurity auditing while withholding the mathematical substrate required to verify them independently.

---

## 1. Problem Statement & Epistemic Boundary

A foundational assumption in commercial AI governance is that external auditors, downstream deployers, and national competent authorities can verify model reliability, robustness, and compliance solely via text-level API sampling. Let a transformer language model $M_\theta$ map an input sequence $x \in \mathcal{X}$ through $N$ hidden states $h_0, \dots, h_{N-1} \in \mathbb{R}^D$ to a pre-softmax logit vector $z \in \mathbb{R}^V$, followed by a stochastic serving operator $\mathcal{S}_{\tau, p, k}: \mathbb{R}^V \to \Delta^{V-1}$:

$$z = W_U h_{N-1} + b_U, \qquad \hat{p} = \mathcal{S}_{\tau, p, k}\big(\sigma(z)\big)$$

When a provider withholds model parameters $\theta$, hidden activations $\{h_l\}_{l=0}^{N-1}$, and pre-softmax logits $z$, any external audit is restricted to the pushforward measure $\mathcal{S}_\# P_\theta(\cdot \mid x)$ on discrete token sequences.

---

## 2. Mathematical Analysis of Black-Box vs. White-Box Regimes

### 2.1 Multi-Sample Monte Carlo Token Frequency Estimation
Suppose an auditor queries a closed-weight endpoint $K$ times on an identical prompt $x$ to estimate empirical token probabilities $\tilde{p}_i = \frac{1}{K} \sum_{m=1}^K \mathbb{I}(y^{(m)} = v_i)$.

1. **Zero-Truncation Information Loss (Nucleus/Top-$k$ Clipping):** Let $\mathcal{V}_{\text{active}} \subset \{1, \dots, V\}$ denote the surviving support after top-$p$ or top-$k$ filtering. For every token $j \notin \mathcal{V}_{\text{active}}$, $\hat{p}_j = 0$ identically, regardless of whether $z_j = -5.0$ or $z_j = -500.0$. Consequently, empirical frequency estimation cannot detect **radial logit blowup** ($\|z - \bar{z}\|_2 \to \infty$) or tail-distribution pathologies.
2. **Simplex Boundary Distortion:** As established in compositional data analysis (Aitchison geometry), mapping $z \in \mathbb{R}^V$ onto the probability simplex $\Delta^{V-1}$ via Softmax $\sigma(z)$ is non-invertible (invariant under uniform shifts $z \mapsto z + c\mathbf{1}$) and suffers from floating-point underflow ($\hat{p}_j < \epsilon_{\text{mach}}$) near $\partial \Delta^{V-1}$. Recovering centered log-ratios via $\widehat{\text{clr}}_i = \ln(\tilde{p}_i + \epsilon) - \frac{1}{V}\sum_{j=1}^V \ln(\tilde{p}_j + \epsilon)$ introduces unbounded variance $\operatorname{Var}(\ln \tilde{p}_i) \approx \frac{1 - p_i}{K p_i}$ for low-probability tail tokens ($p_i \ll 1/K$), making $K$-sample Monte Carlo estimation sample-complexity prohibitive ($K = \Omega(1/p_{\min})$) for rare failure modes.
3. **Hidden Serving-Layer Non-Stationarity:** Commercial endpoints dynamically alter quantization precision (e.g., FP16 $\to$ INT8/FP8), speculative decoding drafts, or routing weights across load conditions. Because $\tilde{p}$ conflates base model weights $\theta$ with serving-layer perturbations, black-box sampling violates stationarity across audit windows.

### 2.2 Embedding-Space Proxy Metrics
To bypass vocabulary-level sparsity, black-box evaluators frequently map text completions $y$ through an auxiliary encoder $E_\phi: \mathcal{Y} \to \mathbb{R}^{d_{\text{emb}}}$ and compute cosine similarity or Euclidean distance.

1. **Non-Injectivity & Quotient Collapse:** Because $d_{\text{emb}} \ll V \cdot L$ (e.g., $d_{\text{emb}} = 1536$ compressing multi-thousand-token sequences), $E_\phi$ is a many-to-one projection with a massive nullspace. Syntactically minimal perturbations—such as inverting a statutory citation (`§ 53-20` $\to$ `§ 53-21`) or a regional date (`04/11/2024` $\to$ `11/04/2024`)—produce near-zero displacement in embedding space ($\cos(E_\phi(y), E_\phi(y')) > 0.99$) while inverting legal truth value.
2. **Metric Alienation:** Distances induced by an external auxiliary encoder $E_\phi$ reflect the training geometry of $\phi$, not the Riemannian metric or representational manifold of the audited model $M_\theta$.

### 2.3 White-Box Mechanistic Interpretability Methods
Direct access to model weights $\theta$ and intermediate activations $\{h_l\}_{l=0}^{N-1}$ circumvents projection loss, enabling exact verification through pre-softmax Aitchison centered log-ratios ($z - \bar{z}\mathbf{1}$), cellular sheaf 0-coboundary verification ($\|\delta^0 s\|_2$) to isolate mid-pass anomalies, and geodesic $SO(k)$ depth-loop holonomy to track representational drift across layers.

A comparative evaluation of audit methodologies illustrates the structural superiority of white-box inspection:

| Audit Dimension | Monte Carlo Token Sampling | Embedding Proxy Metrics | White-Box Mechanistic Audit |
| :--- | :--- | :--- | :--- |
| **Mathematical Domain** | Truncated simplex $\mathcal{S}(\Delta^{V-1})$ | Auxiliary space $\mathbb{R}^{d_{\text{emb}}}$ ($d_{\text{emb}} \ll V$) | Full tangent/logit space $\mathbb{R}^D \oplus \mathbb{R}^V$ |
| **Tail / Rare-Event Sensitivity** | $\mathcal{O}(1/p_{\min})$ sample complexity; blind below top-$p$/$k$ cutoff | Masks single-token identifier/date inversions | Exact deterministic evaluation ($\mathcal{O}(1)$ forward pass) |
| **Internal Tampering Detection** | Undetectable if surface fluency is preserved | Undetectable under semantic paraphrase | Exact $H^1$ coboundary localization ($\|\delta^0 s\|_2 > 0$) |
| **Quantization / Serving Drift** | Conflated with sampling temperature/seed noise | Low sensitivity to weight-precision degradation | Direct geodesic holonomy $\Delta_{\text{depth}}$ measurement |

---

## 3. Regulatory Grounding in the EU AI Act (Regulation (EU) 2024/1689)

The mathematical limitations of black-box testing conflict directly with the enforcement architecture of **Regulation (EU) 2024/1689**:

1. **Systemic-Risk Mandates vs. Closed-Weight Opacity:** Articles 51 and 55 require providers of systemic-risk GPAI models ($>10^{25}$ training FLOPs) to execute adversarial testing, mitigate Union-level risks, and ensure cybersecurity, yet they do not mandate public weight release, reducing external audits to unverified self-attestations.
2. **Inverted Transparency Incentives:** Article 53(2) exempts open-weight models from basic technical documentation duties unless classified as systemic-risk, whereas closed-weight models below threshold may withhold internal parameters entirely while supplying high-level summaries.
3. **Downstream Compliance Paralysis:** Articles 13 and 15 hold deployers of high-risk systems legally accountable for robustness and safety, forcing them to guarantee invariants on foundation models they cannot inspect.

---

## 4. Normative Recommendations

Standardization bodies and the European AI Office should codify three requirements under Articles 51 and 56:

1. **Mandatory White-Box Access / Escrow:** High-risk or systemic-risk GPAI models must provide accredited auditors and deployers with white-box inspection interfaces for logits, activations, and quantization manifests.
2. **Rejection of Output-Only Attestation:** Black-box Monte Carlo and embedding similarity metrics must be deemed legally insufficient as standalone proof of Article 15 and 55 compliance.
3. **Cryptographic Weight Provenance:** Enforce cryptographic hashing (SHA-256 / BLAKE3) to bind audited checkpoints directly to live API endpoints, preventing unannounced model substitutions.

---

## References

* **Aitchison, J.** (1982). The statistical analysis of compositional data. *Journal of the Royal Statistical Society: Series B (Methodological)*, 44(2), 139–160.
* **European Union.** (2024). Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act), Articles 13, 15, 51, 53, 55, and 56. *Official Journal of the European Union*, L 2024/1689.
* **Goldshmidt, R., & Horovicz, M.** (2024). *TokenSHAP: Interpreting Large Language Models with Monte Carlo Shapley Value Estimation* (arXiv:2407.10114).
