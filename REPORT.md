# Certified virial coercivity for critical gKdV (MMR Acta Lemma A.2 and MM2000 Prop. 4)

**Outcome: certified.**
- MMR Lemma A.2 is proved as written, with the explicit constant μ = 29/2000 = 0.0145
  (claims (i)–(iii)).
- MM2000 Proposition 4 is proved exactly as printed (claim (iv)). This includes the inequalities
  (177) and (178), which MM2000 checked in floating point. The sharp constant in place of
  MM2000's 1/10 lies in [0.1664369768, 0.1664369769).

The proof is computer-assisted:
- the analytic reductions are in `PROOFS.md`;
- every number they require is enclosed in ball arithmetic (python-flint/Arb, 128 bits);
- floating point only chooses step sizes, brackets and free parameters, which are then checked in
  balls.

The certificate replaces the floating-point step that FHRY and Holmer–Roudenko report in MM2000:
the sign of an inverse inner product. In MM2000 that step is inequalities (177) and (178)
(Lemmas 26 and 28). These are the only places where the paper says a check was done numerically.
Claim (iv) certifies both.

Operator: H = −3∂² + 1 − 5Q⁴ + 20yQ′Q³, with Q = 3^{1/4} sech^{1/2}(2y) and ΛQ = Q/2 + yQ′.

## Results (all certified)

| Claim | Result |
|---|---|
| (i) essential spectrum | σ_ess(H) = [1, ∞) (Weyl) |
| (i) negative eigenvalues | exactly one per parity sector; 0 is not an eigenvalue |
| (i) even eigenvalue | λ_even ∈ (−10.620154697334, −10.620154697314) |
| (i) odd eigenvalue | λ_odd ∈ (−0.886516784252, −0.886516784232) |
| Weinstein scalars at 0 | ⟨H⁻¹Q, Q⟩ ∈ [−0.201743176535348 ± 2e−16]; ⟨H⁻¹yΛQ, yΛQ⟩ ∈ [−0.278922701243274 ± 6e−16] |
| (ii) coercivity | (Hv,v) ≥ μ₀‖v‖² on {Q, yΛQ}^⊥ with **μ₀ = 17/100** |
| (ii) scalars at μ₀ | F_even(μ₀) ∈ [−0.193588785856894 ± 2.5e−16]; F_odd(μ₀) ∈ [−0.005665905715786 ± 6e−16]; one eigenvalue below μ₀ in each sector |
| sharp constant | **μ\* ∈ [0.1737822113, 0.1737822114)**: the bound holds at 0.1737822113 and fails at 0.1737822114 |
| potential bound | sup(1 − V) ∈ [17.603459963, 17.603460064], so V ≥ −M with M = 33207/2000 |
| (iii) H¹ form | (Hv,v) ≥ μ₁(‖v_y‖² + ‖v‖²) on {Q, yΛQ}^⊥ with μ₁ = 3μ₀/(3 + μ₀ + M) = **1020/39547 ≈ 0.02579** |
| (iii) MMR Lemma A.2 | (Hv,v) ≥ μ(‖v_y‖² + ‖v‖²) − μ⁻¹(v,yΛQ)² − μ⁻¹(v,Q)² for all v ∈ H¹, with **μ = 29/2000** |

**Constants for the projection step.** The parameters are ε = 731/10000 and θ = 11/1000. They give
m = 2907/197735 and μ₂ = m/(1+θ) = 193800/13327339 ≈ 0.014542. The certified bounds are
K₁ ∈ [68.72810731 ± 5e−9] and K₂ ∈ [68.02362474 ± 3e−9], and μ = 0.0145 ≤ min(μ₂, 1/K₁, 1/K₂).

The integrals behind these constants are all certified and listed in `PROOFS.md` §11. Examples:
- ‖Q‖² ≈ 2.72069904635133, matching √3π/2;
- (HQ,Q) = −10‖Q‖², exactly;
- ‖P⊥HQ‖² ≈ 34.8013101 and ‖P⊥H yΛQ‖² ≈ 45.0003088.

## Claim (iv): MM2000 Proposition 4 as printed (all certified; `PROOFS.md` §13)

Statement: if w ∈ H¹ and (w, Q) = (w, y(Q/2 + yQ_y)) = 0, then
H_MM(w, w) := −((Lw)_y, yw) ≥ (1/10)(Lw, w), where L = −∂² + 1 − 5Q⁴.

Exact identities, checked as polynomial identities in (y, tanh 2y):
- H_MM = (L₁·,·) = ½(H·,·);
- H_MM − (1/10)L = (L̃₁·,·) = (2/5)(B·,·), where B = (5/4)(H − L/5) = −(7/2)∂² + 1 − 15 sech²(2y)(1 + 5y tanh 2y).

So Proposition 4 says B ≥ 0 on {Q, yΛQ}^⊥.

| Item | Result |
|---|---|
| B, per sector at E = 0 | exactly one negative eigenvalue; 0 is not an eigenvalue |
| (B⁻¹Q, Q) | [−0.194228506864092 ± 2.5e−16] < 0 |
| (B⁻¹yΛQ, yΛQ) | [−0.101749039392822 ± 7.3e−16] < 0 |
| **Proposition 4** | holds as printed (Weinstein criterion in each sector) |
| (176) H̃(Q³, Q³) | [−13.0593554224864 ± 3.2e−14] < 0, containing −12π√3/5 |
| (177) | (Q³,Q)²/H̃(Q³,Q³) ∈ [−0.689161119277240 ± 6.2e−17] < (φ₁, Q) ∈ [−0.485571267160231 ± 3.9e−16] < 0 |
| (178) | (φ₂, yΛQ) ∈ [−0.25437259848206 ± 5.1e−15] < 0 |
| eigenvalues of B | even ∈ (−11.586044995016, −11.586044994996); odd ∈ (−1.166503702325, −1.166503702305) |
| eigenvalues of L̃₁ = (2/5)B | (−4.6344179980064, −4.6344179979984) and (−0.46660148093, −0.466601480922) |
| eigenvalues of H − L/5 = (4/5)B | (−9.2688359960128, −9.2688359959968) and (−0.93320296186, −0.933202961844) |
| **sharp constant κ\*** | ∈ [0.1664369768, 0.1664369769) in MM2000's normalisation, against the printed 1/10 |
| MM2000's remark ρ > 0 | ρ = 17/200 from claim (ii), since H_MM = H/2; sharp ρ\* = μ\*/2 ∈ [0.08689110565, 0.0868911057) |

MM2000's approximate values (−0.485, −0.689 and −0.255) agree with the certified values to within one
unit in the last printed digit. MM2000 p. 374
prints = −(L₁w,w) at the end of the display in Lemma 12; the proof on p. 375 and Appendix C use
+(L₁w,w), which is what the preceding expression gives. This does not affect Proposition 4. The proof here bypasses MM2000's
Lemmas 23–25, because the index 1 + 1 of L̃₁ is certified directly by the zero count.

## Controls

| Control | Required | Result |
|---|---|---|
| ‖Q‖² = √3π/2; ‖Q′‖² = ‖Q‖²/2; (HQ,Q) = −10‖Q‖² | pass | pass (enclosures overlap) |
| closed-form tanh and sech series against Arb at y = 0.7 and 30 | pass | pass |
| L = −∂² + 1 − 5Q⁴: counts at −8∓10⁻⁶ (even) and 0∓10⁻⁶ (odd) | 0, 1 | 0, 1: the exact eigenvalues −8 and 0 are detected |
| L scalar against the exact L⁻¹Q = −ΛQ/2 | contains 0; g(0) = −3^{1/4}/4 | [±3.4e−20]; g(0) ∈ [−0.32901850323812311520 ± 5e−21] |
| (a) μ₀ = 1/5 | exit 1 | exit 1: F_odd(1/5) ∈ [0.03897860065927 ± 3.2e−15] > 0, so Lemma 4(b) gives a violating direction |
| (b) constraint Q dropped | exit 1 | exit 1: v = Q (⊥ yΛQ) has (Hv,v)/‖v‖² ∈ [−10.0000000000 ± 1e−15] |
| (b) constraint yΛQ dropped | exit 1 | exit 1: v = yQ (⊥ Q) has (Hv,v)/‖v‖² ∈ [−0.546332740671 ± 1.5e−13] |
| (c) p = 15/2 analogue at μ₀ = 0 (control only) | exit 1 | exit 1: F_even ≈ +0.0014289 and F_odd ≈ +0.0124581, both certified > 0 |
| (iv) exact identities L₁ = H/2, L̃₁ = L₁ − L/10, B = (5/2)L̃₁ = (5/4)(H − L/5) | pass | pass |
| (iv) (Q³,Q) = 3, H̃(Q³,Q³) = −12π√3/5, left side of (177) = −45/(12π√3) | pass | pass (enclosures overlap) |
| (iv) κ = 1/5 (c = 2/5) instead of 1/10 | exit 1 | exit 1: (B_c⁻¹yΛQ, yΛQ) ∈ [0.04552944003870 ± 5.6e−15] > 0 with one odd negative eigenvalue, so Lemma 4(b) gives a violating odd direction |

**Independent float cross-check** (`cert/crosscheck.py`, not part of the proof):
- It uses Fourier pseudo-spectral collocation of the whole-line H on [−L, L), with a symmetric
  matrix, no parity split and no shooting.
- It computes the constrained bottom directly, as the lowest eigenvalue of H compressed to
  {Q, yΛQ}^⊥: about 0.173782211375, inside the certified bracket.
- The eigenvalues (−10.6201546973 even, −0.8865167842 odd) and the four scalars agree with the
  certified enclosures to 1e−8.
- Two resolutions, (L, N) = (30, 1024) and (40, 2048), agree to 1e−11.
- The next eigenvalue of the discretised H is about 1.0047. This float result suggests that H has no
  eigenvalue in (0, 1); it is not certified and is not used.

**Cross-check for (iv)** (`cert/crosscheck_prop4.py`, same method applied to B). The eigenvalues,
(φ₁, Q), (φ₂, yΛQ), (Q³, Q), H̃(Q³, Q³), the left side of (177) and κ\* ≈ 0.16643697681 agree with
the certified values to 1e−8. The two resolutions agree to 1e−11. The bottom of B compressed to
{Q, yΛQ}^⊥ is about 0.08899. That is a float value and is not certified.

## Reproduction

```
PYTHON=/path/to/python ./verify.sh quick     # all nine runs, compared with cert/expected/
PYTHON=/path/to/python cert/run_all.sh       # the same nine runs in place, compared byte for byte
```

- **Runs.** Nine runs, each as `python -I -O` with OMP/BLAS threads at 1:
  - the certificate for (i)–(iii), its four controls and its cross-check;
  - the claim (iv) certificate (`mm2000_prop4.py`), its control and its cross-check.
- **Checks.** Each run's exit status is checked. `verify.sh` compares the outputs with
  `cert/expected/` under the declared policy of `verify_compare.py` (README.md);
  `cert/run_all.sh` compares stdout and JSON output byte for byte, which is expected to hold
  only on the reference platform, and ends with ALL PASS.
- **Run time.** On the reference machine the (i)–(iii) certificate takes about 6–7 s and the (iv)
  certificate about 3–5 s; `verify.sh` runs all nine runs, two at a time, in about 15 s
  (ENVIRONMENT.md).
- **Environment.** Apple M2, macOS 27.3, CPython 3.13.5, python-flint 0.9.0, numpy 2.4.4,
  scipy 1.17.1.
- **Determinism.** Repeated runs on the reference machine reproduce `expected/` exactly.

**Files**

| File | Contents |
|---|---|
| `cert/gkdv_cert.py` | the certificate |
| `cert/vode1d.py` | the validated Taylor integrator, adapted from that of an earlier certificate |
| `cert/model.py` | the exact (y, T, Q) polynomial model and tail constants |
| `cert/crosscheck.py` | the independent float cross-check |
| `cert/mm2000_prop4.py` | the claim (iv) certificate: MM2000 Prop. 4, (176)–(178), eigenvalues of B and the κ\* bracket |
| `cert/crosscheck_prop4.py` | the independent float cross-check of (iv) |
| `cert/run_all.sh`, `cert/expected/` | the reproduction script and expected outputs |
| `PROOFS.md` | the analytic proofs |
| `DOWNSTREAM.md` | the published results that use the estimate, and how |

## Published statements whose numerical step is now certified

The source is `DOWNSTREAM.md`, drawn from the journal texts of MM2000 and of Martel–Merle
(Ann. of Math. 2002) and from the arXiv texts of the other papers, with page references; it also
records how the papers were selected. "Unconditional" here means that the only step resting on a
floating-point computation, MM2000 Prop. 4 / MMR Lemma A.2, is now proved. The papers' other steps
are analytic and were not re-checked. The labels in brackets (C1–C10, R1–R5, N1–N4) are those of
`DOWNSTREAM.md` and of Section 3 of the paper.

**Unconditional (C1–C10).**

1. **[C1] Martel–Merle, Ann. of Math. 155 (2002) (math/0405229): Thms 1–2** (stability of Q as a
   blow-up profile; lower bound on the blow-up rate).
   - Route: Prop. 2 (local virial relation, journal p. 248) rests on MM2000's Proposition 4 and
     its proof, in the H¹-coercive form (p. 249), plus a penalised variant (p. 249). These are
     claim (iii), with δ1 = μ₁/2 = 510/39547, and its Lemma A.2 form. Prop. 2 → (43) →
     Prop. 5 → Thm 1 → Thm 2.
   - The proof also uses MM2000's Thm 2 (Prop. 6, p. 263). In MM2000 that theorem rests on
     Proposition 4 through the linear Liouville theorem [N1], and claim (iv) supplies Proposition 4
     there. The alternative route that Martel and Merle report (Math. Ann. 2008, arXiv:0706.1174
     v2, p. 3), through the proof of the linear Liouville property by Martel (SIAM J. Math. Anal.
     2006), is not needed for this.
2. **[C2] MMR I, Acta Math. 2014 (1204.4625): Thms 1.1(i)–(iii) and 1.2.**
   - Route: Lemma A.2 → Lemma 3.4 → Prop. 3.1 → Prop. 4.1, in the exact p = 5 form.
   - The orthogonality conditions ε ⊥ Q, ΛQ, yΛQ are (2.20).
3. **[C3] Martel–Pilod (2601.20801): Thm 1.1.**
   - Route: Lemma 6.1 = MMR Lemma 3.4, p = 5.
4. **[C4] MMR III, Ann. Sc. Norm. Super. Pisa Cl. Sci. 2015 (1209.2510): Thm 1.1** (exotic
   blow-up regimes).
   - Route: Lemma B.1 = MMR I Lemma 3.4 → Lemma 3.3 (monotonicity formula) → bootstrap of
     Prop. 3.1 → Thm 1.1; p = 5, ε ⊥ Q, ΛQ, yΛQ.
5. **[C5] Martel–Pilod, Ann. Sc. Norm. Super. Pisa Cl. Sci. 2024 (2107.00268): Thm 1** (finite-point
   blow-up).
   - Route: Lemma 5.2 = MMR I Lemma 3.4, cited with MM2000 Prop. 4 → Prop. 5.1 → bootstrap of
     Prop. 4.1 through Lemma 5.4 → Thm 1; p = 5, ε ⊥ Q, ΛQ, yΛQ.
6. **[C6] Combet–Martel, SIAM J. Math. Anal. 2018 (1706.09870): Thm 1.1** (multi-bubble
   solutions).
   - Route: MMR I Lemma 3.4, applied to each rescaled bubble in the proof of their Lemma 3.4(ii)
     → (3.18) → bootstrap of Prop. 3.2 → Prop. 3.1 → Thm 1.1.
   - The construction also uses constants of the minimal-mass profile taken from MMR II and from
     Combet–Martel 2017; whether this use requires results of those papers that are not claimed
     here ([N2], [N4]) was not traced.
7. **[C7] Dodson–Gavrus, Discrete Contin. Dyn. Syst. 2022 (2012.00929): Thms 1.5 and 1.7**
   (instability of the soliton).
   - Route: (7.23), the H¹ coercivity of the virial form on the functions orthogonal to Q and
     yΛQ, taken from MM2000 → proof of Thm 1.7 → Thm 1.5. Claim (iii) gives it with
     δ1 = 510/39547; p = 5, no localisation.
   - As printed, (7.16) defines the form as ∫yε(Lε)_y, which equals −H_MM(ε, ε). It is read here
     as a sign slip, with the form H_MM; (7.21) still holds for it (DOWNSTREAM.md, item C7).
8. **[C8] Manatova, Trans. Amer. Math. Soc. 2026 (2511.13538): Thm I.1** (infinite-point blow-up).
   - Route: Prop. A.1, stated with a reference to MM2000 Prop. 4 in the penalised form of
     claim (iii), with the same operator and penalty terms → localised in App. A to Lemma IV.2 →
     monotonicity formula Prop. IV.1 → bootstrap → Thm I.1; p = 5, ε ⊥ Q, ΛQ, yΛQ.
9. **[C9] Martel–Pilod, Comm. Math. Phys. 2020 (1903.10756): Thm 1.1** (flattening solitary waves).
   - Route: Lemma 4.2, quoted from Combet–Martel 2017 Lemma 3.5, whose proof applies MM2000
     Prop. 4 in penalised form and writes out the localisation → (4.3) of Prop. 4.1 → bootstrap
     of Prop. 5.1 → Thm 5.2 → Thm 1.1.
10. **[C10] Manatova, preprint (2608.06585): Thm I.1** (slowly travelling infinite-point blow-up).
    - Route: Lemma IV.4, proved in App. A of [C8] → Props IV.1 and IV.3 → bootstrap of Prop. V.1
      → Thm I.1.

**Unconditional once one routine step, not written out, is supplied (R1–R5).**

11. **[R1] Martel–Merle–Nakanishi–Raphaël (1502.04594): Thm 1.5.**
    - Route: estimate (3.27), which cites MMR Lemma 3.4 and MM2000 Prop. 4. Its penalties are
      −θ⁻¹(η̃,Q)² − θ⁻¹|(η̃,Λ⃗Q)|², where Λ⃗ = (Λ, yΛ) is defined in their (2.30).
    - The certified general-v form implies the unlocalised inequality directly. The step not
      written out is the localisation with the penalty terms kept.
12. **[R2] Lan, CMP 2016 (1503.02712): Thm 1.1, for p ∈ (5, p\*).**
    - Route: Lemma 5.4, which cites MMR Lemmas 3.4 and A.2; claim (iii) supplies the input at
      p = 5.
    - The step not written out is the perturbation from p = 5 to p near 5. No explicit constant
      is needed for it, since the paper does not quantify p\*.
13. **[R3] Lan, Anal. PDE 2019 (1609.05146): Thms 1.3–1.4** (saturated perturbation).
    - Route: Lemma 3.5 = MMR I Lemma 3.4, cited as such → (3.26) in the monotonicity formula
      Prop. 3.1 → Prop. 4.2 → Thm 1.3; Thm 1.4 combines Thm 1.3 with MMR I Thm 1.1.
    - The paper works with ε ⊥ Q_ω, ΛQ_ω, yΛQ_ω, where Q_ω is the perturbed ground state. The
      step not written out is the passage from the conditions ε ⊥ Q, ΛQ, yΛQ of MMR I Lemma 3.4
      to these conditions.
14. **[R4] Lan, Rev. Mat. Iberoam. 2020 (1709.09535): Thm 1.8** (continuation after blow-up).
    - Route: Prop. 3.1 and Lemma 4.1 of [R3] (its Prop. 2.7 and Lemma 2.8) and MMR I Thms
      1.1–1.2; it inherits the step of [R3] that is not written out.
15. **[R5] Lan, Nonlinearity 2017 (1602.08617): Thm 1.5** (exactly k blow-up points, p slightly
    above 5).
    - Route: Props 2.15 and 2.16, whose bound (2.56) comes from Prop. 3.4, proved as in Lan CMP
      2016 §5; it inherits the step of [R2] that is not written out.

**Not listed or not claimed (N1–N4).**

16. **[N1] MM2000 itself (J. Math. Pures Appl. 2000): Theorems 1–3.**
    - In MM2000, the proof of Theorem 3 (linear Liouville) applies Proposition 4 directly (journal
      p. 381). Theorem 3 implies Theorem 1 (p. 373), and Theorem 2 is derived from Theorem 1
      (p. 345). Claim (iv) also completes this proof of Theorem 3, and with it the proofs of
      Theorems 1 and 2 given there; the other steps were not re-checked.
    - They are not listed as new consequences because Martel and Merle (Math. Ann. 2008,
      arXiv:0706.1174 v2, p. 3) report a later proof of the linear Liouville property by Martel
      (SIAM J. Math. Anal. 38 (2006) 759–781), through a dual problem. The full text of the 2006
      paper was not consulted.
    - What claim (iv) adds is Proposition 4 itself, the positivity of the virial form in the
      original variables. This includes MM2000's two numerically checked inequalities (177) and
      (178). Proposition 4 is proved by a route that does not use Lemmas 23–25. MMR take their
      Lemma A.2 from this proposition, and Holmer–Roudenko (2026; arXiv:2605.27341 v1, p. 7) still
      describe its signs as checked numerically.
17. **[N2] MMR II (1204.4624): Thms 1.3–1.4 not claimed.** They use the estimate through MMR I,
    and directly through MMR I Lemma 3.4, but also import results from Martel–Merle (Duke 2002).
    Cor. 1.5 rests on a further hypothesis stated there.
18. **[N3] Martel–Merle (Duke 2002) and (J. Amer. Math. Soc. 2002):** full texts not consulted;
    not claimed as consequences.
19. **[N4] Combet–Martel, Bull. Sci. Math. 2017 (1602.03519): Thms 1.2–1.3 not claimed.** Their
    proofs use the penalised form through Lemma 3.5, whose proof applies MM2000 Prop. 4 and writes
    out the localisation; but as stated, for every minimal-mass blow-up solution, they also rest on
    the uniqueness result of MMR II, which was not checked here.

## Limitations and what was not done

- The proof relies on Arb's ball arithmetic and on the correctness of the code that implements the
  lemmas. There is no formal (proof-assistant) verification.
- **Integrator defect found and fixed during development.** An `arb_series` created at a smaller
  `ctx.cap` silently truncated the Taylor products. While it was present, the enclosures were
  unsound. A guard now refuses any series known to fewer than N + 1 terms; the reference outputs
  were produced with the guard.
- **Potential bound corrected during development.** The bound now takes the exact maximum over all
  leaf boxes; before, it used the popped box. The outputs are identical.
- **Constant choices.** μ in Lemma A.2 (0.0145) is limited by the interpolation through the crude
  bound V ≥ −16.6 and is not optimised. The sharp coercivity constant is μ\* ≈ 0.17378.
- **Consequences.** Only the numerical step of the published proofs listed above is replaced.
  Their other steps are analytic and were not re-checked, the steps named in R1–R5 are not
  written out, and the use of the profile constants in [C6] was not traced.
- **Source text.** Claims (i)–(iii) certify MMR's restatement. Claim (iv) certifies MM2000's
  Proposition 4 as printed, read from the journal text.
- **Control (c).** The p = 15/2 operator is the natural p-analogue of H, used only as a control. It
  is not a published statement.
