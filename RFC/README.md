# Spherepop RFC Series (`spherepop/RFC`)

**Epistemic & Governance Boundary:** Humans determine their own identity surfaces, architectural commitments, and public representations—not Large Language Models. All LLM-assisted scaffolding, diagnostic drafts, and RFC documents in this directory are **non-binding directional artifacts** (`Qualia-Zero` / Tier 1 speculative drafts) intended to sharpen structural clarity, accessibility, and falsifiability under human authorship.

---

## Core Findings Across the Series

1. **Black-Box Output Proxies Cannot Substitute for White-Box Auditing (`RFC-0014`):**
   * Top-$p$ / top-$k$ truncation, Softmax boundary squishing, and auxiliary embedding cosine similarity are non-injective projections that mask radial logit blowups ($\|z - \bar{z}\|_2$) and single-token statutory or regional date inversions (`04/11/2024` vs. `11/04/2024`).
   * Independent verification under **Regulation (EU) 2024/1689 (EU AI Act)** requires direct access to pre-softmax Aitchison centered log-ratios ($z - \bar{z}$), intermediate activations, and cryptographic weight manifests.
2. **Unexecuted Proof Scripts Carry Zero Epistemic Weight (`RFC-0015`):**
   * Candidate proofs emitted by probabilistic models are merely syntactic approximations until discharged by a deterministic kernel (`lean`, `coqc`, `isabelle build`, or `GNATprove`).
   * No single language covers every verification layer: dependent type theories (`Lean 4`, `Coq`, `Isabelle/HOL`) handle abstract sheaf/manifold topology, `Ada/SPARK` eliminates specification-to-binary drift on bounded gates, `Julia` executes zero-allocation Riemannian numerics, and zero-crate `Rust` enforces lightweight ARM64 edge containment.
3. **Reversible Exploration Must Be Separated from Irreversible Witness Ledgers (`RFC-0016`):**
   * Creative prototyping, counterfactual branching, and transient neural activation shifts (**State**) belong inside reversible Tier 1 speculative scratchpads ($\mathcal{M}_{\text{spec}}$), never inside append-only Tier 2 witness ledgers ($\mathcal{H}_{\text{wit}}$).
   * Transient conversational steering does not alter persistent model weights (**Trait**) or confer moral/legal authorship (`#Commit = #ValidWitness`).
4. **Expressive Clarity Is an Accessibility Requirement (Self-Audit & `2ndorderaudit`):**
   * Plain-English entry points, accurate flagship indexing (`epistemic-substrate-lab`), and transparent error correction (including catching LLM context bleed in second-order audits) make complex formal systems navigable for human readers without compromising rigor.

---

## Directory Index (`spherepop/RFC/`)

| Artifact | Type / Runtime | Role in the Series |
| :--- | :--- | :--- |
| **`RFC14.md`** | Specification (Markdown) | Mathematical bounds of Monte Carlo sampling & embedding proxies vs. white-box auditing under the EU AI Act. |
| **`Python-companion.py`** | Executable Simulation (Python stdlib) | Zero-dependency demonstration of top-$p$ truncation blindness, tail CLR underflow, and embedding cosine collapse. |
| **`RFC0014NonInjectivity.lean`** | Formal Proof (Lean 4) | Zero-`sorry` proof of uniform shift invariance and serving-layer truncation non-injectivity. |
| **`RFC0014NonInjectivity.v`** | Formal Proof (Coq) | Zero-`Admitted` Coq counterpart verifying shift invariance and black-box collision existence. |
| **`RFC0014NonInjectivity.thy`** | Formal Proof (Isabelle/HOL) | Zero-`sorry` Isabelle/HOL formalization completing the three-prover verification triad. |
| **`RFC-015.md`** | Specification (Markdown) | Epistemic boundary of unexecuted proof scripts, polyglot runtime trade-offs (SPARK/Julia/Rust/Python), and capsule limits. |
| **`RFC-016.md`** | Specification (Markdown) | Formal membrane separating reversible speculative scratchpads from irreversible witness ledgers and neural state vs. trait. |
| **`AUDIT_8B_ECOSYSTEM_BOUNDARY_CRITIQUE.md`** | External Audit (Markdown) | Surface-level architectural and ontological boundary review of the `8b-is` repository ecosystem. |
| **`AUDIT_BOREALISCODES_IDENTITY_SURFACE.md`** | Self-Audit (Markdown) | Surface-level diagnostic of `github.com/Borealiscodes` visibility gaps and flagship indexing. |
| **`2ndorderaudit.md`** | Meta-Audit Erratum (Markdown) | Second-order correction catching LLM context bleed regarding `epistemic-substrate-lab` on the profile surface. |

---

## Provenance & Authorship Notice

* **Human Maintainer & Author:** Borealis S. Hedling (`ORCID: 0009-0004-7968-5707`)
* **Epistemic Status:** Non-binding architectural drafts and executable verification companions; formal proof files (`RFC0014NonInjectivity.*`) require local or CI kernel execution to transition from candidate syntax to verified witness.
