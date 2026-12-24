#!/usr/bin/env python3
# Independent floating-point cross-check (NOT part of the proof).
#
# Different discretisation from the certificate: Fourier pseudo-spectral collocation of the
# whole-line operator H = -3 d^2 + V on the periodic box [-L, L) with N points (symmetric matrix,
# no parity reduction, no shooting, no Weinstein function).  It recomputes
#   - the two negative eigenvalues of H (and their parities),
#   - the scalars ((H - E)^{-1} f, f) for f = Q, y Lambda Q and E = 0, 17/100,
#   - the constrained bottom  min { (Hv,v)/||v||^2 : v _|_ Q, y Lambda Q }  directly, as the lowest
#     eigenvalue of H compressed to the orthogonal complement of span{Q, y Lambda Q},
#   - sup (1 - V), and the integrals used by claim (iii),
# at two resolutions, and compares them with the certified enclosures in out/gkdv_full.json.
# Exit status 1 if a certified enclosure and the float value disagree by more than 1e-8.
import sys
import os
import json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def build(L, N):
    h = 2 * L / N
    y = -L + h * np.arange(N)
    k = np.fft.fftfreq(N, d=h) * 2 * np.pi
    col = np.real(np.fft.ifft(-k ** 2))              # circulant first column of d^2/dy^2
    idx = (np.arange(N)[:, None] - np.arange(N)[None, :]) % N
    D2 = col[idx]
    D2 = (D2 + D2.T) / 2                             # exactly symmetric (it is, up to rounding)
    T = np.tanh(2 * y)
    s2 = 1 / np.cosh(2 * y) ** 2
    V = 1 - 15 * s2 * (1 + 4 * y * T)
    Q = 3 ** 0.25 * np.sqrt(1 / np.cosh(2 * y))
    f2 = y * Q * (0.5 - y * T)                       # y Lambda Q
    H = -3 * D2 + np.diag(V)
    return dict(y=y, h=h, H=H, Q=Q, f2=f2, V=V, D2=D2, N=N, L=L)


def parity(v):
    N = len(v)
    r = v[(-np.arange(N)) % N]                       # v(-y): y_j -> y_{N-j}
    return 'even' if np.linalg.norm(r - v) < np.linalg.norm(r + v) else 'odd'


def run(L, N):
    d = build(L, N)
    H, h, Q, f2 = d['H'], d['h'], d['Q'], d['f2']
    w, U = np.linalg.eigh(H)
    neg = [(w[i], parity(U[:, i])) for i in range(len(w)) if w[i] < 0]
    out = {'neg_eigs': [(float(a), p) for a, p in neg], 'third_eig': float(w[len(neg)])}
    for E in (0.0, 0.17):
        for nm, f in (('even', Q), ('odd', f2)):
            g = np.linalg.solve(H - E * np.eye(N), f)
            out[f'F_{nm}_{E:g}'] = float(h * g @ f)
    # constrained bottom: H compressed to span{Q, yLQ}^perp
    C = np.stack([Q, f2], axis=1)
    Qm, _ = np.linalg.qr(C, mode='complete')
    B = Qm[:, 2:]
    Hc = B.T @ H @ B
    out['constrained_bottom'] = float(np.linalg.eigvalsh((Hc + Hc.T) / 2)[0])
    # integrals (trapezoid = spectrally accurate for periodic, rapidly decaying integrands)
    for nm, f in (('Q', Q), ('yLQ', f2), ('yQ', d['y'] * Q)):
        Hf = H @ f
        df = np.real(np.fft.ifft(1j * np.fft.fftfreq(N, d=h) * 2 * np.pi * np.fft.fft(f)))
        out[f'{nm}:ff'] = float(h * f @ f)
        out[f'{nm}:dd'] = float(h * df @ df)
        out[f'{nm}:HH'] = float(h * Hf @ Hf)
        out[f'{nm}:fH'] = float(h * f @ Hf)
    return out


def sup_W_float():
    from scipy.optimize import minimize_scalar
    W = lambda y: 15 / np.cosh(2 * y) ** 2 * (1 + 4 * y * np.tanh(2 * y))
    r = minimize_scalar(lambda y: -W(y), bounds=(0.0, 1.0), method='bounded',
                        options={'xatol': 1e-12})
    return float(-r.fun), float(r.x)


def mid_of(s):
    """midpoint of an arb string '[m +/- r]'."""
    s = s.strip('[]')
    return float(s.split('+/-')[0]) if '+/-' in s else float(s)


def main():
    res = {}
    for (L, N) in ((30, 1024), (40, 2048)):
        res[(L, N)] = run(L, N)
    a, b = res[(30, 1024)], res[(40, 2048)]
    keys = ['constrained_bottom', 'F_even_0', 'F_odd_0', 'F_even_0.17', 'F_odd_0.17']
    print('independent float cross-check: Fourier collocation of H on [-L, L), whole line')
    print(f'  negative eigenvalues (L=40, N=2048): ' +
          ', '.join(f'{v:.10f} ({p})' for v, p in b['neg_eigs']) +
          f'; next eigenvalue {b["third_eig"]:.4f} (>= 0)')
    for k in keys:
        print(f'  {k:20s} L=30,N=1024: {a[k]: .12f}   L=40,N=2048: {b[k]: .12f}   diff {abs(a[k] - b[k]):.0e}')
    Wmax, ymax = sup_W_float()
    print(f'  sup (1 - V) = {Wmax:.9f} at y = {ymax:.6f}')
    for nm in ('Q', 'yLQ'):
        PH = b[f'{nm}:HH'] - b[f'{nm}:fH'] ** 2 / b[f'{nm}:ff']
        print(f'  {nm}: ||f||^2 = {b[nm + ":ff"]:.9f}, ||f\'||^2 = {b[nm + ":dd"]:.9f}, '
              f'||Hf||^2 = {b[nm + ":HH"]:.7f}, (Hf,f) = {b[nm + ":fH"]:.9f}, ||P_perp Hf||^2 = {PH:.7f}')
    # comparison with the certified enclosures
    bad = []
    jf = os.path.join(HERE, 'out', 'gkdv_full.json')
    if os.path.exists(jf):
        with open(jf) as fh:
            cert = json.load(fh)
        pairs = [('F_even_0', cert['claim_i']['even']['scalar_at_0']),
                 ('F_odd_0', cert['claim_i']['odd']['scalar_at_0']),
                 ('F_even_0.17', cert['claim_ii']['even']['F']),
                 ('F_odd_0.17', cert['claim_ii']['odd']['F'])]
        for k, cs in pairs:
            if abs(b[k] - mid_of(cs)) > 1e-8:
                bad.append(f'{k}: float {b[k]} vs certified {cs}')
        for s, (v, p) in zip(('even', 'odd'), sorted(b['neg_eigs'])):
            lo_, hi_ = (float(eval_frac(t)) for t in cert['claim_i'][s]['eigenvalue_enclosure'])
            if p != s or not (lo_ - 1e-8 < v < hi_ + 1e-8):
                bad.append(f'eigenvalue {s}: float {v} ({p}) vs certified [{lo_}, {hi_}]')
        sa, sb = (float(eval_frac(cert['sharp'][t])) for t in ('a', 'b'))
        if not (sa - 1e-8 < b['constrained_bottom'] < sb + 1e-8):
            bad.append(f'constrained bottom {b["constrained_bottom"]} vs certified [{sa}, {sb})')
        for k, v in cert['integrals_whole_line'].items():
            if abs(b[k] - mid_of(v)) > 1e-8 * max(1, abs(b[k])):
                bad.append(f'integral {k}: float {b[k]} vs certified {v}')
        print(f'  comparison with certified enclosures (out/gkdv_full.json): '
              f'{"all agree to 1e-8" if not bad else "DISAGREE"}')
    else:
        bad.append('out/gkdv_full.json not found (run gkdv_cert.py first)')
    for x in bad:
        print('  MISMATCH ' + x)
    sys.exit(1 if bad else 0)


def eval_frac(s):
    from fractions import Fraction
    return Fraction(s)


if __name__ == '__main__':
    main()
