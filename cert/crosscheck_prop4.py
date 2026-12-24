#!/usr/bin/env python3
# Independent floating-point cross-check of claim (iv), MM2000 Proposition 4 (NOT part of the proof).
#
# Same discretisation as crosscheck.py (Fourier pseudo-spectral collocation on the periodic box
# [-L, L), whole line: no parity reduction, no shooting, no Weinstein function), applied to
#     B_c = (H - cL)/(1 - c) = -((3 - c)/(1 - c)) d^2 + 1 - 15 sech^2(2y)(1 + (4/(1 - c)) y tanh(2y)),
# c = 1/5 (MM2000's kappa = 1/10; B = (5/2) Ltilde1).  It recomputes
#   - the two negative eigenvalues of B (and their parities),
#   - (phi1, Q) = (5/2)(B^-1 Q, Q) and (phi2, y Lambda Q) = (5/2)(B^-1 yLQ, yLQ)  (MM2000 (177), (178)),
#   - (Q^3, Q) and Htilde(Q^3, Q^3) = (2/5)(B Q^3, Q^3), the left side of (177),
#   - the bottom of B compressed to {Q, y Lambda Q}^perp (float only; the claim is that it is >= 0),
#   - the sharp kappa* = c*/2, where (B_c^-1 yLQ, yLQ) changes sign,
# at two resolutions, and compares them with the certified enclosures in out/mm2000_prop4.json.
# Exit status 1 if a certified enclosure and the float value disagree by more than 1e-8.
import sys
import os
import json
from fractions import Fraction
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from crosscheck import build, parity, mid_of      # noqa: E402


def Bmat(d, c):
    y = d['y']
    V = 1 - 15 / np.cosh(2 * y) ** 2 * (1 + 4 / (1 - c) * y * np.tanh(2 * y))
    return -(3 - c) / (1 - c) * d['D2'] + np.diag(V)


def F_odd(d, c):
    return float(d['h'] * np.linalg.solve(Bmat(d, c), d['f2']) @ d['f2'])


def run(L, N):
    d = build(L, N)
    h, Q, f2 = d['h'], d['Q'], d['f2']
    B = Bmat(d, 0.2)
    w, U = np.linalg.eigh(B)
    neg = [(w[i], parity(U[:, i])) for i in range(len(w)) if w[i] < 0]
    out = {'neg_eigs': [(float(a), p) for a, p in neg], 'next_eig': float(w[len(neg)])}
    out['F_even'] = float(h * np.linalg.solve(B, Q) @ Q)
    out['F_odd'] = float(h * np.linalg.solve(B, f2) @ f2)
    out['phi1_Q'] = 2.5 * out['F_even']
    out['phi2_yLQ'] = 2.5 * out['F_odd']
    Q3 = Q ** 3
    out['Q3_Q'] = float(h * np.sum(Q ** 4))
    out['Htilde_Q3_Q3'] = float(0.4 * h * Q3 @ (B @ Q3))
    out['lhs_177'] = out['Q3_Q'] ** 2 / out['Htilde_Q3_Q3']
    C = np.stack([Q, f2], axis=1)
    Qm, _ = np.linalg.qr(C, mode='complete')
    P = Qm[:, 2:]
    Bc = P.T @ B @ P
    out['constrained_bottom'] = float(np.linalg.eigvalsh((Bc + Bc.T) / 2)[0])
    cstar = brentq(lambda c: F_odd(d, c), 0.33, 0.335, xtol=1e-14)
    out['kappa_star'] = cstar / 2
    return out


def main():
    res = {}
    for (L, N) in ((30, 1024), (40, 2048)):
        res[(L, N)] = run(L, N)
    a, b = res[(30, 1024)], res[(40, 2048)]
    print('independent float cross-check of claim (iv): Fourier collocation of B = (5/4)(H - L/5) on '
          '[-L, L), whole line')
    print(f'  negative eigenvalues of B (L=40, N=2048): ' +
          ', '.join(f'{v:.10f} ({p})' for v, p in b['neg_eigs']) +
          f'; next eigenvalue {b["next_eig"]:.4f} (>= 0)')
    keys = ['phi1_Q', 'phi2_yLQ', 'Q3_Q', 'Htilde_Q3_Q3', 'lhs_177', 'constrained_bottom', 'kappa_star']
    for k in keys:
        print(f'  {k:20s} L=30,N=1024: {a[k]: .12f}   L=40,N=2048: {b[k]: .12f}   diff {abs(a[k] - b[k]):.0e}')
    bad = []
    if not b['constrained_bottom'] > 0:
        bad.append(f'constrained bottom of B {b["constrained_bottom"]} is not positive')
    jf = os.path.join(HERE, 'out', 'mm2000_prop4.json')
    if os.path.exists(jf):
        with open(jf) as fh:
            cert = json.load(fh)
        pairs = [('F_even', cert['prop4']['even']['F']), ('F_odd', cert['prop4']['odd']['F'])]
        pairs += [(k, cert['mm2000_checks'][k]) for k in ('phi1_Q', 'phi2_yLQ', 'Q3_Q', 'Htilde_Q3_Q3',
                                                          'lhs_177')]
        for k, cs in pairs:
            if abs(b[k] - mid_of(cs)) > 1e-8 * max(1, abs(b[k])):
                bad.append(f'{k}: float {b[k]} vs certified {cs}')
        for s, (v, p) in zip(('even', 'odd'), sorted(b['neg_eigs'])):
            lo_, hi_ = (float(Fraction(t)) for t in cert['eigenvalues_B'][s])
            if p != s or not (lo_ - 1e-8 < v < hi_ + 1e-8):
                bad.append(f'eigenvalue {s}: float {v} ({p}) vs certified ({lo_}, {hi_})')
        klo, khi = (float(Fraction(cert['kappa_bracket'][t])) for t in ('lo', 'hi'))
        if not (klo - 1e-8 < b['kappa_star'] < khi + 1e-8):
            bad.append(f'kappa* {b["kappa_star"]} vs certified [{klo}, {khi})')
        print(f'  comparison with certified enclosures (out/mm2000_prop4.json): '
              f'{"all agree to 1e-8" if not bad else "DISAGREE"}')
    else:
        bad.append('out/mm2000_prop4.json not found (run mm2000_prop4.py first)')
    for x in bad:
        print('  MISMATCH ' + x)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
