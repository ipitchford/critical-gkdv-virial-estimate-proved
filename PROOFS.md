# Virial coercivity for the critical gKdV equation: statement and proofs

Claims (i)–(iii) certify Martel–Merle–Raphaël, Acta Math. 212 (2014), Lemma A.2 (arXiv:1204.4625
v1, p. 63), as written there. MMR attribute it to Martel–Merle, J. Math. Pures Appl. 79 (2000),
Proposition 4. Claim (iv) (Section 13) certifies that Proposition 4 itself, exactly as printed in
the journal text, together with the two inequalities (177) and (178) that MM2000 checked in
floating point.

The proof is computer-assisted. The analytic reductions are below (Lemmas 1–9, and Section 13 for
claim (iv)). The finitely many numbers they require are computed in ball arithmetic by
`cert/gkdv_cert.py` and `cert/mm2000_prop4.py` (python-flint/Arb, 128-bit). Floating point is used only to choose step sizes, brackets and the free parameters
(ε, θ). Each such choice is then checked in balls, so it affects efficiency and never validity.

## 0. Theorem

Let Q(y) = 3^{1/4} sech^{1/2}(2y), so that Q'' − Q + Q^5 = 0. Let ΛQ = Q/2 + yQ' and

  H = −3∂² + V,  V = 1 − 5Q^4 + 20 y Q' Q^3 = 1 − 15 sech²(2y) − 60 y sech²(2y) tanh(2y),

so that (Hv, v) = ∫ (3v_y² + v² − 5Q^4 v² + 20 y Q' Q^3 v²) on H¹(ℝ). Write f₁ = Q (even) and
f₂ = yΛQ (odd).

**Theorem.**

(i) σ_ess(H) = [1, ∞). H has exactly two negative eigenvalues, one in each parity sector. Both are
simple, and they satisfy
  −10.620154697334 < λ_even < −10.620154697314,
  −0.886516784252 < λ_odd < −0.886516784232.
The number 0 is not an eigenvalue of H.

(ii) For every v ∈ H¹(ℝ) with (v, Q) = (v, yΛQ) = 0,
  (Hv, v) ≥ μ₀ ‖v‖²,  μ₀ = 17/100.
The best constant μ* = inf{(Hv,v)/‖v‖² : v ≠ 0, v ⊥ Q, yΛQ} satisfies
0.1737822113 ≤ μ* < 0.1737822114. So the bound also holds with μ₀ = 0.1737822113, and it fails for
every μ₀ ≥ 0.1737822114.

(iii) (H¹ form) For the same v,
  (Hv, v) ≥ μ₁ (‖v_y‖² + ‖v‖²),  μ₁ = 1020/39547 = 0.0257920…

(MMR Lemma A.2) For every v ∈ H¹(ℝ),
  (Hv, v) ≥ μ (‖v_y‖² + ‖v‖²) − μ⁻¹ (v, yΛQ)² − μ⁻¹ (v, Q)²,  μ = 29/2000 = 0.0145.

(iv) (MM2000 Proposition 4, as printed) Let L = −∂² + 1 − 5Q⁴. For every w ∈ H¹(ℝ) with
(w, Q) = (w, yΛQ) = 0,
  −((Lw)_y, yw) = ½(Hw, w) ≥ (1/10)(Lw, w).
The sharp constant in place of 1/10 lies in [0.1664369768, 0.1664369769). Section 13 states and
proves this, together with MM2000's numerical inequalities (176)–(178).

## 1. Exact model

Put T = tanh(2y). Then exactly T' = 2(1 − T²), Q' = −TQ and Q^4 = 3(1 − T²), so

  V = 1 − 15(1 − T²)(1 + 4yT),  ΛQ = Q(1/2 − yT),  f₂ = yQ(1/2 − yT).

Every coefficient below is a polynomial in (y, T, Q) with rational coefficients (`cert/model.py`).
T and Q are never integrated as ODE states. They are evaluated in closed form as arb Taylor series,
using E = e^{−4y}:

  T = (1 − E)/(1 + E),  Q = 3^{1/4} √2 e^{−y} (1 + E)^{−1/2}.

These formulas are valid for all real y. The certificate checks them against Arb's tanh and sech at
y = 0.7 and y = 30, including first derivatives.

For control (c) only, the p-analogue is used: a = (p−1)/2, k = (p+1)/2,
Q_p = k^{1/(p−1)} sech^{2/(p−1)}(ay), T = tanh(ay), V_p = 1 − pk(1 − T²)(1 + 2ayT), which equals
1 − pQ_p^{p−1} + p(p−1) y Q_p' Q_p^{p−2}, and f₂ = yQ_p(2/(p−1) − yT). At p = 5 this is the operator
above.

## 2. Parity reduction (Lemma 1)

V is even, so H commutes with the reflection v(y) ↦ v(−y). Split v ∈ H¹ as v = v_e + v_o. The cross
terms of the form and of the L² product are integrals of odd functions, so they vanish:
(Hv,v) = (Hv_e,v_e) + (Hv_o,v_o) and ‖v‖² = ‖v_e‖² + ‖v_o‖². Since Q is even and yΛQ is odd,
(v,Q) = (v_e,Q) and (v,yΛQ) = (v_o,yΛQ).

Hence (ii) is equivalent to two separate statements:
- (Hw,w) ≥ μ₀‖w‖² for even w ⊥ Q;
- (Hw,w) ≥ μ₀‖w‖² for odd w ⊥ yΛQ.

The map U w = √2 w|_(0,∞) is unitary from the even (odd) subspace of L²(ℝ) onto L²(0,∞). It
carries H restricted to that subspace to the half-line operator A = −3d² + V with Neumann
condition u'(0) = 0 (Dirichlet condition u(0) = 0). The form domains are H¹(0,∞) and H¹₀(0,∞). For
E in the resolvent set and f of the given parity,

  ((H − E)⁻¹ f, f)_{L²(ℝ)} = 2 ∫₀^∞ g f,  where (A − E) g = f|_(0,∞) on the half-line.   (2.1)

V − 1 is bounded and tends to 0 at infinity: |V − 1| ≤ 60 e^{−4|y|}(1 + 4|y|). It is therefore
relatively compact with respect to −3∂² + 1, and Weyl's theorem gives σ_ess(H) = σ_ess(A) = [1, ∞).
Below 1 the spectrum consists of isolated eigenvalues of finite multiplicity. In each half-line
sector they are simple, because the boundary condition at 0 fixes the ODE solution up to a factor.
For E < 1, N_s(E) denotes the number of eigenvalues of the sector operator in (−∞, E).

## 3. Tail facts (Lemma 2)

Here c₂ = 3 for H (c₂ = 1 for the control operator L = −d² + 1 − 5Q^4).

(a) **Growth.** Suppose V − E > 0 on [R, ∞) and u is a solution of c₂u'' = (V − E)u with
u(R)u'(R) > 0, say u(R), u'(R) > 0. While u > 0 we have u'' > 0, so u' ≥ u'(R) > 0. Hence u has no
zero on [R, ∞) and u(y) ≥ u(R) + u'(R)(y − R). In particular u ∉ L².

(b) **Potential tail.** For y ≥ R > 0, 0 ≤ 1 − V = 15 sech²(2y)(1 + 4y tanh 2y) ≤ 60 e^{−4y}(1 + 4y).
The right side is decreasing, so

  sup_{y ≥ R} |1 − V(y)| ≤ δ_V(R) := 60 e^{−4R}(1 + 4R).

For general p, δ_V(R) = 4pk e^{−2aR}(1 + 2aR). For L, δ_V(R) = 4pk e^{−2aR}.

(c) **Forcing tails.** sech x ≤ 2e^{−x} gives Q ≤ C_Q e^{−y} with C_Q = k^{1/(p−1)} 2^{2/(p−1)}
(= 3^{1/4}√2 at p = 5). For y ≥ R:
- |f₁(y)| ≤ σ e^{−ν_f(y−R)} with σ = C_Q e^{−R} and ν_f = 1.
- For R ≥ max(2/(p−1), 2), |f₂| = yQ|2/(p−1) − yT| ≤ y²Q. Using (y/R)² ≤ e^{2(y−R)/R}, this gives
  |f₂(y)| ≤ σ e^{−ν_f(y−R)} with σ = C_Q R² e^{−R} and ν_f = 1 − 2/R.

## 4. Counting lemma (Lemma 3)

Let E < 1. Let u solve c₂u'' = (V − E)u on [0, ∞) with u(0) = 1, u'(0) = 0 (Neumann) or u(0) = 0,
u'(0) = 1 (Dirichlet). Suppose that for some R > 0:
- V − E > 0 on [R, ∞);
- u(R)u'(R) > 0;
- u has exactly k zeros in (0, R].

Then:
- (a) u has no zero in [R, ∞), and E is not an eigenvalue of the sector operator.
- (b) N_s(E) = k.

*Proof.* (a) is Lemma 2(a): the only L² solutions satisfying the boundary condition are multiples
of u.

(b) Zeros of a nontrivial solution are simple. Let 0 = z₀ < z₁ < … < z_k be the zeros, with z₀ = 0
included in both cases.

*At least k.* For i = 1..k put φ_i = u·1_[z_{i−1}, z_i]. Each φ_i lies in the form domain: φ_i is
continuous, vanishes at the cut points, and vanishes at 0 in the Dirichlet case. Integration by
parts on [z_{i−1}, z_i] gives a(φ_i) = E‖φ_i‖². The boundary terms vanish because u(z_i) = 0, and at
0 because u(0) = 0 or u'(0) = 0. The supports are essentially disjoint, so a(φ) = E‖φ‖² on
F = span{φ_i}, which has dimension k.

Suppose N_s(E) ≤ k − 1. Then some φ ∈ F \ {0} is orthogonal to Ran 1_(−∞,E)(A). For that φ,
0 = a(φ) − E‖φ‖² = ∫_[E,∞) (λ − E) dμ_φ(λ), so μ_φ is concentrated at E and Aφ = Eφ. But φ ≡ 0 on
(z_k, ∞), so by uniqueness for the ODE φ ≡ 0, a contradiction.

*At most k.* Suppose N_s(E) ≥ k + 1. The span G of k + 1 eigenfunctions with eigenvalues below E
satisfies a(φ) < E‖φ‖² on G \ {0}. Choose φ ∈ G \ {0} with φ(z_i) = 0 for i = 1..k; these are k
linear conditions. On each interval I_i = (z_{i−1}, z_i), and on I_{k+1} = (z_k, Y), u has no
interior zero. There Picone's identity holds, with ψ = φ/u:

  c₂|φ'|² + (V − E)φ² = c₂ u² |ψ'|² + c₂ (φ² u'/u)'.

The boundary terms are handled as follows:
- At each z_i (i ≥ 1), and at 0 in the Dirichlet case, φ vanishes, so φ(y)² ≤ |y − z| ∫|φ'|², while
  |u(y)| ≥ c|y − z| near the simple zero z. Hence φ²u'/u → 0.
- At 0 in the Neumann case, u'(0) = 0.
- At Y ≥ R, u u' > 0 by Lemma 2(a), so the boundary term is ≥ 0.

Summing over the intervals and letting Y → ∞ gives a(φ) − E‖φ‖² ≥ 0, a contradiction. ∎

## 5. Weinstein criterion (Lemma 4)

Let A be self-adjoint with form a, 0 ∈ ρ(A), and f ∈ ℋ.

(a) If dim Ran 1_(−∞,0)(A) ≤ 1 and (A⁻¹f, f) < 0, then a(v) ≥ 0 for every v in the form domain with
(v, f) = 0.

(b) If dim Ran 1_(−∞,0)(A) = 1 and (A⁻¹f, f) > 0, then some v ∈ D(A) with (v, f) = 0 has
(Av, v) < 0.

*Proof.* (a) Let h = A⁻¹f. Then a(h) = (f, A⁻¹f) < 0, and for v ⊥ f, a(v, h) = (v, f) = 0. If
a(v) < 0, then v and h are independent, since v = λh would give (v, f) = λ(A⁻¹f, f) ≠ 0. So a is
negative definite on span{v, h}, which has dimension 2. Some nonzero element of that span is
orthogonal to the one-dimensional space Ran 1_(−∞,0)(A), and it has a ≥ 0, a contradiction.

(b) Let Ae₁ = λ₁e₁ with λ₁ < 0 and ‖e₁‖ = 1. Put v = e₁ − α A⁻¹f with α = (e₁, f)/(A⁻¹f, f), so
that (v, f) = 0. Then

  (Av, v) = λ₁ − 2α(e₁, f) + α²(A⁻¹f, f) = λ₁ − (e₁, f)²/(A⁻¹f, f) < 0. ∎

The certificate applies Lemma 4 with A = (sector operator) − E and f = f₁ (even) or f₂ (odd). The
hypothesis dim Ran 1_(−∞,0) = N_s(E) = 1 and the condition 0 ∈ ρ(A) come from Lemma 3. The scalar
(A⁻¹f, f) is F_s(E) in (2.1).

## 6. The Weinstein scalar (Lemmas 5 and 6)

Fix a sector, E < 1 that is not an eigenvalue, and the forcing f. Let:
- u be as in Lemma 3;
- w solve c₂w'' = (V − E)w − f with w(0) = w'(0) = 0;
- I_u(y) = ∫₀^y uf and I_w(y) = ∫₀^y wf.

Let g ∈ L²(0, ∞) be the solution of (A − E)g = f, where A is the sector operator.

*Regularity and decay of g.* Since g ∈ D(A), it lies in the form domain, so g ∈ H¹(0, ∞), and
c₂(g', φ') + ((V − E)g, φ) = (f, φ) for every φ in the form domain. Taking φ ∈ C_c^∞(0, ∞) shows
that the distributional derivative of c₂g' is (V − E)g − f. This function is continuous, because V,
f and g ∈ H¹ are, and it lies in L², because V is bounded. Hence g ∈ C²[0, ∞), the equation
c₂g'' = (V − E)g − f holds pointwise, and g' ∈ H¹(0, ∞). Every h ∈ H¹(0, ∞) tends to 0 at
infinity: h(Y)² − h(y)² = 2∫_y^Y hh' with hh' ∈ L¹, so h² has a limit at infinity, and the limit
is 0 because h ∈ L². Applied to h = g and h = g', this gives

  g(y) → 0 and g'(y) → 0 as y → ∞,   (6.1)

and in particular g is bounded. In the Dirichlet sector g(0) = 0 because g ∈ H¹₀(0, ∞). In the
Neumann sector, integrating by parts in the form identity with φ ∈ H¹(0, ∞) of compact support and
φ(0) = 1 leaves c₂g'(0) = 0. So g satisfies the condition at 0, and g = w + c*u on [0, ∞) for one
number c*: c* = g(0) in the even sector, c* = g'(0) in the odd sector. Lemmas 5 and 6 use (6.1)
and the boundedness of g, f and V; the exponential decay of f and 1 − V enters through Lemma 2.

**Lemma 5 (the constant c*).** Fix R. Define:

| Quantity | Definition |
|---|---|
| κ | √((1 − E)/c₂) |
| κ₁² | (1 − E − δ_V(R))/c₂, assumed > 0 |
| ν | a number with 0 < ν < κ₁ and ν ≤ ν_f (the code uses ν = κ₁/2) |
| D | u'(R) + κu(R), assumed ≠ 0 |
| P | w'(R) + κw(R) |
| G₀ | \|w u' − w' u\|(R)/\|D\| |
| ρ | \|u(R)\|/\|D\| |
| Z_f | σ/(c₂(κ + ν_f)) |
| ε_V | δ_V/(c₂(κ + ν)) |
| S_ν | σ/(c₂(κ₁² − ν²)) |

If ε_V ρ < 1, then

  c* ∈ (−P + [−Z̄, Z̄])/D,  Z̄ = (Z_f + ε_V(G₀ + S_ν))/(1 − ε_V ρ),

and |g(y)| ≤ A e^{−ν(y−R)} on [R, ∞) with A = max(|g(R)|, S_ν).

*Proof.* Let z = g' + κg. Then z' − κz = g'' − κ²g = −((1 − V)g + f)/c₂, so
(z e^{−κy})' = −e^{−κy}((1 − V)g + f)/c₂. Integrate over [R, Y] and let Y → ∞: z(Y)e^{−κY} → 0,
because z → 0 by (6.1) and κ > 0, and the integral converges absolutely, because (1 − V)g + f is
bounded. Hence

  z(R) = c₂⁻¹ ∫_R^∞ e^{−κ(s−R)} ((1 − V)g + f) ds.

*Comparison.* Let φ = A e^{−ν(y−R)} and ψ = φ ∓ g. Since V − E ≥ c₂κ₁² on [R, ∞) and
|f| ≤ σe^{−ν(y−R)} there,

  c₂ψ'' − (V − E)ψ ≤ c₂(ν² − κ₁²)φ + |f| ≤ e^{−ν(y−R)}(σ − c₂(κ₁² − ν²)A) ≤ 0.

Also ψ ∈ C², ψ(R) ≥ 0 because A ≥ |g(R)|, and ψ → 0 at infinity by (6.1). So if ψ took a negative
value on (R, ∞), it would attain a negative minimum at an interior point y*, where
0 ≤ c₂ψ''(y*) ≤ (V − E)ψ(y*) < 0, which is impossible. Hence |g| ≤ φ.

*Bound on z(R).* Therefore |z(R)| ≤ Z_f + ε_V A ≤ Z_f + ε_V(|g(R)| + S_ν). Writing c* = (z(R) − P)/D
gives g(R) = (wu' − w'u + u z(R))/D. So |g(R)| ≤ G₀ + ρ|z(R)|, and solving for |z(R)| gives
|z(R)| ≤ Z̄. ∎

**Lemma 6 (the scalar).**

  F_s(E) = 2(I_w(R) + c* I_u(R) + τ),  |τ| ≤ Aσ/(ν + ν_f),

where A is bounded using the ball for c*. This follows from (2.1), g = w + c*u on [0, R], and the
bounds of Lemma 5 for |g| and Lemma 2(c) for |f| on [R, ∞).

## 7. Validated integration and zero counting (Lemma 7)

`cert/vode1d.py` integrates u, u', w, w', I_u and I_w over exact dyadic steps [t, t + h]. Each step
is valid for every initial value in the input ball:

1. **Taylor coefficients.** Coefficients c₀..c_N (N = 26) at t come from Picard iteration on arb
   Taylor series. The closed-form coefficient series are recomputed at each step. A guard refuses
   any series known to fewer than N + 1 terms. This rules out python-flint's silent truncation of
   a series created at a smaller `ctx.cap`.
2. **A-priori box.** A box B is accepted when x(t) + [0,h]·G([t,t+h], B) ⊆ B is verified, where
   G is the right side of the system x' = G(s, x). Then the solution from every initial value in
   the enclosure of x(t) exists on [t, t+h] and stays in B. *Proof.* G is affine in x, and its
   coefficients are polynomials in (s, T(s), Q(s)), hence continuous; so one can choose a
   Lipschitz bound 0 < ℓ < ∞, with |G(s, x) − G(s, x̃)|∞ ≤ ℓ|x − x̃|∞ for s ∈ [t, t+h] and all
   states x, x̃. (The quadratures of Lemma 9 and of part (iv) have G independent of x; any ℓ > 0
   is then a Lipschitz bound, and the argument applies to them unchanged.)
   The ball-arithmetic enclosure G([t,t+h], B) contains G(s, x) for every s ∈ [t, t+h] and x ∈ B.
   Fix x₀ in the enclosure of x(t), and let X be the set of continuous maps [t, t+h] → B with the
   Bielecki norm ‖x‖_β = max_s e^{−β(s−t)}|x(s)|∞, β = 2ℓ; X is complete, because B is closed.
   Put (Px)(s) = x₀ + ∫_t^s G(σ, x(σ)) dσ. For x ∈ X, each component of the integrand lies in the
   corresponding component of G([t,t+h], B), an interval, so the integral lies in
   (s − t)·G([t,t+h], B) ⊆ [0,h]·G([t,t+h], B), and the verified inclusion gives (Px)(s) ∈ B;
   thus P maps X into itself. For x, x̃ ∈ X,

     |(Px)(s) − (Px̃)(s)|∞ ≤ ℓ ∫_t^s e^{β(σ−t)} dσ ‖x − x̃‖_β ≤ (ℓ/β) e^{β(s−t)} ‖x − x̃‖_β,

   so ‖Px − Px̃‖_β ≤ ½‖x − x̃‖_β. By the contraction mapping theorem P has a fixed point in X,
   which is a solution of x' = G(s, x), x(t) = x₀, on [t, t+h] with values in B. Since G is
   Lipschitz in x, this initial value problem has only one solution, so the solution from x₀ stays
   in B on [t, t+h].
3. **Remainder.** The Lagrange remainder c_{N+1}(ξ, x(ξ)) h^{N+1} is enclosed by the (N+1)-th
   Taylor coefficient computed with time ball [t, t+h] and state ball B. The enclosure of the state
   over the whole step is Σ c_j [0,h]^j + c_{N+1}([t,t+h], B)[0,h]^{N+1}.

**Zero counting.** On each step, using the step enclosures of u and u':
- if u is sign-definite, the step has no zero;
- if u' is sign-definite and u has strict opposite signs at the ends, the step has exactly one
  zero, and it is simple;
- if u' is sign-definite and u has the same strict sign at both ends, the step has no zero;
- the Dirichlet start u(0) = 0 is excluded, since zeros are counted on (0, R];
- anything else stops the certificate with an error.

At the end point R the certificate verifies V − E > 0 on [R, ∞), via 1 − E − δ_V(R) > 0, and
u(R)u'(R) > 0. These are the hypotheses of Lemma 3.

## 8. Explicit integrals and the potential bound (Lemmas 8 and 9)

**Lemma 8 (potential).** sup_ℝ (1 − V) ∈ [17.603459963, 17.603460064]. Hence

  V ≥ −M on ℝ, with W̄ = 35207/2000 ≥ sup(1 − V) and M = W̄ − 1 = 33207/2000.

The bound comes from an interval branch-and-bound on [0, 3]. The upper bound used is the exact
maximum of the leaf upper bounds; the float heap key only orders the work. Lemma 2(b) covers
[3, ∞) with δ_V(3) < 0.0049. V is even.

**Lemma 9 (integrals).** For f ∈ {Q, yΛQ, yQ}, the certificate encloses ‖f‖², ‖f'‖², ‖Hf‖² and
(Hf, f) on ℝ:
- ∫₀^30 is integrated as an ODE state with the integrator of Lemma 7.
- Each of f, f' and Hf is a (y, T, Q)-polynomial with exactly one factor Q per monomial. So
  |·| ≤ Q b(y), where b sums the absolute coefficients, with |T| ≤ 1 and y ≥ 0.
- The tail is then bounded by C_Q² e^{−2R} Σ_m b_m J(m, 2, R), where
  J(m, λ, R) = ∫_R^∞ y^m e^{−λ(y−R)} dy = Σ_l m!/(m−l)! R^{m−l} λ^{−l−1} exactly.
- The integrands are even, so the whole-line value is twice the half-line value.

## 9. Proof of the theorem

**(i)** σ_ess = [1, ∞) by Section 2. At E = 0 the certificate finds:
- exactly one zero of u on (0, 30] in each sector;
- V > 0 on [30, ∞) and u u' > 0 at 30.

By Lemma 3, N_even(0) = N_odd(0) = 1 and 0 is not an eigenvalue. The eigenvalue brackets come from
N(E_lo) = 0 and N(E_hi) = 1, with E_lo not an eigenvalue by Lemma 3(a). The bracket ends are the
exact rationals in `cert/expected/gkdv_full.json`. The even eigenfunction is the even extension of
the Neumann solution, and likewise for the odd one.

**(ii)** At E = μ₀ = 17/100, N_even = N_odd = 1 and μ₀ is not an eigenvalue (Lemma 3). The
certified scalars are

  F_even(μ₀) = ((H − μ₀)⁻¹Q, Q) ∈ [−0.1935887858568937512 ± 7.1e−20] < 0,
  F_odd(μ₀) = ((H − μ₀)⁻¹yΛQ, yΛQ) ∈ [−0.005665905715786 ± 5.8e−16] < 0.

Lemma 4(a) in each sector, with Lemma 1, gives (ii).

**Sharp bracket.** Let a = 0.1737822113 and b = 0.1737822114.
- The odd sector has N = 1 at a and at b, with F_odd(a) ∈ [−1.09929e−10 ± 6.3e−16] < 0 and
  F_odd(b) ∈ [3.9721e−11 ± 5.6e−16] > 0.
- The even sector has N = 1 at b, with F_even(b) ∈ [−0.1933972162 ± 2.5e−11] < 0.

Lemma 4(a) gives (Hw,w) ≥ b‖w‖² ≥ a‖w‖² for even w ⊥ Q, and (Hw,w) ≥ a‖w‖² for odd w ⊥ yΛQ, so
μ* ≥ a. Lemma 4(b) at b gives an odd v ⊥ yΛQ with (Hv,v) < b‖v‖². This v is also ⊥ Q by parity,
so μ* < b.

**(iii), H¹ form.** Let w ⊥ Q, yΛQ and θ ∈ [0, 1]. Since (Hw,w) ≥ 3‖w'‖² − M‖w‖² and
(Hw,w) ≥ μ₀‖w‖²,

  (Hw,w) ≥ θ(3‖w'‖² − M‖w‖²) + (1 − θ)μ₀‖w‖².

The choice θ = μ₀/(3 + μ₀ + M) makes both coefficients equal to

  μ₁ = 3μ₀/(3 + μ₀ + M) = 1020/39547.

**(iii), general v.** Write v = w + z with z = a₁f₁ + a₂f₂, a_i = (v, f_i)/‖f_i‖² and w ⊥ f₁, f₂.
By parity:
- (f₁, f₂) = (f₁', f₂') = (Hf₁, f₂) = 0;
- P⊥Hf₁ is even and P⊥Hf₂ is odd, where P⊥ is the orthogonal projection onto {f₁, f₂}^⊥;
- ‖P⊥Hf_i‖² = ‖Hf_i‖² − (Hf_i, f_i)²/‖f_i‖².

Fix ε ∈ (0, μ₀) and θ > 0. Running the interpolation above with μ₀ − ε and M + ε gives

  (Hw,w) ≥ m |w|²_{H¹} + ε‖w‖²,  m = 3(μ₀ − ε)/(3 + μ₀ + M).

Then (v = w + z):
- (Hv,v) = (Hw,w) + 2(w, P⊥Hz) + (Hz,z), and 2|(w, P⊥Hz)| ≤ ε‖w‖² + ε⁻¹‖P⊥Hz‖².
- |w|²_{H¹} ≥ |v|²_{H¹}/(1 + θ) − |z|²_{H¹}/θ.
- The parity relations make |z|²_{H¹}, (Hz,z) and ‖P⊥Hz‖² diagonal in (a₁, a₂).

Together these give

  (Hv,v) ≥ μ₂ |v|²_{H¹} − K₁(v,Q)² − K₂(v,yΛQ)²,
  μ₂ = m/(1 + θ),
  K_i = [ (m/θ)|f_i|²_{H¹} + ε⁻¹‖P⊥Hf_i‖² − (Hf_i, f_i) ] / ‖f_i‖⁴.

With ε = 731/10000 and θ = 11/1000:
- m = 2907/197735 ≈ 0.0147015;
- μ₂ = 193800/13327339 ≈ 0.0145415;
- K₁ ∈ [68.72810731 ± 5e−9] and K₂ ∈ [68.02362474 ± 3e−9], both in balls.

Since μ = 29/2000 ≤ min(μ₂, 1/K₁, 1/K₂) (certified; 1/μ = 68.97 ≥ K_i), Lemma A.2 holds with
μ = 29/2000. ∎

## 10. What is computed and what is proved

| Item | How it is established |
|---|---|
| σ_ess = [1,∞), parity reduction, Lemmas 2–6, 8, 9 as statements | analytic proofs above |
| zero counts of u at E ∈ {0, 17/100, a, b, bracket ends} | ball arithmetic (Lemma 7) |
| tail hypotheses at R (V − E > 0, uu' > 0, D ≠ 0, ε_Vρ < 1) | ball arithmetic |
| F_s(E) enclosures and their signs | ball arithmetic (Lemmas 5–6) |
| sup(1 − V) ≤ W̄ | interval branch-and-bound (Lemma 8) |
| ‖f‖², ‖f'‖², ‖Hf‖², (Hf,f) | ball arithmetic (Lemma 9) |
| μ₁, m, μ₂ | exact rational formulas |
| K₁, K₂, and μ ≤ min(μ₂, 1/K_i) | ball arithmetic |
| choice of μ₀, ε, θ, brackets | float heuristics, then checked in balls |

## 11. Constants

| Constant | Value |
|---|---|
| μ₀ | 17/100 |
| μ* | ∈ [0.1737822113, 0.1737822114) |
| λ_even | ∈ (−10.620154697334, −10.620154697314) |
| λ_odd | ∈ (−0.886516784252, −0.886516784232) |
| ((H)⁻¹Q, Q) | ∈ [−0.201743176535348 ± 2.0e−16] |
| ((H)⁻¹yΛQ, yΛQ) | ∈ [−0.278922701243274 ± 5.6e−16] |
| sup(1 − V), W̄, M | ∈ [17.603459963, 17.603460064]; W̄ = 35207/2000; M = 33207/2000 |
| μ₁ | 1020/39547 ≈ 0.025792 |
| ε, θ | 731/10000, 11/1000 |
| m, μ₂ | 2907/197735 ≈ 0.0147015; 193800/13327339 ≈ 0.0145415 |
| ‖Q‖², ‖Q'‖², ‖HQ‖², (HQ,Q) | 2.72069904635133, 1.36034952317566, 306.871214696706, −27.2069904635133 (each ±3e−13 or better; ‖Q‖² = √3π/2 and (HQ,Q) = −10‖Q‖² exactly) |
| ‖yΛQ‖², ‖(yΛQ)'‖², ‖H yΛQ‖², (H yΛQ, yΛQ) | 3.00765994466029, 1.45311753014368, 57.856028759928, 6.21816965806646 (±9e−13 or better) |
| ‖P⊥HQ‖², ‖P⊥H yΛQ‖² | 34.80131006, 45.00030883 (±2e−9) |
| K₁, K₂ | 68.72810731, 68.02362474 (±5e−9) |
| μ (MMR Lemma A.2) | 29/2000 = 0.0145 |
| C_Q | 3^{1/4}√2 |
| δ_V(30) | 60e^{−120}·121 < 6e−49 |
| R | 30 (scalars and integrals); eigenvalue passes stop at the first certified tail point |
| arb precision, Taylor order | 128 bits, 26 |

## 12. Controls run by the certificate

Positive controls, which must pass:
- ‖Q‖² = √3π/2, ‖Q'‖² = ‖Q‖²/2 and (HQ,Q) = −10‖Q‖² (Pohozaev).
- The closed-form T and Q series agree with Arb's tanh and sech.
- For L = −∂² + 1 − 5Q^4:
  - the counts at −8 ∓ 10⁻⁶ (even) and at 0 ∓ 10⁻⁶ (odd) are 0 and 1, detecting the exact
    eigenvalues −8 (eigenfunction Q³) and 0 (eigenfunction Q');
  - the scalar machinery recovers the exact (L⁻¹Q, Q) = 0 and g(0) = −3^{1/4}/4, from
    L(ΛQ) = −2Q.

Negative controls, which must exit 1 (`cert/run_all.sh`):
- **(a)** μ₀ = 1/5: F_odd(1/5) ∈ [0.03897860065927 ± 3.2e−15] > 0 with N_odd = 1. Lemma 4(b)
  gives a violating odd direction.
- **(b)** Constraint Q dropped: v = Q is even, so v ⊥ yΛQ, and (Hv,v)/‖v‖² ∈ [−10.0000000000 ± 1e−15].
- **(b)** Constraint yΛQ dropped: v = yQ is odd, so v ⊥ Q, and (Hv,v)/‖v‖² ∈ [−0.546332740671 ± 1.5e−13].
- **(c)** p = 15/2, μ₀ = 0: F_even ∈ [0.00142893149793865 ± 4e−18] > 0 and F_odd ∈ [0.012458126244359 ± 4.6e−16] > 0,
  with N = 1 in each sector.

## 13. Claim (iv): MM2000 Proposition 4 as printed

This section is self-contained, apart from the general Lemmas 1–7 and 9, which it applies to a new
operator. The code is `cert/mm2000_prop4.py`. It reuses the shooting, scalar and integration
routines of `cert/gkdv_cert.py` unchanged and adds the operator through a subclass of
`model.Model` (`model.py` itself is unchanged).

### 13.1 Statement

MM2000, Section 5, Proposition 4 states that if w ∈ H¹(ℝ) satisfies (w, Q) = (w, y(Q/2 + yQ_y)) = 0,
then H(w, w) ≥ (1/10)(Lw, w). Here L = −∂² + 1 − 5Q⁴, and H(w, w) := −((Lw)_y, yw) (MM2000 Lemma 12).
To avoid a clash with this file's H, MM2000's form is written H_MM below. On H¹ it is read as the
continuous quadratic form of 13.2. Note y(Q/2 + yQ_y) = yΛQ = f₂.

**Theorem (iv).**
- (a) Proposition 4 holds as printed.
- (b) MM2000's numerical inequalities hold, where φ₁ = L̃₁⁻¹Q and φ₂ = L̃₁⁻¹(yΛQ):
  - (176) H̃(Q³, Q³) ∈ [−13.0593554224864 ± 3.2e−14] < 0;
  - (177) (Q³, Q)²/H̃(Q³, Q³) ∈ [−0.689161119277240 ± 6.2e−17] < (φ₁, Q) ∈
    [−0.485571267160231 ± 3.9e−16] < 0;
  - (178) (φ₂, yΛQ) ∈ [−0.25437259848206 ± 5.1e−15] < 0.
- (c) L̃₁ has σ_ess = [2/5, ∞) and exactly two negative eigenvalues: an even one in
  (−4.6344179980064, −4.6344179979984) and an odd one in (−0.46660148093, −0.466601480922).
  The number 0 is not an eigenvalue.
- (d) Let κ* = sup{κ : H_MM(w, w) ≥ κ(Lw, w) for all w ∈ H¹ with w ⊥ Q, yΛQ}. Then
  0.1664369768 ≤ κ* < 0.1664369769.

### 13.2 Operator identities

For w ∈ 𝒮(ℝ), integration by parts gives

  −((Lw)_y, yw) = (Lw, w) + ∫ Lw · y w_y
               = (3/2)‖w_y‖² + ½‖w‖² − (5/2)∫Q⁴w² + 10∫yQ³Q_y w² = (L₁w, w),
  L₁ = −(3/2)∂² + ½ − (5/2)Q⁴ + 10yQ³Q_y.

The right-hand side is continuous on H¹, since yQ³Q_y is bounded, and this is how H_MM is read on H¹.

**Misprint in MM2000.** Lemma 12 prints the last equality as "= −(L₁w, w)". That sign is a
misprint. The expression before it, (3/2)(Lw,w) − ∫w² + 10∫Q³(Q/2 + yQ_y)w², expands to +(L₁w, w).
The proof of Lemma 12 on the next page (journal p. 375) writes H(w₁, w₁) = (L₁w₁, w₁), and
Appendix C also uses the + sign: H̃ = H − (1/10)(L·,·) = (L̃₁·,·). The misprint was checked on the
printed page (journal p. 374) and does not affect Proposition 4.

With T = tanh 2y we have exactly Q⁴ = 3(1 − T²), Q_y = −TQ and yQ³Q_y = −3yT(1 − T²). So:

| Operator | Value |
|---|---|
| L | −∂² + 1 − 15(1 − T²) |
| L₁ | −(3/2)∂² + ½ − (15/2)(1 − T²)(1 + 4yT) = H/2 |
| L̃₁ := L₁ − L/10 | −(7/5)∂² + 2/5 − 2Q⁴ + 10yQ³Q_y (MM2000, Appendix C) |
| B := (5/2)L̃₁ = (5/4)(H − L/5) | −(7/2)∂² + V_B,  V_B = 1 − 15(1 − T²)(1 + 5yT) |

The certificate checks the four identities L₁ = H/2, L̃₁ = L₁ − L/10, B = (5/2)L̃₁ and
B = (H − L/5)/(1 − 1/5) exactly. It compares the coefficients of ∂² and the potentials as
polynomials in (y, T) with rational coefficients. Since y and tanh 2y are algebraically
independent, this equals the identity of functions. Hence, for w ∈ H¹,

  H_MM(w, w) − (1/10)(Lw, w) = (L̃₁w, w) = (2/5) b(w),  b(w) = (7/2)‖w_y‖² + ∫V_B w².   (13.1)

So Proposition 4 is equivalent to: b(w) ≥ 0 for every w ∈ H¹ with w ⊥ Q, yΛQ.

**Scaling for other constants.** For κ ≥ 0 put c = 2κ < 1. Then
H_MM − κL = ½(H − cL) = ((1 − c)/2)B_c, where

  B_c = (H − cL)/(1 − c) = −c₂∂² + V_c,  c₂ = (3 − c)/(1 − c),
  V_c = 1 − 15(1 − T²)(1 + β_c yT),  β_c = 4/(1 − c).

So B_{1/5} = B, with c₂ = 7/2 and β = 5. Since (1 − c)/2 > 0, the bound H_MM ≥ κL on the
constraint set is equivalent to B_c ≥ 0 there. B_c is normalised so that its potential tends to
1, and its essential spectrum is [1, ∞) as for H.

### 13.3 Tail bound and validity of Lemmas 1–7, 9 for B_c

V_c is even and continuous. For y ≥ 0,
0 ≤ 1 − V_c(y) = 15 sech²(2y)(1 + β_c y tanh 2y) ≤ φ_c(y) := 60 e^{−4y}(1 + β_c y).
Since φ_c'(y) = 60 e^{−4y}(β_c − 4 − 4β_c y), φ_c decreases exactly for y > R_c := (β_c − 4)/(4β_c).
Hence, for every R ≥ 0,

  sup_{y ≥ R} |1 − V_c(y)| ≤ δ_c(R) := 60 e^{−4R'}(1 + β_c R'),  R' = max(R, R_c).

At c = 1/5 this is δ(R) = 60 e^{−4R}(1 + 5R), decreasing for R > 1/20, with δ(30) < 7e−49. At
c = 2/5 (the control), β = 20/3 and R_c = 1/10. The code applies the max(R, R_c) rule for every R.

The proofs of Lemma 1 (parity), Lemma 2(a) and (c), Lemma 3 (counting), Lemma 4 (Weinstein),
Lemmas 5–6 (scalar) and Lemma 7 (integration) use only the following facts:
- the equation c₂u'' = (V − E)u with some c₂ > 0;
- V even, bounded and continuous;
- |1 − V| ≤ δ(R) on [R, ∞);
- the bounds of Lemma 2(c) on f₁ = Q and f₂ = yΛQ, which are unchanged.

They therefore hold verbatim for B_c, with c₂ = (3 − c)/(1 − c), V = V_c and δ_V = δ_c. In
particular σ_ess(B_c) = [1, ∞) (Weyl), and ((B_c − E)⁻¹f, f)_{L²(ℝ)} = 2∫₀^∞ g f as in (2.1).

### 13.4 Proof of Proposition 4

At E = 0 and R = 30 the certificate finds:
- exactly one zero of u on (0, 30] in each sector, even in [0.679, 0.746] and odd in [2.054, 2.207];
- V_B > 0 on [30, ∞), since 1 − δ(30) > 0, and u u' > 0 at 30.

By Lemma 3, N_even(0) = N_odd(0) = 1 and 0 is not an eigenvalue of B. Since 0 < 1 = inf σ_ess,
0 ∈ ρ(B). Lemmas 5–6 give

  (B⁻¹Q, Q) ∈ [−0.194228506864092 ± 2.5e−16] < 0,
  (B⁻¹yΛQ, yΛQ) ∈ [−0.101749039392822 ± 7.3e−16] < 0.

Lemma 4(a) in each sector, with Lemma 1, gives b(w) ≥ 0 for every w ∈ H¹ with w ⊥ Q, yΛQ. By
(13.1) this is Proposition 4. ∎

This route does not use MM2000's Lemmas 23–25 (the pointwise lower bound and the index count via
Titchmarsh and Schechter). The index 1 + 1 of L̃₁ is certified directly by the zero count.

### 13.5 MM2000's numerical checks (176)–(178)

Since 0 ∈ ρ(B), φ₁ = L̃₁⁻¹Q = (5/2)B⁻¹Q and φ₂ = L̃₁⁻¹(yΛQ) = (5/2)B⁻¹(yΛQ) exist and are unique.
So

  (φ₁, Q) = (5/2)(B⁻¹Q, Q) ∈ [−0.485571267160231 ± 3.9e−16],
  (φ₂, yΛQ) = (5/2)(B⁻¹yΛQ, yΛQ) ∈ [−0.25437259848206 ± 5.1e−15].

(Q³, Q) = ∫Q⁴ and H̃(Q³, Q³) = (L̃₁Q³, Q³) = (2/5)[(7/2)‖(Q³)'‖² + ∫V_B Q⁶] are enclosed as in
Lemma 9:
- ∫₀^30 is computed by validated quadrature.
- Every monomial of the integrands contains Q exactly k times: Q⁴ (k = 4), and
  (7/2)·9T²Q⁶ + V_B Q⁶ (k = 6). So |integrand| ≤ Q^k b(y) for |T| ≤ 1.
- The tail is ≤ C_Q^k e^{−kR} Σ_m b_m J(m, k, R).
- The integrands are even, so the whole-line value is twice the half-line value.

The results are:

  (Q³, Q) ∈ [3.00000000000000 ± 3e−19],
  H̃(Q³, Q³) ∈ [−13.0593554224864 ± 3.2e−14],
  (Q³, Q)²/H̃(Q³, Q³) ∈ [−0.689161119277240 ± 6.2e−17].

These balls contain MM2000's closed forms 3, −12π√3/5 and −45/(12π√3), which the certificate checks
as positive controls. Hence (176), (177) and (178) hold as printed.

The proof in 13.4 needs only (φ₁, Q) < 0 and (φ₂, yΛQ) < 0. The left inequality in (177) is
what MM2000's Lemma 27(i) uses for non-degeneracy on span{Q³, φ₁}.

### 13.6 The negative eigenvalues

The unforced counts are:
- N_even(−11.586044995016) = 0 and N_even(−11.586044994996) = 1;
- N_odd(−1.166503702325) = 0 and N_odd(−1.166503702305) = 1.

The lower ends are not eigenvalues (Lemma 3(a)). With N(0) = 1 in each sector, the negative
eigenvalues of B are exactly one even, in (−11.586044995016, −11.586044994996), and one odd, in
(−1.166503702325, −1.166503702305). They scale as follows:
- for L̃₁ = (2/5)B (MM2000's λ₁, λ₂ in Lemma 25(iii)): (−4.6344179980064, −4.6344179979984) and
  (−0.46660148093, −0.466601480922);
- for H − L/5 = (4/5)B: (−9.2688359960128, −9.2688359959968) and (−0.93320296186, −0.933202961844).

### 13.7 The sharp constant

Let κ_lo = 0.1664369768 and κ_hi = 0.1664369769, with c = 2κ.

- **At κ_lo,** both sectors have N = 1 at E = 0, and
  (B_c⁻¹Q, Q) ∈ [−0.184469435085139 ± 4.5e−16] < 0 and
  (B_c⁻¹yΛQ, yΛQ) ∈ [−1.7031e−11 ± 8.5e−16] < 0.
  The argument of 13.4 gives H_MM ≥ κ_lo L on the constraint set, so κ* ≥ κ_lo.
- **At κ_hi,** the odd sector has N = 1 and (B_c⁻¹yΛQ, yΛQ) ∈ [1.24942e−10 ± 8.7e−16] > 0.
  Lemma 4(b) gives an odd w ⊥ yΛQ, hence also w ⊥ Q, with H_MM(w, w) < κ_hi(Lw, w).
- **L ≥ 0 on odd functions.** The certificate finds N_odd(L; 10⁻⁶) = 1 (Lemma 3 with c₂ = 1,
  V = V_L). Also LQ' = 0 exactly, with Q' odd. So 0 is the lowest odd eigenvalue of L, and
  (Lw, w) ≥ 0 for this odd w. Hence H_MM(w, w) − κ(Lw, w) < 0 for every κ ≥ κ_hi.
- **Conclusion.** The set of admissible κ is closed, being an intersection of closed half-lines,
  and contains no κ ≥ κ_hi. So κ* < κ_hi.

Therefore 0.1664369768 ≤ κ* < 0.1664369769, about 1.66 times MM2000's 1/10.

### 13.8 Relation to claim (ii)

Since H_MM = H/2, claim (ii) gives H_MM(w, w) ≥ (17/200)‖w‖² under the same constraints. This is an
explicit ρ for MM2000's remark after Proposition 4, which states that H(w, w) ≥ ρ(w, w) for some
ρ > 0 under the same assumptions. The sharp value is ρ* = μ*/2 ∈ [0.08689110565, 0.0868911057).

### 13.9 Control

The control is κ = 1/5, that is c = 2/5, B_c = −(13/3)∂² + 1 − 15(1 − T²)(1 + (20/3)yT):
- The even sector passes: (B_c⁻¹Q, Q) ∈ [−0.177555152350078 ± 2.8e−16] < 0.
- The odd sector has N = 1 and (B_c⁻¹yΛQ, yΛQ) ∈ [0.04552944003870 ± 5.6e−15] > 0, so Lemma 4(b)
  gives a violating odd direction.
- The run exits 1, as required (`run_all.sh`, run `ctl_prop4_c2_5`).

### 13.10 What is computed and what is proved

| Item | How it is established |
|---|---|
| identities of 13.2 | exact rational polynomial arithmetic |
| tail bound δ_c and the validity of Lemmas 1–7, 9 for B_c | analytic (13.3) |
| zero counts, tail hypotheses at R, scalars and their signs | ball arithmetic (Lemmas 3, 5–7) |
| (Q³, Q), H̃(Q³, Q³) | ball arithmetic (Lemma 9 method) |
| N_odd(L; 10⁻⁶) = 1 | ball arithmetic (Lemma 3) |
| eigenvalue brackets, κ_lo and κ_hi | float heuristics (an exploratory script, not included), then checked in balls |

The constants are: arb precision 128 bits; Taylor order 26; R = 30 for the forced passes and the
quadrature; C_Q = 3^{1/4}√2. The eigenvalue passes stop at the first certified tail point.

**Independent float cross-check** (`cert/crosscheck_prop4.py`, not part of the proof). It uses
Fourier collocation of the whole-line B on [−L, L) at (L, N) = (30, 1024) and (40, 2048). The
eigenvalues, (φ₁, Q), (φ₂, yΛQ), (Q³, Q), H̃(Q³, Q³), the left side of (177) and κ* agree with the
certified values to 1e−8. The bottom of B compressed to {Q, yΛQ}^⊥ is about 0.08899, positive; this is a
float value and is not certified.
