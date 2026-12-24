# Published results that use the Martel–Merle virial estimate

This file records which published statements use the virial estimate proved in this package, and
how. "The estimate" means Proposition 4 of Martel and Merle, J. Math. Pures Appl. 79 (2000)
339–425 (MM2000; claim (iv) of the theorem), its coercive form in the H¹ norm (claim (iii)), or its
penalised form, Lemma A.2 of Martel, Merle and Raphaël, Acta Math. 212 (2014) 59–140 (MMR I;
claim (iii)). The labels C, R and N are those of Section 3 of the paper.

**Scope.** Checked on 23 and 24 December 2026. MM2000 was read in its journal version. Martel and
Merle, Ann. of Math. 155 (2002) 235–280, was read in its arXiv version math/0405229 v1, which
reproduces the journal's page numbers; the page numbers below for that paper are the journal's. The
other papers were read in the arXiv versions named below, and their page numbers are those of the
arXiv PDFs; their journal numbering was not checked. For each paper the full text was searched
(virial, viriel, Lemma A.2, Lemma 3.4, Proposition 3.1, Proposition 4.1, Proposition 4,
Proposition 2, and the reference numbers of MM2000, MMR I and the 2002 Annals paper), and each link
of the chain below was then read. The papers were not read cover to cover. Apart from MM2000's own
Appendix C, no proof in the texts of the items below uses a numerical check.

**How the papers were selected.**
- On 23 December 2026: the papers of items C1–C3, R1, R2 and N2.
- On 24 December 2026: a further 15 works, all among the 143 works that OpenAlex lists as citing
  MMR I (work W2039872729). They are items C4–C10, R3, R4 and N4, four of the papers in the
  section "Papers screened and not selected", and the paper under "Not determined".
- On 24 December 2026: the 146 works that OpenAlex lists as citing the 2002 Annals paper (work
  W2040490308, indexed under DOI 10.2307/3062156; the DOI 10.4007/annals.2002.155.235 is not
  indexed). Those on gKdV and KdV-type equations that are not covered elsewhere in this file were
  handled as recorded below: three were analysed (item R5 and two papers that do not use the
  estimate), some were screened by searching their texts, some by their regime or equation only,
  and the full texts of others were not consulted.
- The other works that cite MMR I, and the citers of the Annals paper on other equations, were not
  examined. Works not recorded in this file were not examined.

**What is claimed.** For each result in group C, the theorem of this package replaces the
floating-point step of the published proof by a proof. For each result in group R, it supplies the
input that the published proof takes from the estimate, but one routine step is written out
neither in that paper nor here. Group N lists results that are not listed as consequences, not
claimed or not checked. The other steps of these papers are analytic and were not re-checked. This
file states what the published proofs use; it does not claim that the estimate could not be
obtained in some other way.

## MM2000 itself

- **The estimate.** Proposition 4 (Section 5, journal p. 380) is proved in Appendix C. After an
  analytic part (Lemmas 23–25: the operator L̃₁ has index 1 + 1 and trivial kernel), the proof
  reduces to two sign conditions on φ₁ = L̃₁⁻¹Q and φ₂ = L̃₁⁻¹(yΛQ): inequality (177) in Lemma 26
  and inequality (178) in Lemma 28. These are the steps that MM2000 describe as checked
  numerically (in the outline of the proof of Proposition 4, p. 380, and in Lemmas 26 and 28,
  pp. 414–416).
- **Claim (iv)** proves Proposition 4 as printed, with (176), (177) and (178), by a route that does
  not use Lemmas 23–25 (PROOFS.md §13). The numerical step of MM2000 is thereby replaced by a
  proof. The other steps of MM2000 were not re-checked.
- **Theorems 1–3 of MM2000** are not listed as consequences; see N1 below.
- **Misprint.** MM2000 p. 374 prints = −(L₁w, w) at the end of the display in Lemma 12; the proof
  on p. 375 and Appendix C use +(L₁w, w), which is what the preceding expression gives. The
  misprint does not affect Proposition 4.

Holmer and Roudenko (Theoret. Math. Phys. 226 (2026), arXiv:2605.27341 v1, p. 7) and Farah,
Holmer, Roudenko and Yang (Partial Differ. Equ. Appl. 6 (2025), arXiv:1810.05121 v2, pp. 9 and 51)
record that the one-dimensional argument needed a numerically computed inverse and numerically
checked signs of scalar products, citing (177), the remark on journal p. 415 and Lemma 26 of
MM2000. Holmer and Roudenko write this while their own blow-up work for the Zakharov–Kuznetsov
equation passes to a dual problem (arXiv:2605.27341 v1, p. 5).

## C. Results whose published proofs use the estimate

### C1. Martel–Merle, Ann. of Math. 155 (2002) 235–280 (arXiv:math/0405229 v1)

- **Statements that use the estimate:** Theorem 1 (stability of Q as a blow-up profile, p. 237)
  and Theorem 2 (lower bound on the blow-up rate, p. 238). Theorem 2 follows from Theorem 1
  (p. 240; §4.1, p. 262).
- **What is used.** On p. 249 the paper recalls, as established in MM2000, that the form
  H∞(ε, ε) = (3/2)(Lε, ε) − ∫ε² + 10∫Q³(Q/2 + yQ_y)ε² satisfies H∞(ε, ε) ≥ δ₁∫(ε_y² + ε²)
  whenever ∫Qε = ∫y(Q/2 + yQ_y)ε = 0, with a reference to Proposition 4 of MM2000 and its proof. A
  variant follows on the same page, in which the condition ∫Qε = 0 is replaced by a penalty term
  in (∫εQ)².
- **Supplied here.** H∞ = H_MM = ½(H·,·). Claim (iii) gives the first statement with the explicit
  constant δ₁ = μ₁/2 = 510/39547, and its Lemma A.2 form gives the penalised variant:
  H∞(ε, ε) ≥ (μ/2)∫(ε_y² + ε²) − (2μ)⁻¹(∫εQ)² for ε ⊥ yΛQ, with μ = 29/2000. The paper writes
  H∞ with the + sign.
- **Route.** Proposition 2 (local virial relation, p. 248; its proof in Appendix A is a
  localisation of the estimate above) gives inequality (43) (p. 259; Step 3, p. 261). Inequality
  (43) feeds Proposition 5 (p. 259), which the paper calls crucial for the proof of the stability
  of Q as a blow-up profile, and so Theorem 1 (Section 4).
- **Regime:** p = 5. Proposition 2 assumes ε ⊥ yQ_y and ε ⊥ yΛQ, with a penalty in (∫εQ)²
  (p. 248).
- **Also used:** Proposition 6 (p. 263) is MM2000's Theorem 2 (asymptotic stability of Q). In
  MM2000 that theorem rests on Proposition 4 through the linear Liouville theorem (N1), and claim
  (iv) supplies Proposition 4 there. The alternative route that Martel and Merle report (Math. Ann.
  341 (2008), arXiv:0706.1174 v2, p. 3), through the proof of the linear Liouville property by
  Martel (SIAM J. Math. Anal. 38 (2006)), is not needed for this.
- **Not checked:** the localisation in Appendix A and the rest of the proof, which are analytic.

### C2. MMR I (arXiv:1204.4625 v1)

- **Statements that use the estimate:** Theorem 1.1 (i)–(iii) (p. 4) and Theorem 1.2 (p. 5).
- **Route, through Lemma 3.4.**
  - Lemma A.2 (p. 63) is stated with a reference to MM2000, Proposition 4, and without proof. MMR
    state on p. 8 that their proofs are self-contained except for the virial estimates, for which
    they refer to MM2000 and to Martel–Merle, Ann. of Math. 155 (2002).
  - Lemma A.2 gives the localised virial estimate, Lemma 3.4 (p. 27), by a localisation argument
    written out on pp. 63–64.
  - Lemma 3.4 feeds Proposition 3.1 (p. 20; bound (3.26), pp. 27–28), then Proposition 4.1
    (p. 36), then Theorem 1.2. Sections 5–6 then give Theorem 1.1.
- **Regime:** p = 5, the exact form, with ε ⊥ Q, ΛQ, yΛQ.
- **Supplied here:** claim (iii) proves Lemma A.2 as printed, with μ = 29/2000.
- **Note:** MMR I cite the 2002 Annals paper for the localisation argument (p. 63) and as
  attribution (pp. 9 and 20).

### C3. Martel–Pilod (arXiv:2601.20801 v1)

- **Statement that uses the estimate:** Theorem 1.1 (p. 5).
- **Route:** Lemma 6.1 (p. 69) is MMR I's Lemma 3.4, cited as such. It feeds Proposition 6.1
  (p. 66), Lemma 6.3 (p. 76) and Proposition 5.1 (p. 61).
- **Regime:** p = 5, the exact form, with the orthogonality conditions (4.16) (p. 58).
- **Supplied here:** claim (iii), through MMR I's Lemma 3.4.

### C4. MMR III, Ann. Sc. Norm. Super. Pisa Cl. Sci. (2015) 575–631 (arXiv:1209.2510 v1)

- **Statement that uses the estimate:** Theorem 1.1 (exotic blow-up regimes, p. 3), in each regime
  it lists.
- **Route, through MMR I's Lemma 3.4.**
  - Lemma B.1 (p. 35) is recalled from MMR I. It states the localised estimate
    ∫_{|y|<B/2}(3ε_y² + ε² − 5Q⁴ε² + 20yQ′Q³ε²) ≥ μ₃∫ε²e^{−|y|/2} − B⁻¹∫_{|y|<B/2}(ε_y² + ε²),
    which is MMR I's Lemma 3.4.
  - It bounds the term f₁,₁ in step 3 of the proof of Lemma 3.3 (Appendix B.2, p. 29; step 3,
    p. 30), through (B.15) (p. 35), and so gives the bound (3.21) (p. 30).
  - (3.21) is the Lyapunov bound of Lemma 3.3, the monotonicity formula (p. 19). It closes the
    bootstrap bound (BS3′) (p. 19) of Proposition 3.1 (p. 16), and the paper concludes the proofs
    of Proposition 3.1 and Theorem 1.1 together (p. 22).
- **Regime:** p = 5, the exact form, with ε ⊥ Q, ΛQ, yΛQ ((2.25), p. 9), localised to |y| < B/2.
- **Supplied here:** claim (iii), through MMR I's Lemma 3.4.
- **Note:** MM2000 and the 2002 Annals paper are cited only as background. The proof of Lemma 3.3
  also recalls weighted L² bounds from the proof of MMR I's Proposition 3.1; these are L²
  monotonicity bounds, not the virial estimate.

### C5. Martel–Pilod, finite-point blow-up, Ann. Sc. Norm. Super. Pisa Cl. Sci. (2024) 371–425 (arXiv:2107.00268 v1)

- **Statement that uses the estimate:** Theorem 1 (p. 4).
- **Route, through MMR I's Lemma 3.4.**
  - Lemma 5.2 (p. 31) is MMR I's Lemma 3.4, cited as such and with a reference to MM2000,
    Proposition 4. It is quoted in the exact form on |y| < B/2.
  - It controls the main quadratic term f₁,₁ in the proof of estimate (5.1) of Proposition 5.1
    (p. 28; concluded p. 36).
  - Lemma 5.4 (p. 37) integrates (5.1) and closes the bootstrap of Proposition 4.1 (p. 37), and
    Section 6 derives Theorem 1 from Proposition 4.1.
- **Regime:** p = 5, the exact form, with ε ⊥ Q, ΛQ, yΛQ ((3.15), p. 22).
- **Supplied here:** claim (iii), through MMR I's Lemma 3.4.
- **Note:** the paper cites Appendix A of the 2002 Annals paper only for the coercivity of an
  energy functional, which uses L and not the virial form.

### C6. Combet–Martel, multi-bubble solutions, SIAM J. Math. Anal. 50 (2018) 3715–3790 (arXiv:1706.09870 v1)

- **Statement that uses the estimate:** Theorem 1.1 (p. 2).
- **Route, through MMR I's Lemma 3.4, bubble by bubble.**
  - Part (ii) of the paper's own Lemma 3.4 (p. 47; proof of (ii), p. 49) concerns an
    energy–virial functional. In its proof each rescaled piece η satisfies
    (η, ΛQ) = (η, yΛQ) = (η, Q) = 0 by (3.9) (p. 44), and MMR I's Lemma 3.4 (with a reference also
    to MM2000, Proposition 4) bounds the localised virial form from below (p. 53).
  - This gives (3.18) (proof ends p. 59), which is integrated (p. 60) in the bootstrap of
    Proposition 3.2 (p. 44; proved p. 64). That gives Proposition 3.1 and Theorem 1.1 (p. 64).
- **Regime:** p = 5, the exact form, for each bubble, with B large depending on the bubble
  parameters.
- **Supplied here:** claim (iii), through MMR I's Lemma 3.4, applied to each bubble.
- **Not traced:** the construction uses constants of the minimal-mass blow-up profile taken from
  MMR II (c₀) and from Combet–Martel 2017 (λ₀ and c₁, from (3.47) there), on pp. 7–8. Whether this
  use requires results of those papers that are not claimed here (N2, N4) was not traced.
- **Note:** another step of the same proof uses the coercivity of L, not the virial form.

### C7. Dodson–Gavrus, Discrete Contin. Dyn. Syst. 42 (2022) (arXiv:2012.00929 v1)

- **Statements that use the estimate:** Theorem 1.7 (instability of the soliton, p. 4), and
  through it Theorem 1.5 (p. 3), which combines Theorems 1.6 and 1.7.
- **Route, through the H¹ form of MM2000's Proposition 4.**
  - The proof of Theorem 1.7 (p. 29) uses the functional M(s) = (λ/2)∫yε² ((7.14)) and defines a
    quadratic form H(ε, ε) through ∫yε(Lε)_y ((7.16), p. 29).
  - Since ε ⊥ yQ_y and ε ⊥ yΛQ (p. 29), the function ε₁ = ε − (ε, Q)Q/‖Q‖² is orthogonal to Q
    and yΛQ. The coercivity H(ε₁, ε₁) ≥ δ₁‖ε₁‖²_{H¹}, inequality (7.23) (p. 30), is taken from
    MM2000. It gives the time-averaged H¹ bound that yields the contradiction.
- **Regime:** p = 5, unlocalised, in the H¹ form on the functions orthogonal to Q and yΛQ.
- **Supplied here:** claim (iii), H¹ form, with δ₁ = 510/39547 for H_MM.
- **Sign in (7.16), a factor in (7.20), and the reading used here** (from the page images of the
  arXiv PDF, pp. 29–30).
  - As printed, (7.16) defines H(ε, ε) := ∫yε(Lε)_y dy and expands it; the last term of the
    expansion is −(5/2)∫Q⁴ε². Integrating by parts gives +(5/2)∫Q⁴ε² for that term, and
    ∫yε(Lε)_y dy = −½(Hε, ε) = −H_MM(ε, ε), the negative of the form that MM2000 prove coercive.
  - Here (7.16) is read with the opposite overall sign, as a sign slip:
    H(ε, ε) := −∫yε(Lε)_y dy = ½(Hε, ε) = H_MM(ε, ε). This reading is made here; the paper does
    not state it.
  - The bound (7.21) holds for this form. It comes from integrating (7.15) over [0, T], and every
    other ingredient enters only through absolute values: |M(s)| is bounded uniformly in s (the
    paper's Lemmas 6.1 and 6.2); the term of (7.17) is 0; by the first equality of (7.20), the
    term of (7.20) multiplied by λ(s) equals −½λ_s∫yε² and cancels the term ½λ_s∫yε² of (7.15);
    and (7.18) and (7.19) are bounds on absolute values. So the right side of (7.21) bounds the
    integral over [0, T] of λ(s)∫yε(Lε)_y, and equally that of its negative.
  - The last expression printed in (7.20), −(λ_s/λ)M(s), is a second misprint: since
    M = (λ/2)∫yε² by (7.14), the middle expression −(λ_s/2λ)∫yε² equals −(λ_s/λ²)M(s). It
    becomes −(λ_s/λ)M(s) after multiplication by λ(s), which is how (7.20) enters (7.21), so the
    misprint does not affect the argument.
  - With this form, (7.23) is the H¹ coercivity on the functions orthogonal to Q and yΛQ that
    claim (iii) supplies, and (7.22)–(7.27) are unchanged: (7.24) bounds the cross terms by
    integration by parts and the Cauchy–Schwarz inequality, whatever the sign of the form.
- **Also used:** the modulation identities of the 2002 Annals paper (Lemma 5.1, p. 19; its proof
  is referred to that paper, p. 21). These are computations, not the local virial relation.

### C8. Manatova, Trans. Amer. Math. Soc. (2026) (arXiv:2511.13538 v2)

- **Statement that uses the estimate:** Theorem I.1 (infinite-point blow-up, p. 3).
- **Route, through MM2000's Proposition 4 in penalised form.**
  - Lemma IV.2 (p. 28), a localised virial estimate, is described as a variant of Combet–Martel
    2017, Lemma 3.5, and of MMR I, Lemma 3.4, based on MM2000, Proposition 4.
  - Its proof in Appendix A applies Proposition A.1 ((344), p. 41), which is stated with a
    reference to MM2000, Proposition 4:
    ∫(3v_y² + v² − 5Q⁴v² + 20yQ′Q³v²) ≥ μ∫(v_y² + v²) − μ⁻¹[(∫v yΛQ)² + (∫vQ)²].
    This is the penalised form of claim (iii), with the same operator and penalty terms. It is
    then localised with a cut-off.
  - Lemma IV.2 bounds the first term in the proof of Proposition IV.1, the monotonicity formula
    (p. 25; proof p. 26). Proposition IV.1 and Lemma IV.3 close the bootstrap (p. 35), and this
    proves Theorem I.1 (p. 40).
- **Regime:** p = 5, with ε ⊥ Q, ΛQ, yΛQ ((141), p. 18); the penalised form, localised to
  y > −B/2.
- **Supplied here:** claim (iii) proves Proposition A.1 as stated, with μ = 29/2000.

### C9. Martel–Pilod, flattening solitary waves, Comm. Math. Phys. 378 (2020) 1011–1080 (arXiv:1903.10756 v1)

- **Statement that uses the estimate:** Theorem 1.1 (p. 3), a special case of Theorem 5.2 (p. 51;
  §5.5, p. 58).
- **Route, through Combet–Martel 2017, Lemma 3.5.**
  - Lemma 4.2 (p. 40), a localised virial estimate, is stated as proved in Combet–Martel 2017,
    Lemma 3.5, and as a variant of MMR I, Lemma 3.4, based on MM2000, Proposition 4. The paper
    gives no further proof.
  - It bounds the first term of (4.11) in the proof of estimate (4.3) of Proposition 4.1 (p. 37;
    concluded p. 47).
  - (4.3) is integrated to close (3.64) (p. 48) in the bootstrap of Proposition 5.1 (p. 48). That
    gives Theorem 5.2 and hence Theorem 1.1.
- **Regime:** p = 5, with ε ⊥ Q, ΛQ, yΛQ ((3.51), p. 31); the weighted form on y > −B/2 of
  Combet–Martel 2017.
- **Supplied here:** claim (iii), penalised form, through Combet–Martel 2017, Lemma 3.5, whose proof
  applies MM2000, Proposition 4, in penalised form and writes out the localisation (see N4).
- **Note:** the paper cites Appendix A of the 2002 Annals paper only for the coercivity of an
  energy functional, which uses L and not the virial form.

### C10. Manatova, slowly travelling infinite-point blow-up, preprint (arXiv:2608.06585 v2)

- **Statement that uses the estimate:** Theorem I.1 (p. 3).
- **Route, through C8.**
  - Lemma IV.4 (p. 23), a localised virial estimate, refers its proof to Appendix A of C8 and is
    described as based on MM2000, Proposition 4.
  - It bounds the main term on (−B/2, ∞) (p. 23) in the proof of Proposition IV.1 (p. 20). That
    proof is a sketch whose details are referred to the proof of Proposition IV.1 in C8 (p. 22).
    The lemma is also used in a coercivity bound (p. 24).
  - Proposition IV.1 gives Proposition IV.3 (p. 21), which closes (BS2) (p. 28) in Proposition V.1
    (p. 27), and so gives Theorem I.1 (p. 29).
- **Regime:** p = 5, with ε ⊥ Q, ΛQ, yΛQ ((168), p. 16); the same localised penalised form as C8.
- **Supplied here:** claim (iii), through Appendix A of C8.

## R. Results that need a further routine step

### R1. Martel–Merle–Nakanishi–Raphaël (arXiv:1502.04594 v1)

- **Statement that uses the estimate:** Theorem 1.5 (p. 3). It rests on Proposition 3.1 (p. 16) and
  Proposition 4.1 (p. 23, through Lemma 4.4, p. 24), and both use Proposition 3.2 (p. 17). The
  restated Theorem 1.1 (p. 2) is MMR I's.
- **Route:** estimate (3.27) (pp. 20–21), which is stated with references to MMR I, Lemma 3.4, and
  MM2000, Proposition 4, and without proof.
- **Regime:** p = 5, in a modified form. Penalty terms replace the orthogonality conditions:
  −θ⁻¹(η̃, Q)² − θ⁻¹|(η̃, Λ⃗Q)|², with Λ⃗ = (Λ, yΛ). The estimate is localised to |y| < B/3.
- **Supplied here:** claim (iii) implies the unlocalised inequality directly: its penalty terms
  are a subset of these, and it holds with θ = 29/2000.
- **Not written out:** the localisation with the penalty terms kept. It is a routine adaptation
  of MMR I's argument (pp. 63–64), but neither that paper nor this package writes it out.

### R2. Lan, Comm. Math. Phys. 345 (2016) (arXiv:1503.02712 v3)

- **Statement that uses the estimate:** Theorem 1.1 (p. 3), for p ∈ (5, p*). The chain is Lemma 5.4
  (p. 23), then Proposition 5.2 (p. 19), then the bootstrap for Proposition 2.8 (p. 33).
  Footnote 13 (p. 23) cites only MMR I's Lemmas 3.4 and A.2.
- **Regime:** p ∈ (5, p*), with the ground state Q_p, ε ⊥ Q_p, ΛQ_p, yΛQ_p (p. 10), localised to
  |y| < κB.
- **Supplied here:** the p = 5 input, claim (iii), with μ = 29/2000.
- **Not written out:** the perturbation from p = 5 to p near 5. No explicit constant is needed for
  it, because Lan does not quantify p*.
- **Not examined:** Koch's Proposition 2.1 (p. 6), which Lan corrects in footnote 8 (p. 7).

### R3. Lan, saturated perturbation, Anal. PDE 12 (2019) 43–112 (arXiv:1609.05146 v3)

- **Statements that use the estimate:**
  - Theorem 1.3 (p. 5), through Proposition 4.2 (rigidity, p. 39), which the paper says implies
    Theorem 1.3 immediately (p. 40).
  - Theorem 1.4 (p. 6), which combines MMR I's Theorem 1.1 (restated as Theorem 1.1, p. 4) with
    Theorem 1.3 and the perturbation result Proposition 5.2 (§1.6.5, p. 9; applied p. 59).
- **Route, through MMR I's Lemma 3.4.**
  - Lemma 3.5 (p. 28) is MMR I's Lemma 3.4, cited as such. As printed it is stated for all
    ε ∈ H¹, without the orthogonality hypothesis of MMR I.
  - It gives (3.26) (p. 28) for the |y| < B/2 part of the proof of Proposition 3.1, the
    monotonicity formula (p. 23).
  - The proof of Proposition 4.2 (p. 39) bootstraps the hypotheses of Proposition 3.1 and uses its
    conclusions.
- **Regime:** p = 5 with a small saturating perturbation, ω ≤ κ. The orthogonality conditions are
  ε ⊥ Q_ω, ΛQ_ω, yΛQ_ω ((2.22), p. 14), where Q_ω is the perturbed ground state; the quadratic
  form is written with Q, with errors O((|b| + ω)ε²) (p. 28).
- **Supplied here:** claim (iii), through MMR I's Lemma 3.4, under the conditions ε ⊥ Q, ΛQ, yΛQ.
- **Not written out:** the passage from the conditions ε ⊥ Q, ΛQ, yΛQ of MMR I's Lemma 3.4 to the
  conditions ε ⊥ Q_ω, ΛQ_ω, yΛQ_ω.
- **Note:** MM2000 is not in the paper's bibliography; the chain runs through MMR I only.

### R4. Lan, continuation after blow-up, Rev. Mat. Iberoam. 36 (2020) 957–984 (arXiv:1709.09535 v2)

- **Statement that uses the estimate:** Theorem 1.8 (p. 6).
- **Route, through R3.** Proposition 2.7 (p. 12) is Proposition 3.1 of R3, and Lemma 2.8 (p. 13)
  is Lemma 4.1 of R3; their bounds are used on pp. 17, 20 and 21. The unperturbed side uses
  Theorem 1.1 (p. 2), which is MMR I's Theorems 1.1–1.2.
- **Regime:** p = 5 with the saturating term, as γ → 0.
- **Not written out:** the step of R3, which this paper inherits.

### R5. Lan, exactly k blow-up points, Nonlinearity 30 (2017) 3203–3240 (arXiv:1602.08617 v4)

- **Statement that uses the estimate:** Theorem 1.5 (p. 5), for p slightly above 5.
- **Route, through R2.** Theorem 1.5 follows from Proposition 2.16 (stated p. 9; proved p. 22) and
  the bootstrap of Proposition 2.15 (p. 21). Their bound (2.56) comes from Proposition 3.4, a
  second monotonicity formula (p. 29), whose proof is stated to be the same as that of Lan,
  Comm. Math. Phys. 2016, Section 5 (Remark 3.5, p. 29).
- **Regime:** p ∈ (5, 5 + ε).
- **Not written out:** the perturbation step of R2, which this paper inherits. The result is
  non-quantitative in p, as in R2.

## N. Results not listed, not claimed or not checked

### N1. MM2000, Theorems 1–3: not listed

In MM2000, Proposition 4 is applied in Section 6 (p. 381) to prove the linear Liouville theorem
(Theorem 3); Theorem 3 implies Theorem 1 (the Liouville property near Q, p. 373), and Theorem 2
(asymptotic stability of Q in H¹) is derived from Theorem 1 (p. 345). Claim (iv) also completes
this proof of Theorem 3, and with it the proofs of Theorems 1 and 2 given there; the other steps of
these proofs were not re-checked.

The theorems are not listed as new consequences because Martel and Merle, Math. Ann. 341 (2008)
391–427 (arXiv:0706.1174 v2), report a later proof: the proof of the linear Liouville property was
simplified by Martel, SIAM J. Math. Anal. 38 (2006) 759–781, and extended to every power p > 1
(p. 3), through a dual problem whose underlying linear operator is always nonnegative (pp. 7 and
14). The abstract of the 2006 paper describes a simpler and more general proof of the
classification result of MM2000. The full text of the 2006 paper was not consulted.

### N2. MMR II (arXiv:1204.4624 v2): not claimed

- **Statements that use the estimate:** Theorem 1.3(i) (p. 3), Theorem 1.3(ii) and Theorem 1.4
  (p. 4).
- **Route:** through MMR I (Proposition 2.9 is MMR I's Proposition 3.1, p. 13; Lemma 2.10, p. 14),
  and directly: MMR I's Lemma 3.4 is applied in Proposition 5.1 (p. 29, at p. 35). The display that
  restates it there has misprinted signs in two terms (+15Q⁴ and −20yQ³Q′); the form a few lines
  earlier on p. 35 is correct.
- **Why not claimed:** Lemma 2.11 (p. 15) and Theorem 1.2 (p. 3, used on p. 26) are imported from
  Martel–Merle, Duke Math. J. 115 (2002), including an integrated virial-type bound (2.76) that is
  proved there (p. 16). The full text of that paper was not consulted, so whether it rests on
  MM2000's Proposition 4, and in what form, is not known here. Corollary 1.5 (p. 4) rests on a
  further hypothesis stated there.
- **Also:** Lemma 2.8 (p. 13) adapts a different result of MM2000 (Lemma 17 and Appendix D, not
  Proposition 4); its proof is omitted there.

### N3. Martel–Merle, J. Amer. Math. Soc. 2002, and Duke Math. J. 2002: not checked

Martel–Merle, J. Amer. Math. Soc. 15 (2002) 617–664, and Martel–Merle, Duke Math. J. 115 (2002)
385–408. Their full texts were not consulted, and they are not claimed as consequences.

### N4. Combet–Martel, sharp asymptotics, Bull. Sci. Math. 141 (2017) 20–103 (arXiv:1602.03519 v1): not claimed

- **Statements that use the estimate:** Theorem 1.2 (asymptotics in time) and Theorem 1.3
  (asymptotics in space) (p. 4). Theorem 1.1 is MMR II's.
- **Route, through MM2000's Proposition 4 in penalised form.**
  - Lemma 3.5 (p. 27), a variant of MMR I's Lemma 3.4, is a weighted localised virial estimate on
    y > −B/2. Its proof (pp. 27–28) applies MM2000, Proposition 4, in penalised form and writes
    out the localisation.
  - Lemma 3.5 bounds the main term in the proof of Lemma 3.4(ii), the local energy estimates
    (p. 24; concluded p. 34). The resulting estimate is integrated (p. 42) in the bootstrap of
    Proposition 3.2 (p. 22), which gives Proposition 3.1 (§3.8, p. 45), Theorem 1.2 and the bound
    (1.9) of Theorem 1.3 (p. 61).
- **Regime:** p = 5, with ε ⊥ Q, ΛQ, yΛQ ((2.25), p. 17); the penalised form.
- **Why not claimed:** as stated, for every minimal-mass blow-up solution, Theorems 1.2 and 1.3
  also rest on the uniqueness of the minimal-mass solution, MMR II's Theorem 1.1(iii), which is
  applied on p. 47 to pass from the solution built by compactness to every minimal-mass blow-up
  solution. That result was not checked here (N2).
- **Note:** claim (iii) supplies the input of Lemma 3.5, which C9 uses.

## Papers screened and not selected

The texts are grouped by how fully each was read, from most to least.

**Analysed.** Each text was searched as described under Scope, and the passages found were read.
As far as those passages show, none of these proofs uses the estimate.
- Nguyen, Nonlinearity 2017 (arXiv:1705.07319 v1). It treats the mass-subcritical and
  supercritical cases only; MMR I is cited as background, and the coercivity used is that of L.
- Jin, Lin and Zeng, J. Differential Equations 2019 (arXiv:1804.07664 v1). It treats p > 5 by
  invariant manifolds; MMR I–III are cited as background, and "virial" does not occur.
- Lan and Yuan, preprint 2026 (arXiv:2609.08085 v1). Its functional is controlled by the
  coercivity of L; MMR I supplies the profile and background, and neither "virial" nor the term
  20yQ′Q³ occurs.
- Masaki and Segata, Ann. Inst. H. Poincaré C Anal. Non Linéaire 2017 (arXiv:1602.05331 v1). It
  treats the mass-subcritical equation; works of Martel, Merle and Raphaël and R1 are cited as
  background, and "virial" does not occur.
- Kenig, Martel and Robbiano, Ann. Inst. H. Poincaré C Anal. Non Linéaire 2011 (arXiv:1006.0122
  v1). Its Theorem 2 (blow-up for dispersion-generalised Benjamin–Ono equations near the gKdV case)
  uses the gKdV case only through the linear Liouville property, which it proves near the gKdV
  case by compactness and a contradiction with Theorem 1 of Martel (SIAM J. Math. Anal. 2006). No
  virial estimate is used. The text of the 2006 paper was not consulted.
- Farah, Holmer and Roudenko, Contemp. Math. 2019 (arXiv:1711.03187 v1). Its virial-type
  functional is that of Martel–Merle (Geom. Funct. Anal. 2001), and its lower bound uses the
  coercivity of L; MM2000 and the Annals paper are cited as background only.

**Screened by searching the text** for "virial" and for the references to MM2000, the Annals paper
and MMR I, and reading the lines found:
- Muñoz (arXiv:0912.4725): it treats the powers 2, 3 and 4; its virial lemma follows Martel–Merle,
  Nonlinearity 2005, and the Annals paper is used only for a localisation in an energy coercivity.
- Freire and Muñoz (arXiv:2511.16847): p > 5; its own virial functionals need only L² coercivity.
- Martel and Pilod, modified Benjamin–Ono (arXiv:1605.01837): it states that such a virial identity
  is not available for that equation and uses a different localised identity.
- Garnier (arXiv:1503.08559) and Comech, Cuccagna and Pelinovsky (arXiv:math/0609010): "virial"
  does not occur.
- Koch (arXiv:1404.4591): the only mention is a virial identity argument in the style of Glassey.
- Wu, Liu and Wang, b-family (arXiv:2512.01225): it uses its own virial form.
- Works on the Zakharov–Kuznetsov equation in two and three dimensions (arXiv:1406.3196,
  2005.08518, 1810.05121, 2406.06568, 2407.00300, 2612.06354, 2403.02262): where they use a virial
  positivity, it concerns Zakharov–Kuznetsov operators and is checked numerically or by interval
  arithmetic; none of it is MM2000's Proposition 4.

**Screened by regime or equation only:** Martel–Merle–Tsai 2002; Martel–Merle 2005 (subcritical);
Côte 2006 (subcritical); Côte–Martel–Merle 2011 (supercritical); the Martel–Merle papers on the
quartic equation (2010, 2011, 2013); Martel–Merle–Mizumachi 2009 (BBM equation); Dejak 2006 (KdV
equation with variable bottom); Panthee–Scialom 2012; Semenov 2022 (mKdV equation); and the
numerical, well-posedness and decay papers in the list of citers.

**Full texts not consulted:** Côte, Duke Math. J. 2007, on the L²-critical gKdV equation with given
asymptotic behaviour, the most relevant of these; Laurent–Martel 2003; Fonseca–Linares–Ponce 2002;
Carvajal–Panthee–Scialom 2011 (critical KdV with a time-oscillating nonlinearity); Ding–Wang 2020
and Ding–Lü 2023 (Camassa–Holm equation); Wu–Guo–Wang 2025; Mendoza Martínez 2026; and, as under
N3, Martel–Merle, J. Amer. Math. Soc. 2002 and Duke Math. J. 2002.

## Not determined

Pigott, Proc. Edinburgh Math. Soc. 2015 (mass concentration for the critical gKdV equation). The
full text was not consulted. Its abstract, as recorded by OpenAlex, describes lower bounds on the
mass that concentrates at the blow-up time, proved for H¹ solutions and, by the I-method, for H^s
solutions with 16/17 < s < 1, with a sharper version under an assumed blow-up rate. Nothing in the
abstract points to the virial estimate, but this was not checked.

## Summary

| | Published statement | Uses | Status here |
|---|---|---|---|
| | MM2000, Proposition 4, with (177) and (178) | — | proved (claim (iv)) |
| C1 | Martel–Merle (Ann. of Math. 2002), Theorems 1–2 | H¹ form and penalised form, through Proposition 2 | numerical step replaced (claims (iii) and (iv)) |
| C2 | MMR I, Theorems 1.1–1.2 | Lemma A.2 through Lemma 3.4 | numerical step replaced (claim (iii)) |
| C3 | Martel–Pilod (2026 preprint), Theorem 1.1 | MMR I Lemma 3.4 | numerical step replaced (claim (iii)) |
| C4 | MMR III, Theorem 1.1 | MMR I Lemma 3.4 (Lemma B.1) | numerical step replaced (claim (iii)) |
| C5 | Martel–Pilod (finite-point blow-up), Theorem 1 | MMR I Lemma 3.4 (Lemma 5.2) | numerical step replaced (claim (iii)) |
| C6 | Combet–Martel (multi-bubble), Theorem 1.1 | MMR I Lemma 3.4, per bubble | numerical step replaced (claim (iii)); profile constants not traced |
| C7 | Dodson–Gavrus, Theorems 1.5 and 1.7 | H¹ form, (7.23) | numerical step replaced (claim (iii)); sign of (7.16) read as a slip |
| C8 | Manatova (Trans. Amer. Math. Soc.), Theorem I.1 | penalised form, Proposition A.1 | numerical step replaced (claim (iii)) |
| C9 | Martel–Pilod (flattening), Theorem 1.1 | Combet–Martel 2017 Lemma 3.5 | numerical step replaced (claim (iii)) |
| C10 | Manatova (preprint), Theorem I.1 | Appendix A of C8 | numerical step replaced (claim (iii)) |
| R1 | MMNR, Theorem 1.5 | (3.27), localised and penalised | unlocalised inequality supplied; localisation not written out |
| R2 | Lan (2016), Theorem 1.1 | MMR I Lemmas 3.4 and A.2, p near 5 | p = 5 input supplied; perturbation not written out |
| R3 | Lan (2019), Theorems 1.3–1.4 | MMR I Lemma 3.4, conditions on Q_ω | input for Q supplied; change of conditions not written out |
| R4 | Lan (2020), Theorem 1.8 | through R3 | as R3 |
| R5 | Lan (2017), Theorem 1.5 | through R2 (Section 5) | as R2 |
| N1 | MM2000, Theorems 1–3 | Proposition 4 in the 2000 proof | completed by claim (iv); not listed: later proof by Martel (2006), reported in Martel–Merle (2008) |
| N2 | MMR II, Theorems 1.3–1.4 | MMR I, and Martel–Merle (Duke 2002) | not claimed (Duke 2002 not consulted) |
| N3 | Martel–Merle (J. Amer. Math. Soc. 2002; Duke 2002) | not known | not checked |
| N4 | Combet–Martel (2017), Theorems 1.2–1.3 | penalised form, Lemma 3.5; uniqueness from MMR II | not claimed |
