#!/usr/bin/env python3
# Certificate: virial coercivity for the critical generalized KdV equation.
#   Martel-Merle, J. Math. Pures Appl. 79 (2000), Proposition 4, as restated in
#   Martel-Merle-Raphael, Acta Math. 212 (2014), Lemma A.2.
#
#   H = -3 d^2 + 1 - 5 Q^4 + 20 y Q' Q^3,   Q = 3^{1/4} sech^{1/2}(2y),   Lambda Q = Q/2 + y Q'.
#
# usage (from any folder; the interpreter must run with -I -O):
#   python -I -O gkdv_cert.py                      full certificate, p = 5, mu0 = 17/100
#   python -I -O gkdv_cert.py --mu0 1/5            control (a): must exit 1
#   python -I -O gkdv_cert.py --drop Q             control (b): must exit 1 (negative direction)
#   python -I -O gkdv_cert.py --drop yLQ           control (b): must exit 1 (negative direction)
#   python -I -O gkdv_cert.py --p 15/2 --mu0 0     control (c): must exit 1
#
# Exit status 0 iff every check of the requested run is certified.  Every number used in a
# conclusion is an arb ball; the lemmas that turn computed balls into statements are in
# ../PROOFS.md (cited below as PROOFS Lemma n).  Deterministic stdout; timings go to stderr.
import sys
import os
import json
import time
import argparse
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import arb, arb_series, ctx          # noqa: E402
from vode1d import VSystem, integrate            # noqa: E402
from model import Model, Poly, qarb, iv, up, lo, J, poly_mul   # noqa: E402

PREC = 128          # bits of working precision
N_TAY = 26          # Taylor order
TOL_BITS = 76       # step-size heuristic target (affects efficiency only)
HMAX = 1.0
R_SCALAR = 30       # cut-off for the forced (scalar) passes
R_QUAD = 30         # cut-off for the explicit integrals
MU0_DEFAULT = Fr(17, 100)

# candidate enclosures, certified below (PROOFS Lemma 3): float estimates +- ~1e-11
EIG_BRACKETS = {'even': (Fr('-10.620154697334'), Fr('-10.620154697314')),
                'odd': (Fr('-0.886516784252'), Fr('-0.886516784232'))}
# sharp constant: the odd Weinstein function changes sign between these energies
SHARP = (Fr('0.1737822113'), Fr('0.1737822114'))

LOG = []
FAILS = []


def log(msg):
    print(msg, flush=True)
    LOG.append(msg)


def tlog(msg):
    print(msg, file=sys.stderr, flush=True)


def bstr(x, n=15):
    return x.str(n, radius=True)


def fail(msg):
    log('FAIL ' + msg)
    FAILS.append(msg)


def fq(x):
    """Fraction as a short string."""
    return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'


# Printed numbers that state a bound are exact decimal strings: rounded outward from the exact value
# and checked by an exact rational comparison (never through binary floating-point formatting).

def exact_q(x):
    """Exact rational value of a Fraction, an int, a float, or an exact (zero-radius) arb such as an
    end point b.lower() or b.upper()."""
    if isinstance(x, (Fr, int, float)):
        return Fr(x)
    x = arb(x)
    if not x.is_exact():
        raise RuntimeError('exact_q: ball with nonzero radius')
    m_, e_ = (int(t) for t in x.man_exp())
    return Fr(m_) * Fr(2) ** e_


def dec(x):
    """Exact decimal string of a rational with a terminating expansion (otherwise p/q)."""
    x = Fr(x)
    for n in range(41):
        if (x * 10 ** n).denominator == 1:
            v = int(x * 10 ** n)
            d = f'{abs(v):0{n + 1}d}'
            return ('-' if v < 0 else '') + (d[:-n] + '.' + d[-n:] if n else d)
    return fq(x)


def dec_bound(x, k, side, on_fail):
    """Decimal string with k >= 1 decimals: the exact value q of x rounded down (side 'down') or up
    ('up').  The bound is checked by an exact rational comparison; on_fail(msg) is called if it fails."""
    q = exact_q(x)
    s = q * 10 ** k
    n = s.numerator // s.denominator if side == 'down' else -(-s.numerator // s.denominator)
    d = Fr(n, 10 ** k)
    if not ((side == 'down' and d <= q) or (side == 'up' and d >= q)):
        on_fail(f'decimal {side}ward rounding of {q} to {k} places not certified')
    t = f'{abs(n):0{k + 1}d}'
    return ('-' if n < 0 else '') + t[:-k] + '.' + t[-k:]


def sci_up(x, sig, on_fail):
    """Upper bound for x >= 0 with sig significant digits, as a string such as '9.9e-21': the exact
    value q of x rounded up, checked by an exact rational comparison (on_fail(msg) if it fails)."""
    q = exact_q(x)
    if q <= 0:
        return '0'
    e = len(str(q.numerator)) - len(str(q.denominator))
    while q >= Fr(10) ** (e + 1):
        e += 1
    while q < Fr(10) ** e:
        e -= 1                                       # now 10^e <= q < 10^(e+1)
    s = q / Fr(10) ** (e - sig + 1)
    n = -(-s.numerator // s.denominator)
    if n == 10 ** sig:
        n, e = n // 10, e + 1
    if not (Fr(n) * Fr(10) ** (e - sig + 1) >= q):
        on_fail(f'upward rounding of {q} to {sig} significant digits not certified')
    t = str(n)
    return (t[0] + ('.' + t[1:] if sig > 1 else '')) + f'e{e:+03d}'


def zero_brackets(zeros, k, on_fail):
    """Brackets of the zeros of u (mesh points, floats) as decimal strings with k decimals, rounded
    outward, so each printed bracket contains the certified one."""
    return [[dec_bound(z0, k, 'down', on_fail), dec_bound(z1, k, 'up', on_fail)] for z0, z1 in zeros]


# ----------------------------------------------------------------------------------------------
# validated shooting with rigorous zero counting (PROOFS Lemmas 2-3)

class ZeroCounter:
    """Counts the zeros of u on (0, y] from the per-step enclosures of u and u'."""

    def __init__(self, iu, iu1):
        self.iu, self.iu1 = iu, iu1
        self.zeros = []

    def __call__(self, t, h, xo, xn, encl):
        ue, de = encl[self.iu], encl[self.iu1]
        if ue > 0 or ue < 0:
            return                                   # no zero on [t, t+h]
        if de > 0 or de < 0:                         # u strictly monotone on [t, t+h]
            a_, b_ = xo[self.iu], xn[self.iu]
            if t == 0 and a_.is_zero():              # odd sector start: u(0) = 0 exactly
                return
            if (a_ > 0 and b_ < 0) or (a_ < 0 and b_ > 0):
                self.zeros.append((t, t + h))        # exactly one (simple) zero in (t, t+h)
                return
            if (a_ > 0 and b_ > 0) or (a_ < 0 and b_ < 0):
                return                               # monotone, same strict sign: no zero
        raise RuntimeError(f'zero count undetermined on [{t}, {t + h}]')


def shoot(m, sector, op, E, forced, R=None, Rmax=64.0):
    """Integrate  c2 u'' = (V_op - E) u  with u(0)=1, u'(0)=0 (even) or u(0)=0, u'(0)=1 (odd), and,
    if forced, the particular solution  c2 w'' = (V_op - E) w - f,  w(0) = w'(0) = 0, with the
    integrals Iu = int_0^y u f, Iw = int_0^y w f.  Count the zeros of u on (0, y_end].
    R given: integrate to R.  R None: stop at the first mesh point y with V - E > 0 on [y, inf)
    certified and u u' > 0 there.  In both cases the tail condition at y_end is certified
    (PROOFS Lemma 2(a)), otherwise RuntimeError."""
    E = Fr(E)
    Eb = qarb(E)
    ic2 = 1 / qarb(m.c2[op])
    V = m.V[op]
    f = m.f[sector]
    a = qarb(m.a)
    def coef(Y):                                     # closed-form coefficients, no state
        one = arb_series([1])                        # created at the current ctx.cap (see vode1d)
        T, Q = m.TQ_series(Y)
        q = (V.ev(Y, T, Q, one) - Eb) * ic2
        return (q, f.ev(Y, T, Q, one) * ic2, f.ev(Y, T, Q, one)) if forced else (q,)
    if forced:
        names = ['u', 'u1', 'w', 'w1', 'Iu', 'Iw']

        def rhs(Y, X, C):
            u, u1, w, w1, Iu, Iw = X
            q, fc, fs = C
            return [u1, q * u, w1, q * w - fc, u * fs, w * fs]
    else:
        names = ['u', 'u1']

        def rhs(Y, X, C):
            u, u1 = X
            return [u1, C[0] * u]
    S = VSystem(names, rhs, PREC, coef=coef)
    iu, iu1 = S.ix['u'], S.ix['u1']
    x0 = [arb(0)] * len(names)
    if sector == 'even':
        x0[iu] = arb(1)
    else:
        x0[iu1] = arb(1)
    zc = ZeroCounter(iu, iu1)

    def tail_ok(t):
        return t > 0 and bool(1 - Eb - m.deltaV(op, t) > 0)

    def stop(t, x):
        u, u1 = x[iu], x[iu1]
        return tail_ok(t) and ((u > 0 and u1 > 0) or (u < 0 and u1 < 0))
    scale = [iu] + ([S.ix['w']] if forced else [])
    t0 = time.time()
    res = integrate(S, x0, 0.0, float(R if R is not None else Rmax), N_TAY, HMAX, TOL_BITS,
                    scale_idx=scale, on_step=zc, stop=None if R is not None else stop)
    t_end, x = res['t_end'], res['x']
    if not stop(t_end, x):
        raise RuntimeError(f'tail not certified at y = {t_end} (need V - E > 0 beyond and u u\' > 0)')
    tlog(f'    [time] shoot {op} {sector} E={fq(E)} forced={forced}: {res["steps"]} steps, '
         f'{time.time() - t0:.1f}s')
    return dict(x=x, ix=S.ix, t_end=t_end, steps=res['steps'], zeros=zc.zeros, k=len(zc.zeros),
                E=E, op=op, sector=sector)


def scalar(m, sh):
    """Enclosure of  ((A - E)^{-1} f, f)_{L^2(R)} = 2 int_0^inf g f  for the sector operator
    A = c2(-d^2) + V_op (PROOFS Lemma 5, tail Lemma 6).  Returns (F, info)."""
    x, ix = sh['x'], sh['ix']
    u, u1, w, w1, Iu, Iw = (x[ix[k]] for k in ('u', 'u1', 'w', 'w1', 'Iu', 'Iw'))
    R = sh['t_end']
    c2 = qarb(m.c2[sh['op']])
    Eb = qarb(sh['E'])
    dV = m.deltaV(sh['op'], R)
    kap = ((1 - Eb) / c2).sqrt()                     # exact decay rate sqrt((1-E)/c2)
    kap1sq = lo((1 - Eb - dV) / c2)                  # (V - E)/c2 >= kap1sq on [R, inf)
    if not (kap1sq > 0):
        raise RuntimeError('scalar: V - E not certified positive beyond R')
    kap1 = lo(kap1sq.sqrt())
    nu = lo(kap1 / 2)                                # comparison decay rate, 0 < nu < kap1
    sigma, nuf = m.ftail(sh['sector'], R)
    if not (nu > 0 and nu < nuf):
        raise RuntimeError('scalar: need 0 < nu < nu_f')
    D = u1 + kap * u
    P = w1 + kap * w
    if not (D > 0 or D < 0):
        raise RuntimeError('scalar: D = u\' + kappa u not certified nonzero')
    G0 = up(abs((w * u1 - w1 * u) / D))
    rho = up(abs(u / D))
    Zf = up(sigma / (c2 * (kap + nuf)))
    eps = up(dV / (c2 * (kap + nu)))
    Snu = up(sigma / (c2 * (kap1sq - nu * nu)))
    if not (eps * rho < 1):
        raise RuntimeError('scalar: eps rho >= 1')
    Zbar = up((Zf + eps * (G0 + Snu)) / (1 - eps * rho))
    c = (-P + iv(-Zbar, Zbar)) / D                    # c* = g(0) (even) or g'(0) (odd)
    gR = w + c * u
    gRb = up(abs(gR))
    A = gRb if gRb > Snu else Snu                    # gRb, Snu exact (zero radius, from up()): exact max
    tail = up(A * sigma / (nu + nuf))
    F = 2 * (Iw + c * Iu + iv(-tail, tail))
    return F, dict(c=c, R=R, kappa=kap, deltaV=dV, Zbar=Zbar, tail=tail, gR=gR)


# ----------------------------------------------------------------------------------------------
# explicit integrals (PROOFS Section 8): ||f||^2, ||f'||^2, ||Hf||^2, (Hf, f) on the whole line

def quad_pass(m, R=R_QUAD):
    y, Qp = Poly.y(), Poly.Q()
    fs = {'Q': Qp, 'yLQ': m.f['odd'], 'yQ': y * Qp}
    data = {}
    for k, f in fs.items():
        f1 = f.d(m.a)
        Hf = (-3) * f1.d(m.a) + m.V['H'] * f
        data[k] = (f, f1, Hf)
    keys = list(fs)
    names = [f'{k}:{q}' for k in keys for q in ('ff', 'dd', 'HH', 'fH')]

    def coef(Y):
        one = arb_series([1])                        # created at the current ctx.cap (see vode1d)
        T, Q = m.TQ_series(Y)
        out = []
        for k in keys:
            f, f1, Hf = data[k]
            fv, dv, hv = f.ev(Y, T, Q, one), f1.ev(Y, T, Q, one), Hf.ev(Y, T, Q, one)
            out += [fv * fv, dv * dv, hv * hv, fv * hv]
        return out

    def rhs(Y, X, C):                                # pure quadrature: x_i' = integrand_i(y)
        return list(C)
    S = VSystem(names, rhs, PREC, coef=coef)
    x0 = [arb(0)] * len(names)
    t0 = time.time()
    res = integrate(S, x0, 0.0, float(R), N_TAY, HMAX, TOL_BITS, scale_idx=list(range(len(names))))
    tlog(f'    [time] explicit integrals: {res["steps"]} steps, {time.time() - t0:.1f}s')
    x = res['x']
    Rb = arb(R)
    pre = up(m.CQ ** 2 * (-2 * Rb).exp())            # Q^2 <= CQ^2 e^{-2y}
    out = {}
    for k in keys:
        f, f1, Hf = data[k]
        b = {'f': f.qbound(), 'd': f1.qbound(), 'H': Hf.qbound()}
        for q, (p1, p2) in {'ff': ('f', 'f'), 'dd': ('d', 'd'), 'HH': ('H', 'H'), 'fH': ('f', 'H')}.items():
            bb = poly_mul(b[p1], b[p2])
            tail = arb(0)
            for mm, cf in bb.items():
                tail += qarb(cf) * J(mm, arb(2), Rb)
            tail = up(pre * tail)
            out[f'{k}:{q}'] = 2 * (x[S.ix[f'{k}:{q}']] + iv(-tail, tail))   # whole line
    return out, x, res['steps']


# ----------------------------------------------------------------------------------------------
# rigorous bound on the potential (PROOFS Section 8): sup_{y in R} (1 - V(y)) <= Wbar

def sup_W(m, Y1=3, tol=Fr(1, 10 ** 7)):
    import heapq
    pk = qarb(m.p * m.kp)
    a = qarb(m.a)

    def Wb(lo_, hi_):
        yy = iv(qarb(lo_), qarb(hi_))
        s = (a * yy).sech()
        return pk * s * s * (1 + 2 * a * yy * (a * yy).tanh())
    tailb = m.deltaV('H', Y1)                         # sup over [Y1, inf)
    n0 = 96
    heap = []
    best = arb(0)
    for i in range(n0):
        l_, h_ = Fr(Y1) * i / n0, Fr(Y1) * (i + 1) / n0
        u_ = up(Wb(l_, h_))
        heapq.heappush(heap, (-float(u_.mid()), l_, h_, u_))
        mid = lo(Wb((l_ + h_) / 2, (l_ + h_) / 2))
        best = mid if mid > best else best
    it = 0
    while True:
        _, l_, h_, u_ = heapq.heappop(heap)
        if up(u_ - best) < qarb(tol) or it > 200000:
            heapq.heappush(heap, (-float(u_.mid()), l_, h_, u_))
            break
        it += 1
        mid_ = (l_ + h_) / 2
        for (aa, bb) in ((l_, mid_), (mid_, h_)):
            uu = up(Wb(aa, bb))
            heapq.heappush(heap, (-float(uu.mid()), aa, bb, uu))
            mv = lo(Wb((aa + bb) / 2, (aa + bb) / 2))
            best = mv if mv > best else best
    # the leaves cover [0, Y1]; the float heap key only orders the work, so take the exact
    # maximum of the leaf upper bounds (exact arbs: comparisons are exact)
    U = tailb
    for _, _, _, uu in heap:
        U = uu if uu > U else U
    return U, best, it


# ----------------------------------------------------------------------------------------------

def sector_name(s):
    return 'even (Neumann at 0, constraint Q)' if s == 'even' else 'odd (Dirichlet at 0, constraint y Lambda Q)'


def claim_ii(m, mu0, drop, quad):
    """(H v, v) >= mu0 ||v||^2 on the constrained set, sector by sector (PROOFS Lemmas 3-4)."""
    ok_all = True
    res = {}
    for sector in ('even', 'odd'):
        constrained = not ((sector == 'even' and drop == 'Q') or (sector == 'odd' and drop == 'yLQ'))
        try:
            sh = shoot(m, sector, 'H', mu0, forced=True, R=R_SCALAR)
        except RuntimeError as e:
            fail(f'[ii] {sector}: shooting at E = {fq(mu0)}: {e}')
            ok_all = False
            continue
        k = sh['k']
        info = dict(count=k, zero_intervals=zero_brackets(sh['zeros'], 12, fail), R=sh['t_end'])
        zs = ', '.join(f'[{a}, {b}]' for a, b in zero_brackets(sh['zeros'], 6, fail)) or '-'
        log(f'  [ii] {sector}: u(.; E={fq(mu0)}) has {k} zero(s) on (0, {sh["t_end"]:g}] '
            f'(at {zs}); '
            f'V - E > 0 and u u\' > 0 beyond: H_{sector} has exactly {k} eigenvalue(s) below '
            f'{fq(mu0)}, and {fq(mu0)} is not an eigenvalue')
        if not constrained:
            info['constraint'] = 'dropped'
            if k == 0:
                log(f'PASS [ii] {sector}: no eigenvalue below mu0, no constraint needed')
            else:
                ok_all = False
                msg = (f'[ii] {sector} sector, constraint dropped: H_{sector} has {k} eigenvalue(s) '
                       f'below mu0 = {fq(mu0)}, so (Hv,v) >= mu0 ||v||^2 fails on that sector')
                if m.p == 5 and quad is not None:
                    if sector == 'even':
                        r = quad['Q:fH'] / quad['Q:ff']
                        msg += (f'; certified negative direction v = Q (even, so v _|_ y Lambda Q): '
                                f'(Hv,v)/||v||^2 in {bstr(r, 12)} (exact value -10) < {fq(mu0)}')
                    else:
                        r = quad['yQ:fH'] / quad['yQ:ff']
                        msg += (f'; certified negative direction v = y Q (odd, so v _|_ Q): '
                                f'(Hv,v)/||v||^2 in {bstr(r, 12)} < {fq(mu0)}')
                    if not (r < qarb(mu0)):
                        msg += ' [direction not certified]'
                    info['negative_direction_ratio'] = bstr(r, 12)
                fail(msg)
            res[sector] = info
            continue
        if k == 0:
            log(f'PASS [ii] {sector}: no eigenvalue below mu0')
            res[sector] = info
            continue
        if k >= 2:
            ok_all = False
            fail(f'[ii] {sector}: {k} eigenvalues below mu0 but one constraint')
            res[sector] = info
            continue
        F, si = scalar(m, sh)
        info.update(F=bstr(F, 20), c=bstr(si['c'], 20), tail=bstr(si['tail'], 3),
                    Zbar=bstr(si['Zbar'], 3))
        fname = 'Q' if sector == 'even' else 'y Lambda Q'
        if F < 0:
            log(f'PASS [ii] {sector}: ((H - {fq(mu0)})^-1 f, f) = {bstr(F, 15)} < 0  (f = {fname}; '
                f'tail term <= {sci_up(si["tail"], 2, fail)})')
        elif F > 0:
            ok_all = False
            fail(f'[ii] {sector}: ((H - {fq(mu0)})^-1 f, f) = {bstr(F, 15)} > 0 (f = {fname}) with exactly '
                 f'one eigenvalue below mu0: by PROOFS Lemma 4(b) there is v in the {sector} sector, '
                 f'v _|_ {fname}, with (Hv, v) < {fq(mu0)} ||v||^2; the bound fails for mu0 = {fq(mu0)}')
        else:
            ok_all = False
            fail(f'[ii] {sector}: sign of the Weinstein scalar not decided: {bstr(F, 15)}')
        res[sector] = info
    return ok_all, res


def eigen_enclosures(m):
    out = {}
    for sector in ('even', 'odd'):
        Elo, Ehi = EIG_BRACKETS[sector]
        try:
            s_lo = shoot(m, sector, 'H', Elo, forced=False)
            s_hi = shoot(m, sector, 'H', Ehi, forced=False)
        except RuntimeError as e:
            fail(f'[i] {sector} eigenvalue bracket: {e}')
            continue
        if s_lo['k'] == 0 and s_hi['k'] == 1:
            log(f'PASS [i] {sector}: count({fq(Elo)}) = 0 (to y={s_lo["t_end"]:g}), '
                f'count({fq(Ehi)}) = 1 (to y={s_hi["t_end"]:g}): the negative eigenvalue of H_{sector} '
                f'lies in ({dec(Elo)}, {dec(Ehi)})')
            out[sector] = [fq(Elo), fq(Ehi)]
        else:
            fail(f'[i] {sector}: counts {s_lo["k"]}, {s_hi["k"]} at the bracket ends (expected 0, 1)')
    return out


def L_controls(m):
    """Positive controls of the counting and scalar machinery on L = -d^2 + 1 - 5Q^4 (p = 5):
    exact eigenvalues -8 (even, Q^3) and 0 (odd, Q'); exact inverse L^-1 Q = -Lambda Q / 2, so
    (L^-1 Q, Q) = 0 and g(0) = -Q(0)/4."""
    d = Fr(1, 10 ** 6)
    ok = True
    for sector, lam in (('even', Fr(-8)), ('odd', Fr(0))):
        try:
            a_ = shoot(m, sector, 'L', lam - d, forced=False)
            b_ = shoot(m, sector, 'L', lam + d, forced=False)
        except RuntimeError as e:
            fail(f'control L {sector}: {e}')
            ok = False
            continue
        if a_['k'] == 0 and b_['k'] == 1:
            log(f'PASS control: L_{sector} counts at {fq(lam)} -+ 1e-6 are 0, 1: exact eigenvalue {fq(lam)} '
                f'detected')
        else:
            ok = False
            fail(f'control: L_{sector} counts {a_["k"]}, {b_["k"]} around the exact eigenvalue {fq(lam)}')
    try:
        sh = shoot(m, 'even', 'L', Fr(0), forced=True, R=R_SCALAR)
        F, si = scalar(m, sh)
    except RuntimeError as e:
        fail(f'control L scalar: {e}')
        return False
    g0 = -m.Q0 / 4
    if sh['k'] == 1 and F.contains(0) and si['c'].overlaps(g0):
        log(f'PASS control: (L^-1 Q, Q) in {bstr(F, 5)} contains the exact value 0; '
            f'g(0) in {bstr(si["c"], 20)} overlaps -3^(1/4)/4')
    else:
        ok = False
        fail(f'control: L scalar {bstr(F, 5)} / g(0) {bstr(si["c"], 20)} disagree with the exact values')
    return ok


def claim_iii(m, mu0, quad, Wbar):
    """Constants of the H^1 form and of the general-v form (PROOFS Section 8)."""
    M = Wbar - 1                                     # V >= -M on R
    mu0b, Mb = qarb(mu0), qarb(M)
    mu1 = 3 * mu0b / (3 + mu0b + Mb)
    nQ, dQ, HQ, BQ = (quad[f'Q:{q}'] for q in ('ff', 'dd', 'HH', 'fH'))
    n2, d2, H2, B2 = (quad[f'yLQ:{q}'] for q in ('ff', 'dd', 'HH', 'fH'))
    PH = [HQ - BQ ** 2 / nQ, H2 - B2 ** 2 / n2]      # ||P_perp H f_i||^2
    h1 = [nQ + dQ, n2 + d2]                          # |f_i|_{H^1}^2
    Bf = [BQ, B2]
    nf = [nQ, n2]

    def mu_of(eps, th, ball):
        if ball:
            e, t = qarb(eps), qarb(th)
            mm = 3 * (mu0b - e) / (3 + mu0b + Mb)
            mu2 = mm / (1 + t)
            K = [(mm / t * h1[i] + PH[i] / e - Bf[i]) / nf[i] ** 2 for i in range(2)]
            return mm, mu2, K
        e, t = float(eps), float(th)
        mm = 3 * (float(mu0) - e) / (3 + float(mu0) + float(M))
        mu2 = mm / (1 + t)
        K = [(mm / t * float(h1[i].mid()) + float(PH[i].mid()) / e - float(Bf[i].mid()))
             / float(nf[i].mid()) ** 2 for i in range(2)]
        return min(mu2, 1 / K[0], 1 / K[1])
    best = None
    for ke in range(1, 200):
        eps = mu0 * Fr(ke, 200)
        for kt in range(1, 101):
            th = Fr(kt, 1000)
            v = mu_of(eps, th, False)
            if best is None or v > best[0]:
                best = (v, eps, th)
    _, eps, th = best
    mm, mu2, K = mu_of(eps, th, True)
    if not (K[0] > 0 and K[1] > 0 and mm > 0):
        fail('[iii] constants not certified positive')
        return None
    cands = [mu2, 1 / K[0], 1 / K[1]]
    mu_lb = cands[0]
    for cnd in cands[1:]:
        mu_lb = cnd if (cnd.lower() < mu_lb.lower()) else mu_lb
    # round down to 3 significant digits
    lbf = float(lo(mu_lb))
    import math
    e10 = math.floor(math.log10(lbf)) - 2
    mu = Fr(math.floor(lbf / 10 ** e10), 1) * Fr(10) ** e10
    if not all(qarb(mu) <= c for c in cands):
        fail('[iii] rounded mu not below all certified bounds')
        return None
    out = dict(M=fq(M), mu1=bstr(mu1, 10), eps=fq(eps), theta=fq(th), m=bstr(mm, 10), mu2=bstr(mu2, 10),
               K1=bstr(K[0], 10), K2=bstr(K[1], 10), mu=fq(mu), mu_decimal=dec(mu),
               PH=[bstr(v, 10) for v in PH], h1=[bstr(v, 10) for v in h1])
    return out


def full_run(m, mu0):
    T0 = time.time()
    summary = {}
    log(f'=== gKdV virial coercivity certificate: p = {fq(m.p)}, mu0 = {fq(mu0)}; arb prec {PREC} bits, '
        f'Taylor order {N_TAY}, cut-offs R = {R_SCALAR} (scalars), {R_QUAD} (integrals)')
    # [1] explicit integrals and their exact controls
    quad, _, nst = quad_pass(m)
    sq = {k: bstr(v, 15) for k, v in quad.items()}
    summary['integrals_whole_line'] = sq
    nQ = quad['Q:ff']
    exactQ = arb(3).sqrt() * arb.pi() / 2
    checks = [('||Q||^2 = sqrt(3) pi/2', nQ.overlaps(exactQ)),
              ("||Q'||^2 = ||Q||^2 / 2", quad['Q:dd'].overlaps(nQ / 2)),
              ('(HQ, Q) = -10 ||Q||^2', quad['Q:fH'].overlaps(-10 * nQ))]
    for yv in ('0.7', str(R_QUAD)):          # closed-form series against arb's tanh/sech
        ctx.cap = 3
        Ts, Qs = m.TQ_series(arb_series([arb(yv), 1]))
        T0_, T1_ = Ts.coeffs()[0], Ts.coeffs()[1]
        Q0_, Q1_ = Qs.coeffs()[0], Qs.coeffs()[1]
        yb = arb(yv)
        checks += [(f'T({yv}) = tanh(2y), T\' = 2(1 - T^2)', T0_.overlaps((2 * yb).tanh())
                    and T1_.overlaps(2 * (1 - T0_ ** 2))),
                   (f'Q({yv}) = 3^(1/4) sech^(1/2)(2y), Q\' = -TQ', Q0_.overlaps(arb(3).root(4) * (2 * yb).sech().sqrt())
                    and Q1_.overlaps(-T0_ * Q0_))]
    for nm, okc in checks:
        if okc:
            log(f'PASS control: {nm} (enclosures overlap)')
        else:
            fail(f'control: {nm} violated')
    log(f'  integrals (whole line): ||Q||^2 = {bstr(nQ)}, ||Q\'||^2 = {bstr(quad["Q:dd"])}, '
        f'||HQ||^2 = {bstr(quad["Q:HH"])}, (HQ,Q) = {bstr(quad["Q:fH"])}')
    log(f'  integrals (whole line): ||yLQ||^2 = {bstr(quad["yLQ:ff"])}, ||(yLQ)\'||^2 = '
        f'{bstr(quad["yLQ:dd"])}, ||H yLQ||^2 = {bstr(quad["yLQ:HH"])}, (H yLQ, yLQ) = {bstr(quad["yLQ:fH"])}')
    log(f'  integrals (whole line): ||yQ||^2 = {bstr(quad["yQ:ff"])}, (H yQ, yQ) = {bstr(quad["yQ:fH"])}')
    # [2] positive controls of the shooting machinery on L
    L_controls(m)
    # [3] potential bound
    U, best, it = sup_W(m)
    Wbar = Fr(int(float(U.upper()) * 10 ** 4) + 1, 10 ** 4)
    if not (U < qarb(Wbar)):
        fail('potential bound')
    # bracket end points: exact values of the arb end points, rounded outward to 9 decimals
    q_lo, q_hi = exact_q(best.lower()), exact_q(U.upper())
    s_lo, s_hi = dec_bound(q_lo, 9, 'down', fail), dec_bound(q_hi, 9, 'up', fail)
    if not (Fr(s_lo) <= q_lo and q_hi <= Fr(s_hi)):
        fail('potential: printed bracket end points not certified')
    log(f'PASS potential: sup_y (1 - V(y)) in [{s_lo}, {s_hi}] '
        f'({it} bisections); hence V >= 1 - {fq(Wbar)} = -{fq(Wbar - 1)} on R')
    summary['potential'] = dict(sup_lower=s_lo, sup_upper=s_hi, Wbar=fq(Wbar))
    # [4] claim (i): counts at 0, non-eigenvalue 0, eigenvalue enclosures, scalars at 0
    log('--- claim (i): spectrum below 0, sector by sector')
    summary['claim_i'] = {}
    for sector in ('even', 'odd'):
        sh = shoot(m, sector, 'H', Fr(0), forced=True, R=R_SCALAR)
        F, si = scalar(m, sh)
        if sh['k'] == 1:
            log(f'PASS [i] {sector}: u(.;0) has exactly 1 zero on (0, {sh["t_end"]:g}] and grows beyond: '
                f'H_{sector} has exactly one negative eigenvalue and 0 is not an eigenvalue')
        else:
            fail(f'[i] {sector}: {sh["k"]} zeros at E = 0')
        log(f'  [i] {sector}: Weinstein scalar at 0: (H^-1 f, f) = {bstr(F, 15)}')
        summary['claim_i'][sector] = dict(count_at_0=sh['k'], scalar_at_0=bstr(F, 15))
    enc = eigen_enclosures(m)
    for s in enc:
        summary['claim_i'][s]['eigenvalue_enclosure'] = enc[s]
    # [5] claim (ii)
    log(f'--- claim (ii): (Hv, v) >= mu0 ||v||^2 on {{Q, y Lambda Q}}^perp with mu0 = {fq(mu0)}')
    ok2, r2 = claim_ii(m, mu0, None, quad)
    summary['claim_ii'] = r2
    if ok2:
        log(f'PASS [ii] both sectors: (Hv, v) >= {fq(mu0)} ||v||^2 for all v in H^1 with (v,Q) = (v,yLQ) = 0')
    # [6] sharp constant
    log('--- sharp constant: bracket of inf{(Hv,v)/||v||^2 : v _|_ Q, y Lambda Q}')
    a_, b_ = SHARP
    try:
        sa = shoot(m, 'odd', 'H', a_, forced=True, R=R_SCALAR)
        Fa, _ = scalar(m, sa)
        sb = shoot(m, 'odd', 'H', b_, forced=True, R=R_SCALAR)
        Fb, _ = scalar(m, sb)
        se = shoot(m, 'even', 'H', b_, forced=True, R=R_SCALAR)
        Fe, _ = scalar(m, se)
        ok6 = (sa['k'] == 1 and sb['k'] == 1 and se['k'] == 1 and Fa < 0 and Fb > 0 and Fe < 0)
        if ok6:
            log(f'PASS sharp: odd F({fq(a_)}) = {bstr(Fa, 6)} < 0, odd F({fq(b_)}) = {bstr(Fb, 6)} > 0, '
                f'even F({fq(b_)}) = {bstr(Fe, 10)} < 0 (one eigenvalue below each energy): the best '
                f'constant mu* lies in [{dec(a_)}, {dec(b_)})')
        else:
            fail(f'sharp bracket: counts {sa["k"]},{sb["k"]},{se["k"]}; F = {bstr(Fa, 6)}, {bstr(Fb, 6)}, '
                 f'{bstr(Fe, 6)}')
        summary['sharp'] = dict(a=fq(a_), b=fq(b_), F_odd_a=bstr(Fa, 10), F_odd_b=bstr(Fb, 10),
                                F_even_b=bstr(Fe, 10))
    except RuntimeError as e:
        fail(f'sharp bracket: {e}')
    # [7] claim (iii)
    log('--- claim (iii): MMR Lemma A.2 constants')
    c3 = claim_iii(m, mu0, quad, Wbar)
    if c3 is not None:
        summary['claim_iii'] = c3
        log(f'PASS [iii] H^1 form: (Hv,v) >= mu1 (||v\'||^2 + ||v||^2) on {{Q, yLQ}}^perp with '
            f'mu1 = 3 mu0/(3 + mu0 + M) = {c3["mu1"]}, M = {c3["M"]}')
        log(f'PASS [iii] general v: eps = {c3["eps"]}, theta = {c3["theta"]}: m = {c3["m"]}, '
            f'mu2 = {c3["mu2"]}, K1 = {c3["K1"]}, K2 = {c3["K2"]}; MMR Lemma A.2 holds with mu = {c3["mu"]}')
    tlog(f'[time] full run {time.time() - T0:.1f}s')
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--p', default='5')
    ap.add_argument('--mu0', default=None)
    ap.add_argument('--drop', default=None, choices=['Q', 'yLQ'])
    args = ap.parse_args()
    ctx.prec = PREC
    p = Fr(args.p)
    mu0 = Fr(args.mu0) if args.mu0 is not None else MU0_DEFAULT
    m = Model(p)
    full = (p == 5 and args.mu0 is None and args.drop is None)
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    tag = 'full' if full else f'p{fq(p).replace("/", "_")}_mu{fq(mu0).replace("/", "_")}' + \
        (f'_drop{args.drop}' if args.drop else '')
    t0 = time.time()
    if full:
        summary = full_run(m, mu0)
    else:
        log(f'=== check of claim (ii) only: p = {fq(p)}, mu0 = {fq(mu0)}, dropped constraint: {args.drop}')
        quad = quad_pass(m)[0] if (args.drop and p == 5) else None
        ok2, r2 = claim_ii(m, mu0, args.drop, quad)
        summary = dict(claim_ii=r2)
    summary['fails'] = list(FAILS)
    with open(os.path.join(HERE, 'out', f'gkdv_{tag}.json'), 'w') as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    tlog(f'[time] total {time.time() - t0:.1f}s')
    if FAILS:
        log(f'RESULT: NOT CERTIFIED ({len(FAILS)} failure(s)); first reason: {FAILS[0]}')
        sys.exit(1)
    log('RESULT: CERTIFIED (all checks pass)')
    sys.exit(0)


if __name__ == '__main__':
    main()
