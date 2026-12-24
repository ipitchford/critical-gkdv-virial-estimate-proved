#!/usr/bin/env python3
# Certificate for claim (iv): Martel-Merle, J. Math. Pures Appl. 79 (2000), Proposition 4, as printed:
#     if w in H^1(R) and (w, Q) = (w, y(Q/2 + y Q_y)) = 0, then  H_MM(w, w) >= (1/10) (Lw, w),
# where L = -d^2 + 1 - 5Q^4 and H_MM(w, w) = -((Lw)_y, yw) = (L1 w, w),
# L1 = -(3/2) d^2 + 1/2 - (5/2) Q^4 + 10 y Q^3 Q_y = H/2 in the normalisation of gkdv_cert.py.
# Equivalently (PROOFS Section 13):  B >= 0 on {Q, y Lambda Q}^perp, where
#     B = (5/2) Ltilde1 = (5/4)(H - L/5) = -(7/2) d^2 + 1 - 15 (1 - T^2)(1 + 5 y T),
#     Ltilde1 = L1 - L/10 = -(7/5) d^2 + 2/5 - 2 Q^4 + 10 y Q^3 Q_y   (MM2000, Appendix C).
# More generally B_c = (H - cL)/(1 - c), c = 2 kappa:  H_MM >= kappa (L., .)  <=>  B_c >= 0.
#
# usage (interpreter: python -I -O):
#   python -I -O mm2000_prop4.py            claim (iv) (kappa = 1/10), MM2000's (177) and (178),
#                                            the eigenvalues of B, and a bracket of the sharp kappa*
#   python -I -O mm2000_prop4.py --c 2/5    control: kappa = 1/5 (c = 2/5) must exit 1
#
# Exit status 0 iff every check of the requested run is certified.  Uses the integrator, shooting
# and scalar routines of gkdv_cert.py unchanged; operator B is added by a subclass of model.Model
# (model.py itself is not modified).  Deterministic stdout; timings go to stderr.
import sys
import os
import json
import time
import argparse
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import arb, arb_series, ctx                                     # noqa: E402
from vode1d import VSystem, integrate                                      # noqa: E402
from model import Model, Poly, qarb, iv, up, J                             # noqa: E402
from gkdv_cert import (shoot, scalar, bstr, fq, PREC, N_TAY, HMAX, TOL_BITS,  # noqa: E402
                       R_SCALAR, R_QUAD, zero_brackets)

C_MM = Fr(1, 5)                   # c = 2 kappa with MM2000's kappa = 1/10
# candidate enclosures, certified below: float estimates +- 1e-11 (exploratory script, not included)
EIG_BRACKETS_B = {'even': (Fr('-11.586044995016'), Fr('-11.586044994996')),
                  'odd': (Fr('-1.166503702325'), Fr('-1.166503702305'))}
# sharp constant of Prop. 4 in MM2000's normalisation (H_MM >= kappa (L.,.)); c = 2 kappa
KAPPA_BRACKET = (Fr('0.1664369768'), Fr('0.1664369769'))

LOG = []
FAILS = []


def log(msg):
    print(msg, flush=True)
    LOG.append(msg)


def tlog(msg):
    print(msg, file=sys.stderr, flush=True)


def fail(msg):
    log('FAIL ' + msg)
    FAILS.append(msg)


def dec(x):
    """Exact decimal string of a rational with a terminating expansion (otherwise p/q)."""
    x = Fr(x)
    for n in range(41):
        if (x * 10 ** n).denominator == 1:
            v = int(x * 10 ** n)
            d = f'{abs(v):0{n + 1}d}'
            return ('-' if v < 0 else '') + (d[:-n] + '.' + d[-n:] if n else d)
    return fq(x)


class ModelB(Model):
    """Adds the operator 'B' = B_c = (H - cL)/(1 - c) = -c2 d^2 + V_B (PROOFS Section 13):
    c2 = (3 - c)/(1 - c),  1 - V_B = p k (1 - T^2)(1 + beta y T),  beta = 2a/(1 - c)."""

    def __init__(self, p, c):
        super().__init__(p)
        c = Fr(c)
        if not (0 <= c < 1):
            raise RuntimeError('need 0 <= c < 1')
        self.c = c
        self.beta = 2 * self.a / (1 - c)
        y, T = Poly.y(), Poly.T()
        self.W['B'] = self.p * self.kp * (1 - T * T) * (1 + self.beta * y * T)
        self.V['B'] = 1 - self.W['B']
        self.c2['B'] = (3 - c) / (1 - c)
        # e^{-2ay}(1 + beta y) is decreasing exactly for y >= (beta - 2a)/(2 a beta)
        self.R_mono = (self.beta - 2 * self.a) / (2 * self.a * self.beta)

    def deltaV(self, op, R):
        """For 'B': sup_{y >= R} (1 - V_B(y)) <= 4pk e^{-2aR'}(1 + beta R'), R' = max(R, R_mono),
        valid for every R >= 0 (sech^2 <= 4e^{-2ay}, 0 <= T <= 1, monotonicity beyond R_mono).
        Other operators: unchanged (model.Model.deltaV)."""
        if op != 'B':
            return super().deltaV(op, R)
        Rp = max(Fr(R), self.R_mono)                   # Fr(float) is exact
        Rb = qarb(Rp)
        pk = qarb(self.p * self.kp)
        x = 2 * qarb(self.a) * Rb
        return up(4 * pk * (-x).exp() * (1 + qarb(self.beta) * Rb))


def mm_poly(m, k_d2, const, k_Q4, k_yQ3Qy):
    """MM2000's operators  -k_d2 d^2 + const - k_Q4 Q^4 + k_yQ3Qy y Q^3 Q_y  as (c2, potential
    polynomial in (y, T)), using Q^4 = k_p (1 - T^2) and Q_y = -T Q."""
    y, T = Poly.y(), Poly.T()
    Q4 = m.kp * (1 - T * T)
    return Fr(k_d2), const - k_Q4 * Q4 + k_yQ3Qy * (-(y * T * Q4))


def identities(m):
    """Exact (rational polynomial) operator identities of PROOFS Section 13."""
    H = (Fr(3), m.V['H'])
    L = (Fr(1), m.V['L'])
    L1 = mm_poly(m, Fr(3, 2), Fr(1, 2), Fr(5, 2), Fr(10))          # MM2000 Lemma 12
    Lt1 = mm_poly(m, Fr(7, 5), Fr(2, 5), Fr(2), Fr(10))             # MM2000 Appendix C
    B = (m.c2['B'], m.V['B'])

    def same(P, R):
        return P[0] == R[0] and (P[1] - R[1]).t == {}

    def lin(a1, P, a2, R):
        return (a1 * P[0] + a2 * R[0], a1 * P[1] + a2 * R[1])
    checks = [('L1 = H/2', same(L1, lin(Fr(1, 2), H, Fr(0), L))),
              ('Ltilde1 = L1 - L/10', same(Lt1, lin(Fr(1), L1, Fr(-1, 10), L))),
              ('B = (5/2) Ltilde1', same(B, lin(Fr(5, 2), Lt1, Fr(0), L))),
              ('B = (H - L/5)/(1 - 1/5)', same(B, lin(Fr(5, 4), H, Fr(-1, 4), L)))]
    ok = True
    for nm, c in checks:
        if c:
            log(f'PASS identity (exact): {nm}')
        else:
            ok = False
            fail(f'identity {nm} does not hold')
    return ok


def sector_check(m, label):
    """B_c on each parity sector (PROOFS Lemmas 3, 4 and Section 13).  Per sector the verdict is
    'pos'  : B_c >= 0 on the sector functions orthogonal to f (count 0, or count 1 and (B^-1 f, f) < 0),
    'neg'  : certified w in the sector, w _|_ f, with (B_c w, w) < 0 (count 1 and (B^-1 f, f) > 0),
    'open' : neither certified.  Returns {sector: dict(verdict, count, F, ...)}."""
    res = {}
    for sector in ('even', 'odd'):
        fname = 'Q' if sector == 'even' else 'y Lambda Q'
        try:
            sh = shoot(m, sector, 'B', Fr(0), forced=True, R=R_SCALAR)
            F, si = scalar(m, sh)
        except RuntimeError as e:
            res[sector] = dict(verdict='open', count=-1, F='-', reason=str(e))
            log(f'  [{label}] {sector}: not certified: {e}')
            continue
        k = sh['k']
        if k == 0 or (k == 1 and F < 0):
            verdict = 'pos'
        elif k == 1 and F > 0:
            verdict = 'neg'
        else:
            verdict = 'open'
        res[sector] = dict(verdict=verdict, count=k, F=bstr(F, 20), c=bstr(si['c'], 20),
                           tail=bstr(si['tail'], 3), F_val=F,
                           zero_intervals=zero_brackets(sh['zeros'], 12, fail))
        zs = ', '.join(f'[{a}, {b}]' for a, b in zero_brackets(sh['zeros'], 6, fail)) or '-'
        log(f'  [{label}] {sector}: u(.; 0) has {k} zero(s) on (0, {sh["t_end"]:g}] '
            f'(at {zs}), V_B > 0 and '
            f'u u\' > 0 beyond: B_{sector} has exactly {k} negative eigenvalue(s), 0 is not an eigenvalue; '
            f'(B^-1 f, f) = {bstr(F, 15)} (f = {fname}) -> {verdict}')
    return res


def claim_verdict(res, label, kappa):
    """PASS iff B_c >= 0 on {Q, y Lambda Q}^perp is certified in both sectors (PROOFS Section 13)."""
    ok = True
    for sector in ('even', 'odd'):
        r = res[sector]
        fname = 'Q' if sector == 'even' else 'y Lambda Q'
        if r['verdict'] == 'pos':
            log(f'PASS [{label}] {sector}: B >= 0 on {sector} H^1 functions orthogonal to {fname} '
                f'(PROOFS Lemma 4(a))')
        elif r['verdict'] == 'neg':
            ok = False
            fail(f'[{label}] {sector}: (B^-1 f, f) = {r["F"]} > 0 with exactly one negative eigenvalue: by '
                 f'PROOFS Lemma 4(b) some {sector} w _|_ {fname} (hence _|_ Q and y Lambda Q) has '
                 f'H_MM(w, w) < {kappa} (Lw, w)')
        else:
            ok = False
            fail(f'[{label}] {sector}: not decided ({r.get("reason", "count or sign not certified")})')
    return ok


def strip(res):
    return {s: {k: v for k, v in r.items() if k != 'F_val'} for s, r in res.items()}


def qk_bound(P, k):
    """|P(y, T, Q)| <= Q^k b(y) for |T| <= 1, y >= 0, if every monomial contains Q exactly k times."""
    b = {}
    for (i, j, kk), v in P.t.items():
        if kk != k:
            raise RuntimeError(f'qk_bound: monomial with Q^{kk}, expected Q^{k}')
        b[i] = b.get(i, Fr(0)) + abs(v)
    return b


def q3_integrals(m, R=R_QUAD):
    """(Q^3, Q) = int Q^4 and (B Q^3, Q^3) = int (7/2)((Q^3)')^2 + V_B Q^6 on R (PROOFS Lemma 9:
    validated quadrature on [0, R] plus explicit tails, doubled by evenness)."""
    Q = Poly.Q()
    Q3 = Q * Q * Q
    dQ3 = Q3.d(m.a)
    g1 = Q3 * Q
    g2 = m.c2['B'] * dQ3 * dQ3 + m.V['B'] * Q3 * Q3

    def coef(Y):
        one = arb_series([1])                        # created at the current ctx.cap (see vode1d)
        Ts, Qs = m.TQ_series(Y)
        return (g1.ev(Y, Ts, Qs, one), g2.ev(Y, Ts, Qs, one))
    S = VSystem(['Q4', 'BQ3Q3'], lambda Y, X, C: list(C), PREC, coef=coef)
    t0 = time.time()
    res = integrate(S, [arb(0), arb(0)], 0.0, float(R), N_TAY, HMAX, TOL_BITS, scale_idx=[0, 1])
    tlog(f'    [time] Q^3 integrals: {res["steps"]} steps, {time.time() - t0:.1f}s')
    Rb = arb(R)
    out = []
    for idx, (g, k) in enumerate(((g1, 4), (g2, 6))):
        b = qk_bound(g, k)
        tail = arb(0)
        for mm, cf in b.items():
            tail += qarb(cf) * J(mm, arb(k), Rb)
        tail = up(m.CQ ** k * (-k * Rb).exp() * tail)
        out.append(2 * (res['x'][idx] + iv(-tail, tail)))
    return out[0], out[1]


def eigen_B(m):
    out = {}
    for sector in ('even', 'odd'):
        Elo, Ehi = EIG_BRACKETS_B[sector]
        try:
            s_lo = shoot(m, sector, 'B', Elo, forced=False)
            s_hi = shoot(m, sector, 'B', Ehi, forced=False)
        except RuntimeError as e:
            fail(f'[iv] eigenvalue of B ({sector}): {e}')
            continue
        if s_lo['k'] == 0 and s_hi['k'] == 1:
            log(f'PASS [iv] {sector}: count({dec(Elo)}) = 0, count({dec(Ehi)}) = 1: the negative eigenvalue '
                f'of B_{sector} lies in ({dec(Elo)}, {dec(Ehi)}); Ltilde1 = (2/5) B: '
                f'({dec(Elo * 2 / 5)}, {dec(Ehi * 2 / 5)}); H - L/5 = (4/5) B: ({dec(Elo * 4 / 5)}, {dec(Ehi * 4 / 5)})')
            out[sector] = [dec(Elo), dec(Ehi)]
        else:
            fail(f'[iv] {sector}: counts {s_lo["k"]}, {s_hi["k"]} at the bracket ends (expected 0, 1)')
    return out


def full_run():
    T0 = time.time()
    m = ModelB(5, C_MM)
    summary = {}
    log(f'=== MM2000 Proposition 4 (claim (iv)): kappa = 1/10, i.e. B = (5/2) Ltilde1 >= 0 on '
        f'{{Q, y Lambda Q}}^perp; arb prec {PREC} bits, Taylor order {N_TAY}, R = {R_SCALAR}')
    log(f'  B = -(7/2) d^2 + 1 - 15(1 - T^2)(1 + 5yT); tail bound 60 e^(-4R)(1 + 5R), decreasing for '
        f'R >= {fq(m.R_mono)}')
    identities(m)
    # [1] the positivity (index count + Weinstein scalars)
    res = sector_check(m, 'iv')
    if claim_verdict(res, 'iv', '1/10'):
        log('PASS [iv] both sectors: H_MM(w, w) >= (1/10)(Lw, w) for all w in H^1 with (w, Q) = '
            '(w, y(Q/2 + yQ_y)) = 0  (MM2000 Proposition 4)')
    summary['prop4'] = strip(res)
    # [2] MM2000's two numerical checks, (177) and (178)
    if 'F_val' in res['even'] and 'F_val' in res['odd']:
        phi1 = qarb(Fr(5, 2)) * res['even']['F_val']
        phi2 = qarb(Fr(5, 2)) * res['odd']['F_val']
        IQ4, BQ3 = q3_integrals(m)
        Ht = qarb(Fr(2, 5)) * BQ3                    # Htilde(Q^3, Q^3) = (Ltilde1 Q^3, Q^3)
        lhs = IQ4 ** 2 / Ht
        sq3pi = arb(3).sqrt() * arb.pi()
        checks = [('(Q^3, Q) = int Q^4 = 3', IQ4.overlaps(arb(3))),
                  ('Htilde(Q^3, Q^3) = -12 pi sqrt(3)/5', Ht.overlaps(-12 * sq3pi / 5)),
                  ('(Q^3,Q)^2 / Htilde(Q^3,Q^3) = -45/(12 pi sqrt(3))', lhs.overlaps(-45 / (12 * sq3pi)))]
        for nm, c in checks:
            if c:
                log(f'PASS control: {nm} (enclosures overlap)')
            else:
                fail(f'control: {nm} violated')
        log(f'  (Q^3, Q) = {bstr(IQ4, 15)}; Htilde(Q^3, Q^3) = {bstr(Ht, 15)}; left side of (177) = '
            f'{bstr(lhs, 15)}')
        if Ht < 0:
            log(f'PASS (176): Htilde(Q^3, Q^3) = {bstr(Ht, 15)} < 0')
        else:
            fail('(176) not certified')
        if lhs < phi1 and phi1 < 0:
            log(f'PASS (177): (Q^3,Q)^2/Htilde(Q^3,Q^3) = {bstr(lhs, 12)} < (phi1, Q) = {bstr(phi1, 15)} < 0'
                f'  (phi1 = Ltilde1^-1 Q)')
        else:
            fail(f'(177) not certified: {bstr(lhs, 12)}, {bstr(phi1, 15)}')
        if phi2 < 0:
            log(f'PASS (178): (phi2, y Lambda Q) = {bstr(phi2, 15)} < 0  (phi2 = Ltilde1^-1 y Lambda Q)')
        else:
            fail(f'(178) not certified: {bstr(phi2, 15)}')
        summary['mm2000_checks'] = dict(phi1_Q=bstr(phi1, 15), phi2_yLQ=bstr(phi2, 15),
                                        Q3_Q=bstr(IQ4, 15), Htilde_Q3_Q3=bstr(Ht, 15),
                                        lhs_177=bstr(lhs, 15))
    # [3] the two negative eigenvalues of B
    summary['eigenvalues_B'] = eigen_B(m)
    # [4] sharp constant kappa* (PROOFS Section 13): valid at kappa_lo, certified failure at kappa_hi
    klo, khi = KAPPA_BRACKET
    log(f'--- sharp constant: kappa* = sup{{kappa : H_MM(w,w) >= kappa (Lw,w) for all w in H^1, '
        f'w _|_ Q, y Lambda Q}}')
    r_lo = sector_check(ModelB(5, 2 * klo), f'kappa={dec(klo)}')
    ok_lo = claim_verdict(r_lo, f'kappa={dec(klo)}', dec(klo))
    r_hi = sector_check(ModelB(5, 2 * khi), f'kappa={dec(khi)}')
    neg_hi = r_hi['odd']['verdict'] == 'neg'
    if neg_hi:
        log(f'PASS [kappa={dec(khi)}] odd: (B^-1 y Lambda Q, y Lambda Q) = {r_hi["odd"]["F"]} > 0 with exactly '
            f'one negative eigenvalue: an odd w _|_ y Lambda Q has H_MM(w, w) < {dec(khi)} (Lw, w) '
            f'(PROOFS Lemma 4(b))')
    # L >= 0 on odd functions (PROOFS Section 13.5): N_odd(L; 10^-6) = 1 and L Q' = 0 exactly
    try:
        shL = shoot(m, 'odd', 'L', Fr(1, 10 ** 6), forced=False)
        Lodd = shL['k'] == 1
    except RuntimeError as e:
        Lodd = False
        log(f'  L odd count not certified: {e}')
    if Lodd:
        log('PASS L_odd >= 0: N_odd(L; 10^-6) = 1 and L Q\' = 0 exactly, so 0 is the lowest odd '
            'eigenvalue of L and (Lw, w) >= 0 for every odd w in H^1')
    if ok_lo and neg_hi and Lodd:
        log(f'PASS sharp: Prop. 4 holds with kappa = {dec(klo)}; with kappa = {dec(khi)} it fails along an '
            f'odd w with (Lw, w) >= 0, hence for every kappa >= {dec(khi)}; so {dec(klo)} <= kappa* < '
            f'{dec(khi)} (MM2000 prints 1/10)')
    else:
        fail('sharp-constant bracket not certified')
    summary['kappa_bracket'] = dict(lo=dec(klo), hi=dec(khi), at_lo=strip(r_lo), at_hi=strip(r_hi),
                                    L_odd_count_at_1e_6=shL['k'] if Lodd else -1)
    tlog(f'[time] full run {time.time() - T0:.1f}s')
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--c', default=None, help='check B_c >= 0 only (kappa = c/2)')
    args = ap.parse_args()
    ctx.prec = PREC
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    t0 = time.time()
    if args.c is None:
        tag = 'mm2000_prop4'
        summary = full_run()
    else:
        c = Fr(args.c)
        tag = f'mm2000_c{fq(c).replace("/", "_")}'
        m = ModelB(5, c)
        log(f'=== check of B_c >= 0 on {{Q, y Lambda Q}}^perp only: c = {fq(c)}, i.e. kappa = {fq(c / 2)} '
            f'in MM2000 normalisation')
        res = sector_check(m, f'kappa={fq(c / 2)}')
        if claim_verdict(res, f'kappa={fq(c / 2)}', fq(c / 2)):
            log(f'PASS both sectors: H_MM(w, w) >= {fq(c / 2)} (Lw, w) on {{Q, y Lambda Q}}^perp')
        summary = dict(check=strip(res))
    summary['fails'] = list(FAILS)
    with open(os.path.join(HERE, 'out', f'{tag}.json'), 'w') as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    tlog(f'[time] total {time.time() - t0:.1f}s')
    if FAILS:
        log(f'RESULT: NOT CERTIFIED ({len(FAILS)} failure(s)); first reason: {FAILS[0]}')
        sys.exit(1)
    log('RESULT: CERTIFIED (all checks pass)')
    sys.exit(0)


if __name__ == '__main__':
    main()
