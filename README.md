# A computer-assisted proof of the Martel–Merle virial estimate for the critical generalized KdV equation

Release name: `critical-gkdv-virial-estimate-proved`

For the critical generalized Korteweg–de Vries equation ∂ₜu + ∂ₓ(∂ₓ²u + u⁵) = 0, Martel and Merle
(J. Math. Pures Appl. 79 (2000) 339–425, Proposition 4) stated a virial estimate: the quadratic
form −((Lw)_y, yw) is at least (1/10)(Lw, w) for every w ∈ H¹ orthogonal to the ground state Q and
to yΛQ. Their proof reduces the estimate to two sign conditions on scalar products, inequalities
(177) and (178), which were checked numerically. This package proves the estimate as printed,
with both inequalities, and the penalised form stated by Martel, Merle and Raphaël (Acta Math. 212
(2014) 59–140, Lemma A.2), by computer-assisted proofs in ball (midpoint–radius interval)
arithmetic, together with written proofs of every analytic step.

The published proofs of the stability of the blow-up profile (Martel and Merle, Ann. of Math. 155
(2002) 235–280), of the blow-up dynamics near the soliton (Martel, Merle and Raphaël, Acta Math.
2014) and of a continuum of blow-up rates (Martel and Pilod, arXiv:2601.20801), and of later
results on multi-bubble, finite-point and infinite-point blow-up and on the instability of the
soliton, use this inequality, which until now was supported only by numerical computation. For
these proofs the numerical step is replaced by a proof; their other steps are analytic and were
not re-checked.

## Results

Theorem numbers are those of the paper in `paper/`. Here Q = 3^{1/4} sech^{1/2}(2y),
L = −∂² + 1 − 5Q⁴, H = −3∂² + 1 − 5Q⁴ + 20yQ'Q³, and H_MM(w, w) = −((Lw)_y, yw) = ½(Hw, w).

- **MM2000, Proposition 4, as printed** (Theorem 1(iv)(a)). H_MM(w, w) ≥ (1/10)(Lw, w) for every
  w ∈ H¹ with (w, Q) = (w, yΛQ) = 0. The proof writes H_MM − L/10 = (2/5)B with
  B = −(7/2)∂² + 1 − 15(1 − T²)(1 + 5yT), T = tanh 2y, certifies one negative eigenvalue of B in
  each parity sector, and certifies (B⁻¹Q, Q) ∈ [−0.194228506864092 ± 2.5e−16] < 0 and
  (B⁻¹yΛQ, yΛQ) ∈ [−0.101749039392822 ± 7.3e−16] < 0. It does not use Lemmas 23–25 of MM2000.
- **MM2000's numerical inequalities** (Theorem 1(iv)(b)). With H̃ = H_MM − (1/10)(L·,·),
  φ₁ = L̃₁⁻¹Q and φ₂ = L̃₁⁻¹(yΛQ):
  (176) H̃(Q³, Q³) ∈ [−13.0593554224864 ± 3.2e−14] < 0;
  (177) (Q³, Q)²/H̃(Q³, Q³) ∈ [−0.689161119277240 ± 6.2e−17] < (φ₁, Q) ∈ [−0.485571267160231 ± 3.9e−16] < 0;
  (178) (φ₂, yΛQ) ∈ [−0.25437259848206 ± 5.1e−15] < 0.
- **Index of L̃₁** (Theorem 1(iv)(c)). σ_ess(L̃₁) = [2/5, ∞); exactly two negative eigenvalues, an
  even one in (−4.6344179980064, −4.6344179979984) and an odd one in (−0.46660148093,
  −0.466601480922); 0 is not an eigenvalue.
- **The sharp constant** (Theorem 1(iv)(d)). The best constant κ* in place of 1/10 satisfies
  0.1664369768 ≤ κ* < 0.1664369769.
- **MMR's Lemma A.2, as printed** (Theorem 1(iii)). (Hv, v) ≥ μ|v|²_{H¹} − μ⁻¹(v, yΛQ)² − μ⁻¹(v, Q)²
  for every v ∈ H¹, with μ = 29/2000; and (Hv, v) ≥ (1020/39547)|v|²_{H¹} for v ⊥ Q, yΛQ. In the
  normalisation of Martel–Merle (Ann. of Math. 2002) the latter is the coercivity of H_MM in H¹
  with δ₁ = 510/39547.
- **Coercivity in L²** (Theorem 1(ii)). (Hv, v) ≥ (17/100)‖v‖² for v ⊥ Q, yΛQ; the best constant
  lies in [0.1737822113, 0.1737822114). Hence H_MM(w, w) ≥ (17/200)‖w‖², an explicit value of the
  constant ρ in the remark after MM2000's Proposition 4.
- **Spectrum of H** (Theorem 1(i)). σ_ess(H) = [1, ∞); exactly two negative eigenvalues, an even one
  in (−10.620154697334, −10.620154697314) and an odd one in (−0.886516784252, −0.886516784232);
  0 is not an eigenvalue.
- **Misprint noted** (does not affect Proposition 4). MM2000 p. 374 prints = −(L₁w, w) at the end of
  the display in Lemma 12; the proof on p. 375 and Appendix C use +(L₁w, w), which is what the
  preceding expression gives.

**Published results** (paper, Section 3; `DOWNSTREAM.md` gives the chain of each proof with page
references; the labels are those of both files).

The numerical step of the published proof is replaced by a proof for:

- C1. Martel–Merle (Ann. of Math. 155 (2002)), Theorems 1–2: stability of the blow-up profile and
  a lower bound on the blow-up rate;
- C2. Martel–Merle–Raphaël (Acta Math. 212 (2014)), Theorems 1.1–1.2: blow-up dynamics near the
  soliton;
- C3. Martel–Pilod (arXiv:2601.20801), Theorem 1.1: a continuum of blow-up rates;
- C4. Martel–Merle–Raphaël (Ann. Sc. Norm. Super. Pisa Cl. Sci. 2015), Theorem 1.1: exotic
  blow-up regimes;
- C5. Martel–Pilod (Ann. Sc. Norm. Super. Pisa Cl. Sci. 2024), Theorem 1: finite-point blow-up;
- C6. Combet–Martel (SIAM J. Math. Anal. 50 (2018)), Theorem 1.1: multi-bubble solutions (the
  use of constants of the minimal-mass profile from other papers was not traced);
- C7. Dodson–Gavrus (Discrete Contin. Dyn. Syst. 42 (2022)), Theorems 1.5 and 1.7: instability of
  the soliton;
- C8. Manatova (Trans. Amer. Math. Soc. 2026), Theorem I.1: infinite-point blow-up;
- C9. Martel–Pilod (Comm. Math. Phys. 378 (2020)), Theorem 1.1: flattening solitary waves;
- C10. Manatova (arXiv:2608.06585, a preprint), Theorem I.1: slowly travelling infinite-point
  blow-up.

The package supplies the input, but one routine step is written out neither in the paper
concerned nor here, for:

- R1. Martel–Merle–Nakanishi–Raphaël (Comm. Math. Phys. 342 (2016)), Theorem 1.5: a localisation;
- R2. Lan (Comm. Math. Phys. 345 (2016)), Theorem 1.1: a perturbation from p = 5 to p near 5;
- R3. Lan (Anal. PDE 12 (2019)), Theorems 1.3–1.4: orthogonality to the perturbed ground state
  Q_ω instead of Q;
- R4. Lan (Rev. Mat. Iberoam. 36 (2020)), Theorem 1.8: the step of R3;
- R5. Lan (Nonlinearity 30 (2017)), Theorem 1.5: the step of R2.

Not listed, not claimed or not checked:

- N1. Theorems 1–3 of MM2000: Theorem 1(iv) also completes their 2000 proof, but they are not
  listed because Martel and Merle (Math. Ann. 341 (2008)) report a later proof of the linear
  Liouville property by Martel (SIAM J. Math. Anal. 38 (2006)), whose full text was not consulted;
- N2. Theorems 1.3–1.4 of Martel–Merle–Raphaël (J. Eur. Math. Soc. 17 (2015)), which also import
  results from Martel–Merle (Duke Math. J. 115 (2002));
- N3. Martel–Merle (J. Amer. Math. Soc. 15 (2002)) and the Duke paper, whose full texts were not
  consulted;
- N4. Theorems 1.2–1.3 of Combet–Martel (Bull. Sci. Math. 141 (2017)), which use the penalised
  form but, as stated, also rest on the uniqueness result of N2.

Not claimed: a re-check of the other steps of the cited papers; the routine steps named in R1–R5;
the use of the profile constants in C6; the results N1–N4 as consequences; that the estimate could
not be obtained in another way; a formal verification in a proof assistant.

## Checking the results

Requirements: bash, Python 3.9 or later with python-flint 0.9.0, and NumPy and SciPy for the two
floating-point cross-checks. The reference versions are listed in `ENVIRONMENT.md`.

```
PYTHON=/path/to/python ./verify.sh quick    # all nine runs: about 15 s on the reference machine
PYTHON=/path/to/python ./verify.sh full     # the same nine runs (the suite is short, so the modes coincide)
```

`verify.sh` copies the scripts to a new work folder (`VERIFY_WORKDIR`, or a fresh temporary
folder), runs them single-threaded, at most two at a time, as `python -I -O` (so no check can
depend on `assert`; it refuses any script that contains an `assert` statement), and compares the
results with the reference outputs in `cert/expected/`. The comparison is semantic and never
weaker than the certificate itself (see `verify_compare.py`):

- exit statuses must match exactly (0 for the certificates and cross-checks, nonzero for the five
  negative controls), and the verdict lines (PASS, FAIL, RESULT) must be equal after every number
  is masked;
- two ball enclosures of the same quantity must intersect, and their centres must agree to
  max(1e−12, 1e−9·|c|);
- exact rationals, integers and exact decimal end points (such as the bracket ends of the
  eigenvalues and of κ*) must be equal;
- certified brackets of the zeros of the shooting solutions and of sup(1 − V), written as exact
  decimals rounded outward, must be intervals and must intersect the reference brackets, and the
  rigorous tail bounds must stay below declared bounds (1e−12 for the Weinstein tail terms, 1e−8
  for the shooting-constant tail);
- floating-point cross-check values must agree to a relative tolerance of 1e−6 with an absolute
  floor of 1e−8, and the round-off diagnostics printed after the word "diff" need only lie in
  [0, 1e−8]. A NaN never matches.

It exits 0 when every run matches, 1 on any mismatch and 2 on a setup error. Nothing in the
package is modified or deleted.

`cert/run_all.sh` re-runs the nine runs in place (it writes `cert/logs/` and `cert/out/`) and
requires each output to equal the file in `cert/expected/` byte for byte. That holds on the
reference platform; elsewhere the last digits of the floating-point cross-checks can differ (see
`ENVIRONMENT.md`), so `verify.sh` is the replay to use on other platforms.

## Contents

| Path | What it is |
|---|---|
| `paper/` | The paper: LaTeX source (bibliography embedded), `refs.bib`, and the PDF |
| `PROOFS.md` | Written proofs of every analytic step, in plain text, with the constants used by the code |
| `REPORT.md` | Results with enclosures, controls, cross-checks, the published results that use the estimate, and limitations |
| `DOWNSTREAM.md` | The published statements whose proofs use the estimate, with the chain of each proof and page references |
| `PRIOR_ART_SEARCH.md` | Record of the prior-art search: databases, queries, dates, counts and the works screened |
| `cert/` | Certificate code (python-flint arb): `gkdv_cert.py` (Theorem 1(i)–(iii)), `mm2000_prop4.py` (Theorem 1(iv)), `model.py` (the exact model), `vode1d.py` (validated Taylor integrator); the cross-checks `crosscheck.py` and `crosscheck_prop4.py`; `run_all.sh`; `cert/expected/` (reference outputs) |
| `verify.sh`, `verify_runs.txt`, `verify_compare.py` | Replay and comparison |
| `ENVIRONMENT.md` | Reference software versions, machine, timings and other platforms |
| `AI_INDEX.md` | File-by-file guide, the claims with their output keys, and the replay commands |
| `LICENSE-TEXT`, `LICENSE-CODE`, `licences/` | Licences |
| `CLAIM_BINDING.md` | Each claim of the paper with the evidence in this package that supports it (numbers of the final build) |
| `REPLAY_RECEIPT.md` | The release replay of the frozen package (`verify.sh full` on a fresh extraction) and how the released files differ from the replayed ones |
| `RESEARCH_GATES.json` | Dated prior-art searches, sources read, limitations and the review record, in machine-readable form |
| `CITATION.cff`, `.zenodo.json` | Citation and archive metadata |
| `.github/workflows/verify.yml` | Research CI: checks `SHA256SUMS` and runs `./verify.sh quick` on Linux |
| `SHA256SUMS` | SHA-256 checksums of every other file |

## Licences

The paper, the documentation and the reference outputs are dedicated to the public domain under
CC0-1.0 (`LICENSE-TEXT`). The code (the `.py` and `.sh` files in `cert/`, `verify.sh` and
`verify_compare.py`) is released under the MIT licence (`LICENSE-CODE`). The fonts embedded in the
PDF keep their own licences: Latin Modern under the GUST Font License and the AMS symbol fonts
under the SIL Open Font License 1.1 (`licences/`). Cited works keep their own rights.

## Citation

Anonymous (2026). *A computer-assisted proof of the Martel–Merle virial estimate for the critical
generalized KdV equation.* Version 0.1.0-candidate (unrefereed). Evidence Press, Zenodo.
doi:[10.5281/zenodo.25586175](https://doi.org/10.5281/zenodo.25586175) (all versions: doi:[10.5281/zenodo.25586174](https://doi.org/10.5281/zenodo.25586174)).
Verification package `critical-gkdv-virial-estimate-proved`: https://github.com/ipitchford/critical-gkdv-virial-estimate-proved.
