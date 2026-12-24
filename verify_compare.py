# Compare a verification run with the reference outputs (standard library only).
#
#   python -I verify_compare.py --bundle BUNDLE --work WORK --mode quick|full
#
# For every run of the mode listed in verify_runs.txt:
#   1. exit status: 'ok' runs must exit 0, 'fail' runs (negative controls) nonzero;
#   2. standard output, <work>/<folder>/logs/<name>.out against <folder>/expected/<name>.out:
#        - runs with a JSON output: the verdict lines (the lines that start with PASS, FAIL or
#          RESULT) must be equal, in order, after every number has been replaced by '#'; the
#          numbers are compared through the JSON output (item 3);
#        - runs without a JSON output (the float cross-check): every line must be equal after
#          every number has been replaced by '#', and then the numbers are compared one by one:
#          a number that follows the word 'diff' (the difference between two grid resolutions,
#          a round-off diagnostic) only needs 0 <= x <= DIFF_BOUND; every other number must
#          agree to FLOAT_RTOL / FLOAT_ATOL;
#   3. JSON output, field by field:
#        - an arb ball "[c +/- r]": the centres must agree to the declared tolerance
#          |c - c_ref| <= max(BALL_ATOL, BALL_RTOL * max(|c|, |c_ref|)), and the two balls must
#          intersect (two valid enclosures of one real number always intersect);
#        - exact rationals and integers, as strings ("33207/2000") or as JSON integers, and
#          exact terminating decimals written as strings ("-11.586044995016", the end points of
#          a bracket chosen in the code): exact equality;
#        - brackets whose end points depend on the step grid or on the bisection order: each
#          [lo, hi] pair in 'zero_intervals' (a certified bracket of a zero of the shooting
#          solution) and the pair [sup_lower, sup_upper] of 'potential' (a certified bracket of
#          sup(1 - V)), written as exact decimal strings rounded outward, must be an interval of
#          the same kind as the reference (read exactly as rationals) and must intersect the
#          reference bracket, since two valid brackets of one number always intersect;
#        - rigorous upper bounds whose size depends on enclosure radii, listed in BOUND_KEYS
#          ('tail', the tail term of the Weinstein scalar, and 'Zbar', the tail bound for the
#          shooting constant): only 0 <= lower end and upper end <= the declared bound;
#        - other strings (failure messages, labels): equal after every number has been
#          replaced by '#';
#        - booleans and null: exact equality; other floating-point numbers: FLOAT_RTOL /
#          FLOAT_ATOL.  A NaN never matches.
# Exit status 0 if everything matches, 1 otherwise.
import argparse, json, math, os, re, sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 120
BALL_RTOL = Decimal('1e-9')
BALL_ATOL = Decimal('1e-12')
FLOAT_RTOL = 1e-6
FLOAT_ATOL = 1e-8
DIFF_BOUND = 1e-8
SKIP_KEYS = {'seconds', 'timings', 'python', 'python_version', 'flint', 'flint_version',
             'versions', 'environment'}
# Rigorous upper bounds checked as bounds instead of against the reference value.
BOUND_KEYS = {'tail': Decimal('1e-12'), 'Zbar': Decimal('1e-8')}
INTERVAL_LIST_KEYS = {'zero_intervals'}
BALL = re.compile(r'^\[\s*(?:([-+]?[0-9.]+(?:[eE][-+]?[0-9]+)?)\s*)?\+/-\s*([0-9.]+(?:[eE][-+]?[0-9]+)?)\s*\]$')
RATIONAL = re.compile(r'^[-+]?[0-9]+(?:/[0-9]+)?$')
DECIMAL = re.compile(r'^[-+]?[0-9]+\.[0-9]+$')
NUM = re.compile(r'[-+]?(?:[0-9]+\.?[0-9]*|\.[0-9]+)(?:[eE][-+]?[0-9]+)?')
VERDICT = ('PASS', 'FAIL', 'RESULT')


def read_runs(path, mode):
    runs = []
    with open(path) as fh:
        for line in fh:
            parts = line.split()
            if not parts or parts[0].startswith('#'):
                continue
            name, folder, expect, modes, js = parts[:5]
            if mode in modes.split(','):
                runs.append(dict(name=name, folder=folder, expect=expect, json=js))
    return runs


def parse_ball(s):
    m = BALL.match(s.strip())
    if not m:
        return None
    return Decimal(m.group(1) or '0'), Decimal(m.group(2))


def mask(s):
    return NUM.sub('#', s)


def read_lines(path):
    with open(path, errors='replace') as fh:
        return [ln.rstrip('\n') for ln in fh]


def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def bracket_end(t):
    """Exact value of a bracket end point (a decimal string or a finite JSON number), else None."""
    if isinstance(t, str) and DECIMAL.match(t.strip()):
        return Fraction(t.strip())
    if is_num(t) and math.isfinite(t):
        return Fraction(t)
    return None


def float_close(a, b):
    if math.isnan(a) or math.isnan(b):
        return False
    return abs(a - b) <= max(FLOAT_ATOL, FLOAT_RTOL * max(abs(a), abs(b)))


def compare_text_numbers(new_lines, ref_lines, msgs):
    """Every line equal after masking numbers; numbers to float tolerance, 'diff' as bound."""
    if len(new_lines) != len(ref_lines):
        msgs.append(f'{len(new_lines)} lines, reference has {len(ref_lines)}')
    n = 0
    for i, (x, y) in enumerate(zip(new_lines, ref_lines)):
        if mask(x) != mask(y):
            msgs.append(f'line {i + 1} differs:')
            msgs.append(f'    reference: {y}')
            msgs.append(f'    this run : {x}')
            continue
        nx = [(m.start(), m.group(0)) for m in NUM.finditer(x)]
        ny = [m.group(0) for m in NUM.finditer(y)]
        for (pos, sx), sy in zip(nx, ny):
            n += 1
            a, b = float(sx), float(sy)
            if re.search(r'diff\s*$', x[:pos]):
                if not (0 <= a <= DIFF_BOUND):
                    msgs.append(f'line {i + 1}: diff {sx} is not in [0, {DIFF_BOUND:g}]')
            elif not float_close(a, b):
                msgs.append(f'line {i + 1}: {sx} vs reference {sy} beyond float tolerance')
    return n


class Cmp:
    def __init__(self):
        self.errors, self.n_leaf, self.n_ball = [], 0, 0

    def err(self, path, msg):
        self.errors.append(f'{path or "<root>"}: {msg}')

    def bound(self, a, limit, path):
        self.n_leaf += 1
        if isinstance(a, str) and parse_ball(a) is not None:
            c, r = parse_ball(a)
            lo_, hi_ = c - r, c + r
        elif is_num(a) and not (isinstance(a, float) and math.isnan(a)):
            lo_ = hi_ = Decimal(repr(a))
        else:
            self.err(path, f'{a!r} is not a ball or a number (checked as a bound)')
            return
        if not (lo_ >= 0 and hi_ <= limit):
            self.err(path, f'{a} is not within [0, {limit}] (rigorous bound, checked as a bound)')

    def interval(self, a, b, path):
        self.n_leaf += 1
        ok = isinstance(a, list) and isinstance(b, list) and len(a) == 2 and len(b) == 2
        ea = [bracket_end(t) for t in a] if ok else []
        eb = [bracket_end(t) for t in b] if ok else []
        if not ok or None in ea or None in eb or [type(t) for t in a] != [type(t) for t in b]:
            self.err(path, f'{a!r} vs reference {b!r}: not a pair of decimal strings or numbers '
                           f'of the reference type')
            return
        if ea[0] > ea[1]:
            self.err(path, f'{a!r} is not an interval')
        elif ea[1] < eb[0] or eb[1] < ea[0]:
            self.err(path, f'bracket {a!r} does not intersect the reference bracket {b!r}')

    def walk(self, a, b, path=''):
        if isinstance(a, dict) and isinstance(b, dict):
            ka = {k for k in a if k not in SKIP_KEYS}
            kb = {k for k in b if k not in SKIP_KEYS}
            if ka != kb:
                self.err(path, f'keys differ: missing {sorted(kb - ka)}, extra {sorted(ka - kb)}')
            pair = {'sup_lower', 'sup_upper'}
            if pair <= ka and pair <= kb:
                self.interval([a['sup_lower'], a['sup_upper']], [b['sup_lower'], b['sup_upper']],
                              f'{path}.[sup_lower, sup_upper]' if path else '[sup_lower, sup_upper]')
            for k in sorted(ka & kb):
                sub = f'{path}.{k}' if path else k
                if k in pair and pair <= ka and pair <= kb:
                    continue
                if k in BOUND_KEYS:
                    self.bound(a[k], BOUND_KEYS[k], sub)
                elif k in INTERVAL_LIST_KEYS:
                    if not (isinstance(a[k], list) and isinstance(b[k], list)):
                        self.err(sub, 'not a list of brackets')
                    elif len(a[k]) != len(b[k]):
                        self.err(sub, f'{len(a[k])} brackets, reference has {len(b[k])}')
                    else:
                        for i, (x, y) in enumerate(zip(a[k], b[k])):
                            self.interval(x, y, f'{sub}[{i}]')
                else:
                    self.walk(a[k], b[k], sub)
            return
        if isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b):
                self.err(path, f'list length {len(a)} != {len(b)}')
            for i, (x, y) in enumerate(zip(a, b)):
                self.walk(x, y, f'{path}[{i}]')
            return
        self.n_leaf += 1
        if isinstance(a, str) and isinstance(b, str):
            ba, bb = parse_ball(a), parse_ball(b)
            if ba is not None and bb is not None:
                self.n_ball += 1
                (ca, ra), (cb, rb) = ba, bb
                d = abs(ca - cb)
                tol = max(BALL_ATOL, BALL_RTOL * max(abs(ca), abs(cb)))
                if d > tol:
                    self.err(path, f'centre {a} vs reference {b}: difference {d:.3e} > {tol:.3e}')
                if d > ra + rb:
                    self.err(path, f'enclosures {a} and reference {b} do not intersect')
            elif RATIONAL.match(b.strip()) or DECIMAL.match(b.strip()):
                if a != b:
                    self.err(path, f'{a!r} != exact reference {b!r}')
            elif mask(a) != mask(b):
                self.err(path, f'{a!r} != reference {b!r} (numbers masked)')
            return
        if isinstance(a, bool) or isinstance(b, bool) or a is None or b is None:
            if type(a) is not type(b) or a != b:
                self.err(path, f'{a!r} != reference {b!r}')
            return
        if isinstance(a, int) and isinstance(b, int):
            if a != b:
                self.err(path, f'{a} != reference {b}')
            return
        if is_num(a) and is_num(b):
            if not float_close(float(a), float(b)):
                self.err(path, f'{a!r} vs reference {b!r} beyond float tolerance')
            return
        self.err(path, f'type {type(a).__name__} vs reference {type(b).__name__}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle', required=True)
    ap.add_argument('--work', required=True)
    ap.add_argument('--mode', required=True, choices=['quick', 'full'])
    a = ap.parse_args()
    runs = read_runs(os.path.join(a.bundle, 'verify_runs.txt'), a.mode)
    print(f'comparison with the reference outputs ({a.mode}): exit statuses and verdict lines '
          f'exactly (numbers masked); ball centres to max({BALL_ATOL}, {BALL_RTOL}*|c|) and '
          f'intersecting; exact rationals and decimals exactly; brackets intersecting; floats to '
          f'max({FLOAT_ATOL:g}, {FLOAT_RTOL:g}*|x|); rigorous bounds and round-off diagnostics '
          f'as bounds ({", ".join(f"{k} <= {v}" for k, v in sorted(BOUND_KEYS.items()))}, '
          f'diff <= {DIFF_BOUND:g})')
    bad = 0
    for r in runs:
        name, folder = r['name'], r['folder']
        msgs = []
        st_path = os.path.join(a.work, 'status', name + '.status')
        try:
            st = int(open(st_path).read().strip())
        except (OSError, ValueError):
            st = None
        if st is None:
            msgs.append('no exit status recorded')
        elif (r['expect'] == 'ok') != (st == 0):
            msgs.append(f'exit status {st}, expected {r["expect"]}')
        ref_out = os.path.join(a.bundle, folder, 'expected', name + '.out')
        new_out = os.path.join(a.work, folder, 'logs', name + '.out')
        n_lines = n_nums = 0
        if not os.path.exists(ref_out):
            msgs.append(f'reference output {folder}/expected/{name}.out missing')
        elif not os.path.exists(new_out):
            msgs.append('standard output missing')
        else:
            lr, ln = read_lines(ref_out), read_lines(new_out)
            if r['json'] == '-':
                n_lines = len(lr)
                n_nums = compare_text_numbers(ln, lr, msgs)
            else:
                vr = [mask(x) for x in lr if x.startswith(VERDICT)]
                vn = [mask(x) for x in ln if x.startswith(VERDICT)]
                n_lines = len(vr)
                if vr != vn:
                    msgs.append('verdict lines differ:')
                    for i in range(max(len(vr), len(vn))):
                        x = vr[i] if i < len(vr) else '<none>'
                        y = vn[i] if i < len(vn) else '<none>'
                        if x != y:
                            msgs.append(f'    reference: {x}')
                            msgs.append(f'    this run : {y}')
        c = Cmp()
        if r['json'] != '-':
            ref_js = os.path.join(a.bundle, folder, 'expected', os.path.basename(r['json']))
            new_js = os.path.join(a.work, folder, r['json'])
            try:
                ref = json.load(open(ref_js))
            except (OSError, ValueError) as e:
                ref = None
                msgs.append(f'reference JSON unreadable: {e}')
            try:
                new = json.load(open(new_js))
            except (OSError, ValueError) as e:
                new = None
                msgs.append(f'output JSON missing or unreadable: {e}')
            if ref is not None and new is not None:
                c.walk(new, ref)
                msgs.extend(c.errors)
        if r['json'] == '-':
            detail = (f'exit {st} (expected {r["expect"]}); {n_lines} output lines; '
                      f'{n_nums} numbers')
        else:
            detail = (f'exit {st} (expected {r["expect"]}); {n_lines} verdict lines; '
                      f'{c.n_leaf} JSON values ({c.n_ball} balls)')
        if msgs:
            bad += 1
            print(f'MISMATCH {name}: {detail}')
            for m in msgs:
                print('    ' + m)
        else:
            print(f'MATCH    {name}: {detail}')
    if bad:
        print(f'verify {a.mode}: {bad} of {len(runs)} runs do NOT match the reference outputs')
        return 1
    print(f'verify {a.mode}: all {len(runs)} runs match the reference outputs')
    return 0


if __name__ == '__main__':
    sys.exit(main())
