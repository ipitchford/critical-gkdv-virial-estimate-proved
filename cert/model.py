# Exact polynomial model of the gKdV virial operator (PROOFS.md, Section 2).
#
# For the gKdV ground state  Q_p(y) = k_p^{1/(p-1)} sech^{2/(p-1)}(a y),  a = (p-1)/2,
# k_p = (p+1)/2, put T = tanh(a y).  Then exactly
#     T' = a (1 - T^2),     Q_p' = -T Q_p,     Q_p^{p-1} = k_p (1 - T^2),
# so every coefficient of the problem is a polynomial in (y, T, Q) with rational coefficients:
#     H_p = -3 d^2 + V_H,  V_H = 1 - p Q^{p-1} + p(p-1) y Q' Q^{p-2}
#                              = 1 - p k_p (1 - T^2)(1 + 2 a y T),
#     L_p = -  d^2 + V_L,  V_L = 1 - p k_p (1 - T^2),
#     f_even = Q,  f_odd = y Lambda_p Q = y Q (2/(p-1) - y T).
# For p = 5: V_H = 1 - 15 sech^2(2y) - 60 y sech^2(2y) tanh(2y),  Lambda Q = Q/2 + y Q'.
from fractions import Fraction as Fr
from flint import arb, fmpq
import math


def qarb(x):
    """arb ball containing the rational x."""
    x = Fr(x)
    return arb(fmpq(x.numerator, x.denominator))


def iv(lo, hi):
    return arb(lo).union(arb(hi))


def up(x):
    """exact arb equal to the upper end of the ball x."""
    return arb(x.upper())


def lo(x):
    return arb(x.lower())


class Poly:
    """Polynomial in (y, T, Q) with rational coefficients; key (i, j, k) is y^i T^j Q^k."""

    def __init__(self, terms=None):
        self.t = {}
        for k, v in (terms or {}).items():
            self._add(k, v)

    def _add(self, k, v):
        v = Fr(v)
        if v == 0:
            return
        s = self.t.get(k, Fr(0)) + v
        if s == 0:
            self.t.pop(k, None)
        else:
            self.t[k] = s

    @staticmethod
    def c(v):
        return Poly({(0, 0, 0): v})

    @staticmethod
    def y():
        return Poly({(1, 0, 0): 1})

    @staticmethod
    def T():
        return Poly({(0, 1, 0): 1})

    @staticmethod
    def Q():
        return Poly({(0, 0, 1): 1})

    def __add__(self, o):
        o = o if isinstance(o, Poly) else Poly.c(o)
        r = Poly(self.t)
        for k, v in o.t.items():
            r._add(k, v)
        return r

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Poly) else Poly.c(o)))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        o = o if isinstance(o, Poly) else Poly.c(o)
        r = Poly()
        for (i1, j1, k1), v1 in self.t.items():
            for (i2, j2, k2), v2 in o.t.items():
                r._add((i1 + i2, j1 + j2, k1 + k2), v1 * v2)
        return r

    __rmul__ = __mul__

    def d(self, a):
        """d/dy, using y' = 1, T' = a(1 - T^2), Q' = -T Q."""
        a = Fr(a)
        r = Poly()
        for (i, j, k), v in self.t.items():
            if i:
                r._add((i - 1, j, k), v * i)
            if j:
                r._add((i, j - 1, k), v * a * j)
                r._add((i, j + 1, k), -v * a * j)
            if k:
                r._add((i, j + 1, k), -v * k)
        return r

    def ev(self, y, T, Q, one):
        """Evaluate at arb or arb_series arguments (`one` is the unit of that type)."""
        yp, Tp, Qp = [one], [one], [one]

        def pw(lst, base, n):
            while len(lst) <= n:
                lst.append(lst[-1] * base)
            return lst[n]
        tot = 0 * one
        for (i, j, k), v in sorted(self.t.items()):
            tot = tot + qarb(v) * (pw(yp, y, i) * pw(Tp, T, j) * pw(Qp, Q, k))
        return tot

    def qbound(self):
        """For a polynomial all of whose monomials contain Q exactly once: the coefficients b_i
        of b(y) = sum_i b_i y^i with |P(y, T, Q)| <= Q b(y) whenever |T| <= 1, y >= 0."""
        b = {}
        for (i, j, k), v in self.t.items():
            if k != 1:
                raise RuntimeError('qbound: monomial without exactly one factor Q')
            b[i] = b.get(i, Fr(0)) + abs(v)
        return b


def J(m, lam, R):
    """int_R^inf y^m e^{-lam (y - R)} dy = sum_l m!/(m-l)! R^{m-l} / lam^{l+1}  (exact formula)."""
    tot = arb(0)
    for l in range(m + 1):
        tot += arb(math.factorial(m) // math.factorial(m - l)) * R ** (m - l) / lam ** (l + 1)
    return tot


def poly_mul(b1, b2):
    r = {}
    for i, v in b1.items():
        for j, w in b2.items():
            r[i + j] = r.get(i + j, Fr(0)) + v * w
    return r


class Model:
    def __init__(self, p):
        self.p = Fr(p)
        self.a = (self.p - 1) / 2
        self.kp = (self.p + 1) / 2
        pk = self.p * self.kp
        y, T, Q = Poly.y(), Poly.T(), Poly.Q()
        self.W = {'H': pk * (1 - T * T) * (1 + 2 * self.a * y * T),    # 1 - V_H
                  'L': pk * (1 - T * T)}                                # 1 - V_L
        self.V = {op: 1 - w for op, w in self.W.items()}
        self.c2 = {'H': Fr(3), 'L': Fr(1)}
        self.f = {'even': Q, 'odd': y * Q * (Fr(2) / (self.p - 1) - y * T)}
        ex = qarb(1 / (self.p - 1))
        self.Q0 = qarb(self.kp) ** ex                      # Q_p(0) = k_p^{1/(p-1)}
        self.CQ = up(self.Q0 * arb(2) ** (2 * ex))         # Q_p(y) <= CQ e^{-y}  (sech x <= 2 e^{-x})

    def deltaV(self, op, R):
        """Upper bound for sup_{y >= R} (1 - V_op(y)) >= 0, R > 0 exact:  sech^2(a y) <= 4 e^{-2 a y},
        y tanh(a y) <= y, and e^{-2ay}(1 + 2ay) is decreasing for y > 0."""
        R = arb(R)
        pk = qarb(self.p * self.kp)
        x = 2 * qarb(self.a) * R
        if op == 'H':
            return up(4 * pk * (-x).exp() * (1 + x))
        return up(4 * pk * (-x).exp())

    def ftail(self, sector, R):
        """(sigma, nu_f) with |f(y)| <= sigma e^{-nu_f (y - R)} for y >= R.
        even: Q <= CQ e^{-y}.  odd: |y Q (2/(p-1) - y T)| <= y^2 Q for y >= 2/(p-1), and
        (y/R)^2 <= e^{2(y-R)/R}, so |f| <= CQ R^2 e^{-R} e^{-(1 - 2/R)(y - R)}."""
        Rb = arb(R)
        if sector == 'even':
            return up(self.CQ * (-Rb).exp()), arb(1)
        if not (Rb >= qarb(Fr(2) / (self.p - 1)) and Rb > 2):
            raise RuntimeError('ftail: R too small')
        return up(self.CQ * Rb ** 2 * (-Rb).exp()), lo(1 - 2 / Rb)

    def TQ_series(self, Y):
        """T = tanh(a Y) and Q = Q_p(Y) as arb_series in closed form, written with E = e^{-2aY} so
        that it is stable for all Y >= 0:  T = (1 - E)/(1 + E),
        Q = k_p^{1/(p-1)} sech^{2/(p-1)}(aY) = k_p^{1/(p-1)} 2^{2/(p-1)} e^{-Y} (1 + E)^{-2/(p-1)}."""
        a = qarb(self.a)
        E = (-2 * a * Y).exp()
        T = (1 - E) * (1 + E).inv()
        ex = qarb(Fr(2) / (self.p - 1))
        pref = self.Q0 * arb(2) ** ex
        if self.p == 5:
            Q = pref * (-Y).exp() * (1 + E).rsqrt()
        else:
            Q = pref * (-Y).exp() * ((1 + E).log() * (-ex)).exp()
        return T, Q

    def V_closed(self, op, y):
        """closed form of V_op at an arb y (used for the potential bound and controls)."""
        a = qarb(self.a)
        pk = qarb(self.p * self.kp)
        s2 = (a * y).sech() ** 2
        if op == 'H':
            return 1 - pk * s2 * (1 + 2 * a * y * (a * y).tanh())
        return 1 - pk * s2
