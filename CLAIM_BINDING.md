# Claim binding

Release: version 0.1.0-candidate, doi:[10.5281/zenodo.25586175](https://doi.org/10.5281/zenodo.25586175) (all versions: doi:[10.5281/zenodo.25586174](https://doi.org/10.5281/zenodo.25586174)); repository https://github.com/ipitchford/critical-gkdv-virial-estimate-proved.

Each claim of the paper `paper/gkdv-virial.pdf` is listed with the evidence in this package that
supports it. Theorem, section, lemma, remark and table numbers are those of the final build.
"cert l.N" is line N of `cert/expected/cert_full.out`, the output of `cert/gkdv_cert.py` (parts
(i)–(iii)); "prop4 l.N" is line N of `cert/expected/prop4_full.out`, the output of
`cert/mm2000_prop4.py` (part (iv)). `./verify.sh quick` and `./verify.sh full` reproduce both
byte for byte. Each tested condition is a line beginning with PASS, the enclosures are printed on
the lines in between, and both outputs end with `RESULT: CERTIFIED (all checks pass)`.
"PROOFS §N" is a section of `PROOFS.md`; Section 5 of the paper gives the same lemmas.

Conventions (paper, Section 2): Q = 3^{1/4} sech^{1/2}(2y); L = −∂² + 1 − 5Q⁴; ΛQ = Q/2 + yQ′;
H = −3∂² + 1 − 5Q⁴ + 20yQ′Q³, so that (Hv, v) = ∫(3v′² + v² − 5Q⁴v² + 20yQ′Q³v²);
H_MM(w, w) = ½(Hw, w); L̃ = −(7/5)∂² + 2/5 − 2Q⁴ + 10yQ³Q′; φ₁ = L̃⁻¹Q, φ₂ = L̃⁻¹(yΛQ).

| Claim | Statement | Evidence |
|---|---|---|
| Theorem 1 (i) | σ_ess(H) = [1, ∞). H has exactly two negative eigenvalues, both simple: λ_e ∈ (−10.620154697334, −10.620154697314), even, and λ_o ∈ (−0.886516784252, −0.886516784232), odd. 0 is not an eigenvalue. | cert l.17 and l.19 (one negative eigenvalue in each parity sector; 0 not an eigenvalue), l.21–22 (enclosures); Lemma 1 (essential spectrum, parity reduction), Lemmas 2, 3 and 7; Section 5.9; PROOFS §2–§4, §7, §9 |
| Theorem 1 (ii) | (Hv, v) ≥ (17/100)‖v‖² for every v ∈ H¹ with (v, Q) = (v, yΛQ) = 0; the best constant μ* lies in [0.1737822113, 0.1737822114). | cert l.24–28 (both sectors), l.30 (bracket of μ*); Lemmas 4–6 (Weinstein criterion and scalar); PROOFS §5, §6, §9 |
| Theorem 1 (iii) | (Hv, v) ≥ μ₁\|v\|²_{H¹} on the same functions, with μ₁ = 1020/39547; for every v ∈ H¹, (Hv, v) ≥ μ\|v\|²_{H¹} − μ⁻¹(v, yΛQ)² − μ⁻¹(v, Q)² with μ = 29/2000: Lemma A.2 of Martel, Merle and Raphaël (Acta Math. 2014). | cert l.15 (V ≥ −33207/2000), l.32 (μ₁ = 3μ₀/(3 + μ₀ + M) with μ₀ = 17/100, M = 33207/2000), l.33 (Lemma A.2 with μ = 29/2000); Lemmas 8 and 9; PROOFS §8, §9, §11 |
| Theorem 1 (iv)(a) | Proposition 4 of Martel and Merle (J. Math. Pures Appl. 2000) as printed: H_MM(w, w) ≥ (1/10)(Lw, w) for every w ∈ H¹ with (w, Q) = (w, yΛQ) = 0. | prop4 l.3–6 (exact operator identities; Table 3), l.7–11 (both sectors); Section 5.10; PROOFS §13.1–§13.4 |
| Theorem 1 (iv)(b) | The numerical inequalities (176)–(178) of Martel and Merle's Appendix C, with the enclosures of Table 4. | prop4 l.12–14 (controls against exact values), l.15–18; PROOFS §13.5 |
| Theorem 1 (iv)(c) | σ_ess(L̃) = [2/5, ∞); L̃ has exactly two negative eigenvalues, λ₁ ∈ (−4.6344179980064, −4.6344179979984), even, and λ₂ ∈ (−0.46660148093, −0.466601480922), odd; 0 is not an eigenvalue. | prop4 l.7–8 (one negative eigenvalue of B = (5/2)L̃ in each sector), l.19–20 (enclosures; L̃ = (2/5)B); PROOFS §13.3, §13.6 |
| Theorem 1 (iv)(d) | The sharp constant κ* in place of 1/10 lies in [0.1664369768, 0.1664369769). | prop4 l.21–30; PROOFS §13.7 |
| Remark 2.1 | H_MM(w, w) ≥ (17/200)‖w‖² under the constraints of (iv); ρ* = μ*/2 ∈ [0.08689110565, 0.0868911057). | Theorem 1 (ii), with H_MM = ½H |
| Remark 2.2 | Part (iii) alone gives (iv)(a) with 1/10 replaced by 510/39547. | the written argument in the remark |
| Remark 2.3 | Lemma A.2 of Martel, Merle and Raphaël is not literally Proposition 4; part (iii) proves the printed form directly. | Theorem 1 (iii) |
| Remark 2.4 | A misprint in the display of Martel and Merle's Lemma 12 (p. 374); it does not affect Proposition 4. | PROOFS §13.2; REPORT.md |
| Section 3, Table 1 | Which published proofs use the estimate: C1–C10, in which Theorem 1 replaces the step that rested on a floating-point computation (their other steps were not re-checked); R1–R5, which also need one routine step written out neither in the cited paper nor here; N1–N4, not listed or not claimed. For C7 (Dodson and Gavrus) the sign of their (7.16) is read as a slip; a second misprint, in their (7.20), does not affect the argument. | DOWNSTREAM.md (chains with page references; C7 section); PRIOR_ART_SEARCH.md |
| Section 8, last paragraph | Martel and Merle's printed values −0.485, −0.689 and −0.255 agree with the certified enclosures to within one unit in the last printed digit. | prop4 l.15–18; REPORT.md |

Checks that are evidence, not proof: the positive controls in both outputs (cert l.2–8 and
l.12–14; prop4 l.12–14), the five negative controls (Section 7, Table 6;
`cert/expected/ctl_*.out`), and the two floating-point cross-checks (Section 8;
`cert/expected/crosscheck.out`, `cert/expected/crosscheck_prop4.out`). The analytic lemmas are
pen-and-paper arguments and are not formalised; Section 9 lists the limitations.
