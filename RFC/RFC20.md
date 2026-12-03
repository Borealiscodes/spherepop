# RFC-0020: Modal Truth Lattices as Post-Hoc Interpretability Projections

**Status:** Request for Comments (Standards & Interpretability Architecture)  
**Date:** 2026-12-03  
**Domain:** Algebraic Logic, Mechanistic Interpretability, Compositional Information Geometry  

## Abstract

In mechanistic interpretability, researchers project modal truth lattices $(L, \le, \land, \lor, \Box, \Diamond)$ onto transformer residual streams to classify activations across epistemic states (e.g., necessity, possibility, falsehood) (Burns et al., 2023; Marks & Tegmark, 2024). This RFC formalizes these structures, distinguishing diagnostic utility from the fallacy of attributing native logical structure to neural weights, and compares lattice probing with the compositional geometry of **RFC-0014**. Because transformer forward passes rely on non-monotonic transformations and Softmax normalization over continuous Euclidean space ($\mathbb{R}^D$), linear projections onto discrete lattices fail to preserve homomorphisms across layers. While useful for visualizing Reinforcement Learning from Human Feedback (RLHF) refusal clustering, modal lattices remain post-hoc interpretability tools rather than architectural invariants. True evidentiary integrity requires the white-box substrate verification defined in **RFC-0014**.

## 1. Mathematical Foundations
Modal truth lattices combine bounded lattices with Kripke-inspired modal operators (Birkhoff, 1967; Belnap, 1977). In interpretability frameworks, researchers use linear probes or sparse autoencoders to map residual stream activations $h_l \in \mathbb{R}^D$ to discrete truth-state centroids (Burns et al., 2023; Marks & Tegmark, 2024).

## 2. Structural Limitations
Treating these projections as native logic fails for three reasons:
* **Breakdown of Homomorphism:** Non-linear activations, layer normalization, and superposition (Elhage et al., 2022) prevent layer transitions from preserving lattice meets and joins.
* **Unembedding & Softmax Collapse:** The unembedding matrix and Softmax operations project continuous space onto a probability simplex $\Delta^{V-1}$, erasing tail geometry and allowing mid-layer uncertainty to turn into unhedged confabulations (**RFC-0014 (§2.1)**).
* **RLHF Confounding:** Probes often measure alignment-induced behavioral hedging rather than objective truth across Kripke worlds.

## 3. Diagnostic Uses
Despite these limits, modal truth lattices assist with:
1. **Mapping RLHF Refusal:** Identifying where post-training alignment overrides pre-training factual recall.
2. **Detecting Sycophantic Shifting:** Tracking how prompt polarity alters activation vectors without new evidence (`Witness-Substrate-Lab` `exp02`).
3. **Rapid Hypothesis Generation:** Flagging candidate layers with epistemic drift prior to geometric audits.

## 4. Comparative Architecture

| Analytical Dimension | Modal Truth Lattice Probing | RFC-0014 White-Box Auditing |
| :--- | :--- | :--- |
| **Mathematical Substrate** | Discrete partially ordered set $(L, \le, \land, \lor)$ projected onto $\mathbb{R}^D$ via linear probes | Pre-softmax Aitchison $\text{clr}$ simplex geometry ($\mathbb{H} \subset \mathbb{R}^V$), cellular sheaf coboundaries ($\delta^0 s$), and $SO(k)$ depth holonomy (Aitchison, 1982) |
| **Relationship to Weights & Sensitivity** | Extrinsic, post-hoc overlay prone to averaging token drift; cannot verify global consistency across attention heads | Intrinsic substrate measurement; isolates exact pre-softmax token shifts and detects mid-pass anomalies via sheaf coboundary verification ($\|\delta^0 s\|_2 > 0$) |
| **Enforcement & Safeguards** | Observational only; unable to prevent next-token hallucination or rate-distortion compression | Paired with deterministic external gates (e.g., `[UNESTABLISHED]` halts, ISO-8601 canonical timelines, and SHA-256 weight escrows) |

## 5. Conclusion
Modal truth lattices operate as external cartographic overlays rather than native logical invariants. High-stakes documentation and verification require combining these probes with the white-box compositional framework of **RFC-0014** and `Witness-Substrate-Lab`. Full reference details and academic citations are available in the primary source document.

## References (APA 7th Edition)

Aitchison, J. (1982). The statistical analysis of compositional data. *Journal of the Royal Statistical Society: Series B (Methodological)*, 44(2), 139–160. https://doi.org

Belnap, N. D. (1977). A useful four-valued logic. In J. M. Dunn & G. Epstein (Eds.), *Modern uses of multiple-valued logic* (pp. 5–37). D. Reidel Publishing Company. https://doi.org

Birkhoff, G. (1967). *Lattice theory* (3rd ed.). American Mathematical Society.

Borealiscodes. (2026a). *RFC-0014: Epistemic asymmetry between black-box output proxies and white-box mechanistic auditing under Regulation (EU) 2024/1689 (EU AI Act)* [Standards specification]. GitHub. https://github.com

Borealiscodes. (2026b). *Witness-Substrate-Lab* [Computer software]. GitHub. https://github.com

Burns, C., Ye, H., Klein, D., & Steinhardt, J. (2023). Discovering latent knowledge in language models without supervision. In *Proceedings of the Eleventh International Conference on Learning Representations (ICLR 2023)*. https://arxiv.org

Elhage, N., Hume, T., Olsson, C., Schiefer, N., Henighan, T., Kravec, S., Hatfield-Dodds, Z., Lasenby, R., Drain, D., Chen, C., Grosse, R., McCandlish, S., Kaplan, J., Amodei, D., Wattenberg, M., & Olah, C. (2022). Toy models of superposition. *Transformer Circuits Thread*. https://transformer-circuits.pub

Marks, S., & Tegmark, M. (2024). The geometry of truth: Emergent linear structure in large language model representations of true/false datasets. In *Proceedings of the First Conference on Language Modeling (COLM 2024)*. https://arxiv.org
