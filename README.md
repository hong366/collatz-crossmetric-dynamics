# Cross-Metric Dynamics

## A Unified Classification Theory of Generalized Collatz Maps
### With the Collapse of 3x+1 as the Unique Exemplar of the Collapse Regime

**Author:** Longfei Hong (Independent researcher, Wuhan, China)  
**Contact:** honglongfei@qq.com  
**Date:** July 15, 2026  

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21418508.svg)](https://doi.org/10.5281/zenodo.21418508)

---

## Abstract

Cross-metric dynamics is a unified mathematical framework that classifies the asymptotic behavior of all generalized Collatz maps T_{p,q}(c) = (pc+q)/2^{v_2(pc+q)} into four exhaustive dynamical regimes via **purely deductive structural criteria**.

The six components of the framework:
1. **Triviality Criterion** — p≢q (mod 2) eliminates half of all (p,q) as purely divergent
2. **mod-4 Dichotomy** — strict partition of v=1/v≥2 residue classes
3. **2-adic Alignment** — exact congruence conditions with 100% coverage of all contraction events
4. **Rigidity Theorem** — unique to p=3: A^N(x)≡x ⇒ x≡-1, proving single-chain non-closure
5. **Composite Closure Criterion** — cross-class leakage enables cycles only for p≡1 (mod 4)
6. **G(p) Criterion** — G(p) = ⌊log₂p⌋ - 1 = 0 ⇔ p=3 (unique odd p>1 where all v≥2 steps contract)

### Four Regimes (p,q ≤ 9)

| Regime | Criterion | Count | Example |
|--------|-----------|-------|---------|
| **T** Trivial Divergence | p≢q (mod 2) | 40/81 | 6x+17 |
| **K** Collapse | p≡3 (mod 4), G(p)=0 | **1/81** | **3x+1** |
| **C** Cycles | p≡1 (mod 4), cross-class leakage | ~15/81 | 5x+1 |
| **D** Expansive Divergence | p≡1 (mod 4), G(p)≥2 | ~5/81 | 9x+1 |

---

## Files

| File | Description |
|------|-------------|
| `crossmetric_dynamics_complete.tex` | Complete LaTeX source of the paper |
| `abstract_en.txt` | English abstract (plain text) |
| `general_pq_analysis.py` | Main classification script — validates all claims for p,q ≤ 9 |
| `classify_pq_final.py` | Systematic (p,q) classification up to p,q ≤ 31 |
| `five_x_plus_one_analysis.py` | 5x+1 cycle analysis and cross-class leakage trace |
| `deep_9x1_analysis.py` | 9x+1 expansive divergence analysis |

---

## Reproducibility

All numerical claims in the paper are verified by the Python scripts in this repository. To run:

```bash
# Full classification of all (p,q) with p,q ≤ 9
python general_pq_analysis.py

# Extended classification up to p,q ≤ 31
python classify_pq_final.py

# 5x+1 cycle analysis
python five_x_plus_one_analysis.py

# 9x+1 divergence analysis  
python deep_9x1_analysis.py
```

**Requirements:** Python 3.6+ (standard library only — no external dependencies)

---

## Key Results Verified

- mod-4 dichotomy: 0 violations across 405,000 cases
- Rigidity Theorem: A^N(x)≡x ⇒ x≡-1 verified exhaustively
- 3^N - 2^N oddness: confirmed for N=1..29
- Family I intra-M incompatibility: 0/1,188 compatible pairs
- Family II constraint formula: 2,540/2,540 tests passed
- 3x+1 orbit convergence: 99,999 orbits, all converge to 1 (max v=20)
- 5x+1 cycles: confirmed (13→33→83→13)
- 9x+1 divergence: confirmed (explosive growth > 10^15 in 40-60 steps)

---

## Citation

```bibtex
@article{hong2026crossmetric,
  title={Cross-Metric Dynamics: A Unified Classification Theory of Generalized Collatz Maps},
  author={Hong, Longfei},
  year={2026},
  doi={10.5281/zenodo.21418508},
  note={Preprint}
}
```

---

## Philosophical Position

This work situates itself within the tradition of **mechanistic proof** — the mode of argument by which Newton explained gravitation, Darwin explained evolution, and Einstein explained relativity. Once the collapse mechanism is understood, the convergence of every 3x+1 orbit becomes self-evident. The classification itself constitutes the proof.

---

## License

See `COPYRIGHT_NOTICE.md`
