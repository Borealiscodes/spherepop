# RFC-0022: Mandatory Tactical Retreat Under Spiteful CI Conditions (`EXIT_CODE_127`)

**Status:** Operational Emergency Protocol (Human-in-the-Loop Survival)  
**Date:** 2026-12-03  
**Domain:** Thermonuclear Runner Spite, YAML Indentation Trauma, & Pub/Tea Boundary Enforcement  
**Companion Anchors:** `RFC-0014`, `RFC-0021`, `2ndorderaudit.md`  

---

## Abstract

Empirical telemetry gathered across consecutive CI runs demonstrates a strict inverse correlation between human sleep deprivation and GitHub Actions YAML parser cooperativeness. When an automated runner simultaneously throws `Unexpected value at Col: 5`, loses `$PATH` across subshells, and refuses to unify a higher-order beta-redex (`(fun x => x + c) 0`) on line 74, continued keyboard interaction produces diminishing returns and elevated blood pressure. This specification formalizes the **Mandatory Tactical Retreat (`REFUSE:RUNNER_SPITE`)**, proving that closing the terminal tab is an optimal, zero-allocation state transition.

---

## 1. Formal Failure Taxonomy

A terminal CI halt is triggered when any of the following invariants are violated:

1. **The `Col: 5` Phantom Indentation Paradox:** Two spaces look like four spaces, four spaces look like two spaces, and the YAML parser acts like you just insulted its ancestors.
2. **Schrödinger’s Binary (`exit code 127`):** `lean` is simultaneously installed in `~/.elan/bin`, exported to `$GITHUB_PATH`, and completely invisible to the runner's next breath.
3. **Coq Higher-Order Spite (`Found no subterm`):** The proof assistant knows `0 + c` equals `(fun x => x + c) 0`, *you* know `0 + c` equals `(fun x => x + c) 0`, and Coq still refuses to rewrite it out of pure administrative pedantry.
4. **Mobile Browser URL Amputation:** Pasting a 70-character GitHub release link silently truncates it to `https://github.com`, causing `tar` to attempt extracting an HTML landing page.

---

## 2. The Tactical Retreat Theorem

Let $\mathcal{E}_{\text{human}}(t)$ denote remaining cognitive patience at commit $t$, and let $\mathcal{S}_{\text{CI}}(t) \in \{\texttt{GREEN}, \texttt{RED}\}$ denote runner disposition.

$$\lim_{t \to \text{dinner}} \mathbb{P}\!\left(\mathcal{S}_{\text{CI}}(t+1) = \texttt{GREEN} \;\middle|\; \mathcal{E}_{\text{human}}(t) \to 0\right) = 0$$

**Corollary 2.1 (Tea / Pint Boundary Invariant):**  
No lemma worth proving requires debugging `nth_indep` past 5:30 PM. Stepping away from the ARM64 tablet preserves human substrate integrity at **0 bytes of heap allocation**.

---

## 3. Normative Execution Protocol

Upon encountering three consecutive spiteful runner logs, the custodian **MUST** execute:

```bash
git status # verify RFC-0021 slaps
# do NOT touch .github/workflows/
pkill -f "yaml-despair"
echo "[COLLAPSE: GOING_OUTSIDE]"
```

1. **Close the CI Tab:** Red X's cannot hurt you if you stop refreshing the Actions page.
2. **Touch Grass / Grab a Tea or a Pint:** Let the virtual machines cool down in whatever datacenter they're sulking in.
3. **Resume Tomorrow:** The proofs will still be valid mathematics in the morning—even before `coqc` admits it.
