# Validated Taylor integrator in python-flint arb ball arithmetic, independent variable y.
#
# Adapted from the validated Taylor integrator (vode.py) of an earlier certificate (copied,
# not imported).  Changes: the independent variable is y itself (no log r
# substitution), no Expo cache, a deterministic step-size rule, and per-step enclosures are
# handed to a callback for rigorous zero counting.
#
# A system is a list of state names plus  rhs(Y, X, C)  returning the list of derivative series
# dX_i/dy, where Y = arb_series([tau, 1]) is the independent variable expanded at tau (tau may be
# a ball), X is the list of state series and C = coef(Y) is a tuple of coefficient series that do
# not depend on the state (computed once per Taylor expansion, in closed form).  Everything is an
# arb ball; floating point is used only to choose step sizes, which affects efficiency, never
# validity.  (Explicit coefficients such as tanh(2y) must NOT be integrated as states: naive
# interval Taylor steps lose the contraction of T' = 2(1 - T^2), and the radius grows like e^{4y}.)
#
# Validity of one step [t, t + h] (t, h exact dyadics):
#   1. Taylor coefficients c_0..c_N of the solution at t by Picard iteration on arb_series.
#   2. A priori box B: verified  x(t) + [0, h] * G([t, t + h], B)  contained in B, so the
#      solution exists on [t, t + h] and stays in B: the Picard operator maps C([t, t + h]; B)
#      into itself and is a contraction in a Bielecki norm (paper Lemma 7; PROOFS.md section 7).
#   3. Lagrange remainder: c_{N+1}(xi) for xi in [t, t + h] is enclosed by the (N+1)-th Taylor
#      coefficient computed from the ball (tau = [t, t + h], state = B); the new state is
#      sum_j c_j h^j + c_{N+1}([t, t + h], B) h^{N+1}, and the enclosure of x over the whole
#      step is  sum_j c_j [0, h]^j + c_{N+1}([t, t + h], B) [0, h]^{N+1}.
from flint import arb, arb_series, ctx
import math


def iv(lo, hi):
    """arb ball containing [lo, hi]."""
    return arb(lo).union(arb(hi))


def dyadic_floor(x, bits=30):
    return math.floor(x * 2 ** bits) / 2 ** bits


class VSystem:
    def __init__(self, names, rhs, prec, coef=None):
        self.names = list(names)
        self.n = len(names)
        self.rhs = rhs
        self.coef = coef
        self.prec = prec
        ctx.prec = prec
        self.ix = {nm: i for i, nm in enumerate(names)}

    def C(self, tau, L):
        if self.coef is None:
            return None
        ctx.cap = L
        return self.coef(arb_series([tau, 1]))

    def taylor(self, tau, x0, N):
        C = self.C(tau, N + 1)
        # guard: python-flint series carry their own precision O(x^prec); a series created at a
        # smaller ctx.cap silently truncates every product.  Refuse anything shorter than needed.
        if C is not None and any(c.prec < N + 1 for c in C):
            raise RuntimeError('coefficient series known to fewer than N+1 terms')
        X = [arb_series([x]) for x in x0]
        for n in range(1, N + 1):
            ctx.cap = n
            Gs = self.rhs(arb_series([tau, 1]), X, C)
            ctx.cap = n + 1
            X = [x0[i] + Gs[i].integral() for i in range(self.n)]
        if any(x.prec < N + 1 for x in X):
            raise RuntimeError('Taylor series known to fewer than N+1 terms')
        out = []
        for x in X:
            c = x.coeffs()[:N + 1]
            out.append(c + [arb(0)] * (N + 1 - len(c)))
        return out

    def Gpoint(self, tau, x):
        C = self.C(tau, 1)
        ctx.cap = 1
        Gs = self.rhs(arb_series([tau, 1]), [arb_series([v]) for v in x], C)
        return [g.coeffs()[0] if g.coeffs() else arb(0) for g in Gs]

    @staticmethod
    def horner(cs, h):
        acc = arb(0)
        for c in reversed(cs):
            acc = acc * h + c
        return acc

    def step(self, tau, x, h, N, cs=None):
        """One validated step from tau (exact) with step h (exact dyadic > 0).
        Returns (x_new, enclosure_over_step, remainder) or (None, None, None)."""
        if cs is None:
            cs = self.taylor(tau, x, N)
        H = iv(0, h)
        T = tau + H
        hm = arb(h)
        sig = []
        for c in cs:
            acc = arb(0)
            hp = arb(1)
            for cj in c:
                acc += abs(cj.mid()) * hp
                hp *= hm
            sig.append(acc + arb(2) ** (-10 * self.prec))
        tiny = arb(2) ** (-self.prec + 8)
        B = []
        for i, c in enumerate(cs):
            b = self.horner(c, H)
            B.append(b + iv(-1, 1) * (b.rad() * arb('0.125') + sig[i] * tiny))
        ok = False
        for _ in range(12):
            g = self.Gpoint(T, B)
            cand = [x[i] + H * g[i] for i in range(self.n)]
            if all(B[i].contains(cand[i]) for i in range(self.n)):
                ok = True
                break
            B = [B[i].union(cand[i] + iv(-1, 1) * (cand[i].rad() * arb('0.25') + sig[i] * tiny))
                 for i in range(self.n)]
        if not ok:
            return None, None, None
        rc = self.taylor(T, B, N + 1)
        hN1 = hm ** (N + 1)
        rem = [rc[i][N + 1] * hN1 for i in range(self.n)]
        xn = [self.horner(cs[i], hm) + rem[i] for i in range(self.n)]
        Hn1 = H ** (N + 1)
        encl = [self.horner(cs[i], H) + rc[i][N + 1] * Hn1 for i in range(self.n)]
        self.last_sig = sig
        return xn, encl, rem


def integrate(S, x0, t0, T, N, hmax, tol_bits, scale_idx, on_step=None, stop=None):
    """Integrate S from exact t0 to exact T (dyadic floats), rigorously.
    on_step(t, h, x_old, x_new, encl): called after each accepted step (may raise RuntimeError).
    stop(t, x): return True to stop at the current mesh point.
    Returns dict(x, t_end, steps, stopped)."""
    x = list(x0)
    t = t0
    steps = 0
    hprev = hmax
    while t < T:
        cs = S.taylor(arb(t), x, N)
        scale = max(abs(float(x[i].mid())) for i in scale_idx) or 1.0
        h = min(hmax, T - t, 2 * hprev)
        for i in scale_idx:
            cN = abs(float(cs[i][N].mid())) + abs(float(cs[i][N - 1].mid()))
            if cN > 0:
                h = min(h, (scale * 2.0 ** (-tol_bits) / cN) ** (1.0 / N))
        h = dyadic_floor(h)
        if h <= 0:
            raise RuntimeError('step underflow at y=%g' % t)
        while True:
            xn, encl, rem = S.step(arb(t), x, arb(h), N, cs=cs)
            if xn is None:
                h = dyadic_floor(h / 2)
                if h < 2 ** -24:
                    raise RuntimeError('a-priori enclosure failed at y=%g' % t)
                continue
            # heuristic acceptance (step size only): remainder small relative to the component
            eps = 2.0 ** (-tol_bits) * 16
            worst = max(float(abs(rem[i]).upper()) /
                        max(float(S.last_sig[i].upper()) * eps, float(x[i].rad()) * 2.0 ** -12,
                            2.0 ** (-tol_bits), 1e-300)
                        for i in range(S.n))
            if worst > 1.0 and h > 2 ** -20:
                h = dyadic_floor(h * 0.6)
                continue
            break
        if on_step is not None:
            on_step(t, h, x, xn, encl)
        x = xn
        t = t + h
        hprev = h
        steps += 1
        if stop is not None and stop(t, x):
            return dict(x=x, t_end=t, steps=steps, stopped=True)
    return dict(x=x, t_end=t, steps=steps, stopped=False)
