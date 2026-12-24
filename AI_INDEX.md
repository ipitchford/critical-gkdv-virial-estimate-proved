# Guide to the verification package

This package proves, by ball-arithmetic certificates and written proofs, the virial estimate of
Martel and Merle for the critical generalized KdV equation (J. Math. Pures Appl. 79 (2000),
Proposition 4), its two numerically checked sign conditions (177) and (178), and the penalised
form stated by Martel, Merle and Raphaël (Acta Math. 212 (2014), Lemma A.2).
[The paper](paper/gkdv-virial.pdf) states the result (Theorem 1, parts (i)–(iv)), lists the
published proofs that use it (Section 3), and gives the complete proofs (Section 5) and the
computation (Section 6). [PROOFS.md](PROOFS.md) gives the same proofs in plain text, with the
constants the code uses; [REPORT.md](REPORT.md) lists every certified enclosure, the controls,
the cross-checks and the limits of the claims; [DOWNSTREAM.md](DOWNSTREAM.md) gives, for each
published result, the chain of its proof with page references; and
[PRIOR_ART_SEARCH.md](PRIOR_ART_SEARCH.md) records the literature search.

Version 0.1.0-candidate, doi:[10.5281/zenodo.25586175](https://doi.org/10.5281/zenodo.25586175) (all versions: doi:[10.5281/zenodo.25586174](https://doi.org/10.5281/zenodo.25586174)); repository https://github.com/ipitchford/critical-gkdv-virial-estimate-proved; author: Anonymous (Evidence Press); unrefereed.

Notation: Q = 3^{1/4} sech^{1/2}(2y), L = −∂² + 1 − 5Q⁴, H = −3∂² + 1 − 5Q⁴ + 20yQ'Q³,
H_MM(w, w) = −((Lw)_y, yw) = ½(Hw, w), and B = (5/4)(H − L/5) = −(7/2)∂² + 1 − 15(1 − T²)(1 + 5yT)
with T = tanh 2y, so that H_MM − (1/10)L = (2/5)B.

## Claims and where each is checked

All reference outputs are in [cert/expected/](cert/expected/). A run fails, with a nonzero exit
status, unless every condition it checks is certified. In the JSON files an enclosure is written
as an arb ball "[c +/- r]".

| Claim | Output file and keys |
|---|---|
| (i) H has exactly one negative eigenvalue in each parity sector and 0 is not an eigenvalue | [gkdv_full.json](cert/expected/gkdv_full.json): `claim_i.even.count_at_0`, `claim_i.odd.count_at_0` (both 1); `claim_i.*.scalar_at_0` (the Weinstein scalars (H⁻¹f, f)) |
| (i) the eigenvalue brackets (−10.620154697334, −10.620154697314) and (−0.886516784252, −0.886516784232) | `gkdv_full.json`: `claim_i.even.eigenvalue_enclosure`, `claim_i.odd.eigenvalue_enclosure` (exact rational end points) |
| (ii) (Hv, v) ≥ (17/100)‖v‖² on {Q, yΛQ}^⊥ | `gkdv_full.json`: `claim_ii.even.F` and `claim_ii.odd.F` (both < 0), `claim_ii.*.count` (1), `claim_ii.*.tail`, `claim_ii.*.Zbar`, `claim_ii.*.c` (the shooting constant c*), `claim_ii.*.zero_intervals` (certified brackets of the zeros of the shooting solution, as exact decimal strings rounded outward) |
| (ii) best constant in [0.1737822113, 0.1737822114) | `gkdv_full.json`: `sharp.a`, `sharp.b`, `sharp.F_odd_a` (< 0), `sharp.F_odd_b` (> 0), `sharp.F_even_b` (< 0) |
| sup(1 − V) ∈ [17.603459963, 17.603460064], so V ≥ −33207/2000 | `gkdv_full.json`: `potential.sup_lower`, `potential.sup_upper` (exact decimal strings, rounded outward from the certified enclosure and checked against it), `potential.Wbar` |
| Integrals of Q, yΛQ and yQ (paper, Lemma 9) | `gkdv_full.json`: `integrals_whole_line.*` (`ff` = ‖f‖², `dd` = ‖f'‖², `HH` = ‖Hf‖², `fH` = (Hf, f)) |
| (iii) H¹ form with μ₁ = 1020/39547, and MMR's Lemma A.2 with μ = 29/2000 | `gkdv_full.json`: `claim_iii.mu1`, `claim_iii.m`, `claim_iii.mu2`, `claim_iii.K1`, `claim_iii.K2` (with `PH` = ‖P^⊥Hf_i‖², `h1` = \|f_i\|²_{H¹}, `M`, `eps`, `theta`, `mu`, and `mu_decimal`, the exact decimal 0.0145) |
| (iv)(a) MM2000 Proposition 4 as printed | [mm2000_prop4.json](cert/expected/mm2000_prop4.json): `prop4.even.F` = (B⁻¹Q, Q) and `prop4.odd.F` = (B⁻¹yΛQ, yΛQ) (both < 0), `prop4.*.count` (1), `prop4.*.verdict` = `pos` |
| (iv)(b) MM2000 (176)–(178) | `mm2000_prop4.json`: `mm2000_checks.Htilde_Q3_Q3`, `mm2000_checks.Q3_Q`, `mm2000_checks.lhs_177`, `mm2000_checks.phi1_Q`, `mm2000_checks.phi2_yLQ` |
| (iv)(c) the two negative eigenvalues of L̃₁ = (2/5)B | `mm2000_prop4.json`: `eigenvalues_B.even`, `eigenvalues_B.odd` (exact decimal end points for B; multiply by 2/5 for L̃₁) |
| (iv)(d) 0.1664369768 ≤ κ* < 0.1664369769 | `mm2000_prop4.json`: `kappa_bracket.lo`, `kappa_bracket.hi`, `kappa_bracket.at_lo.*.F` (both < 0, verdict `pos`), `kappa_bracket.at_hi.odd.F` (> 0, verdict `neg`), `kappa_bracket.L_odd_count_at_1e_6` (1) |
| Exact identities L₁ = H/2, L̃₁ = L₁ − L/10, B = (5/2)L̃₁ = (H − L/5)/(1 − 1/5) | [prop4_full.out](cert/expected/prop4_full.out): the four `PASS identity (exact)` lines |
| Positive controls: ‖Q‖² = √3π/2, ‖Q'‖² = ‖Q‖²/2, (HQ, Q) = −10‖Q‖²; closed-form series of T and Q; eigenvalues −8 and 0 of L; (L⁻¹Q, Q) = 0 and g(0) = −3^{1/4}/4; (Q³, Q) = 3, H̃(Q³, Q³) = −12π√3/5 and −45/(12π√3) | [cert_full.out](cert/expected/cert_full.out) and `prop4_full.out`: the `PASS control` lines |
| Negative control (a): μ₀ = 1/5 is rejected | [gkdv_p5_mu1_5.json](cert/expected/gkdv_p5_mu1_5.json): `claim_ii.odd.F` (> 0), `fails`; [ctl_mu0_1_5.out](cert/expected/ctl_mu0_1_5.out) |
| Negative control (b): dropping either constraint is rejected | [gkdv_p5_mu17_100_dropQ.json](cert/expected/gkdv_p5_mu17_100_dropQ.json) and [gkdv_p5_mu17_100_dropyLQ.json](cert/expected/gkdv_p5_mu17_100_dropyLQ.json): `claim_ii.*.negative_direction_ratio`, `fails`; [ctl_drop_Q.out](cert/expected/ctl_drop_Q.out), [ctl_drop_yLQ.out](cert/expected/ctl_drop_yLQ.out) |
| Negative control (c): the p = 15/2 analogue is rejected | [gkdv_p15_2_mu0.json](cert/expected/gkdv_p15_2_mu0.json): `claim_ii.even.F`, `claim_ii.odd.F` (both > 0), `fails`; [ctl_p15_2.out](cert/expected/ctl_p15_2.out) |
| Negative control (d): κ = 1/5 in place of 1/10 is rejected | [mm2000_c2_5.json](cert/expected/mm2000_c2_5.json): `check.odd.F` (> 0, verdict `neg`), `check.even.F` (< 0), `fails`; [ctl_prop4_c2_5.out](cert/expected/ctl_prop4_c2_5.out) |
| Floating-point agreement for H (not part of the proof) | [crosscheck.out](cert/expected/crosscheck.out) |
| Floating-point agreement for B and κ* (not part of the proof) | [crosscheck_prop4.out](cert/expected/crosscheck_prop4.out) |

The analytic steps that turn these numbers into the theorem are in PROOFS.md and in Section 5 of
the paper: the parity reduction and essential spectrum (Lemma 1), the tail bounds (Lemma 2),
the counting lemma (Lemma 3), Weinstein's criterion (Lemma 4), the scalar and its tail
(Lemmas 5–6), the validated integration and zero counting (Lemma 7), the potential bound
(Lemma 8), the explicit integrals (Lemma 9), the interpolation and projection for claim (iii),
and, for claim (iv), the operator identities, the tail bound for B_c and the sharp-constant
argument (PROOFS.md §13). The published results that use the estimate are stated in
DOWNSTREAM.md (items C1–C10, R1–R5 and N1–N4) exactly as far as they follow; the other steps of
those papers were not re-checked.

## Files

- [cert/model.py](cert/model.py): the exact model: Q and T = tanh 2y as closed-form series in
  e^{−4y}, the potentials of H and L as polynomials in (y, T, Q) with rational coefficients, the
  tail bounds, and the general-p analogue used by control (c).
- [cert/vode1d.py](cert/vode1d.py): validated Taylor integrator (a priori enclosures, Lagrange
  remainder, guard against truncated series); the certificates call it with Taylor order 26 at
  128 bits.
- [cert/gkdv_cert.py](cert/gkdv_cert.py): certificate for claims (i)–(iii), the sharp bracket and
  the positive controls; `--mu0`, `--drop Q|yLQ` and `--p` select the negative controls.
- [cert/mm2000_prop4.py](cert/mm2000_prop4.py): certificate for claim (iv); it adds the operator
  B_c to the model and reuses the integration and scalar routines of `gkdv_cert.py`; `--c 2/5` is
  the negative control κ = 1/5.
- [cert/crosscheck.py](cert/crosscheck.py), [cert/crosscheck_prop4.py](cert/crosscheck_prop4.py):
  independent floating-point cross-checks (Fourier collocation on the whole line, NumPy and
  SciPy); they read `out/gkdv_full.json` and `out/mm2000_prop4.json`.
- [cert/run_all.sh](cert/run_all.sh): the nine runs in place, one at a time, each compared with
  `cert/expected/` byte for byte; nonzero exit on any difference.
- [cert/expected/](cert/expected/): reference standard outputs (`*.out`) and JSON outputs.
- [verify.sh](verify.sh), [verify_runs.txt](verify_runs.txt) (the runs, their expected exit
  status and modes), [verify_compare.py](verify_compare.py) (comparison rules).
- [paper/gkdv-virial.tex](paper/gkdv-virial.tex), [paper/refs.bib](paper/refs.bib),
  [paper/gkdv-virial.pdf](paper/gkdv-virial.pdf).
- [ENVIRONMENT.md](ENVIRONMENT.md): versions, machine, timings, other platforms.
- [README.md](README.md): summary, replay and comparison policy, licences.
- [CLAIM_BINDING.md](CLAIM_BINDING.md): each claim of the paper with the evidence in this package that supports it.
- [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md): the release replay of the frozen package and the exact differences of the released files.
- [RESEARCH_GATES.json](RESEARCH_GATES.json): dated prior-art searches, sources read, limitations and the review record.
- [CITATION.cff](CITATION.cff), [.zenodo.json](.zenodo.json): citation and archive metadata; [.github/workflows/verify.yml](.github/workflows/verify.yml): research CI (`./verify.sh quick` on Linux).
- [SHA256SUMS](SHA256SUMS): checksums of every other file.

## Replay

```
PYTHON=/path/to/python ./verify.sh quick         # all nine runs, about 15 s on the reference machine
PYTHON=/path/to/python ./verify.sh full          # the same nine runs
cd cert && PYTHON=/path/to/python ./run_all.sh   # in place, byte-exact against cert/expected/ (reference platform)
```

`verify.sh` exits 0 when every run matches the reference outputs, 1 on any mismatch and 2 on a
setup error. It runs each script as `python -I -O`, so no check can rely on `assert`, and it
refuses any script that contains an `assert` statement.
