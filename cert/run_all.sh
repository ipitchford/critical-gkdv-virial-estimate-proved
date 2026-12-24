#!/bin/bash
# Re-run the certificates (claims (i)-(iii): gkdv_cert.py; claim (iv): mm2000_prop4.py), their
# controls and the float cross-checks (works from any folder).
# Interpreter: $PYTHON (default python3) with -I -O, BLAS/OMP threads at 1, one
# process at a time.  No check relies on `assert`.
# Every run must give its expected exit status (ok = 0, fail = nonzero), and its stdout (and its
# JSON output, where there is one) must equal the file in expected/ byte for byte.  Timings go
# to stderr (logs/*.err), so stdout is deterministic.
# Exit status: 0 only if every run gives its expected status and matches expected/.
# The wall-clock run time is printed and written to logs/run_time.txt.
set -u
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PY="${PYTHON:-python3}"
mkdir -p logs out || exit 1
now() { "$PY" -I -c 'import time; print(f"{time.time():.3f}")'; }
T0=$(now)
status=0
run() {  # name expected_status json_file|- script args...
  local name=$1 want=$2 js=$3; shift 3
  "$PY" -I -O "$@" > "logs/$name.out" 2> "logs/$name.err"; local st=$?
  local ok=1
  if { [ "$want" = ok ] && [ $st -eq 0 ]; } || { [ "$want" = fail ] && [ $st -ne 0 ]; }; then
    :
  else
    ok=0
  fi
  if ! cmp -s "logs/$name.out" "expected/$name.out"; then
    ok=0; echo "  logs/$name.out differs from expected/$name.out"
  fi
  if [ "$js" != - ] && ! cmp -s "out/$js" "expected/$js"; then
    ok=0; echo "  out/$js differs from expected/$js"
  fi
  if [ $ok -eq 1 ]; then
    echo "PASS $name (exit $st, expected $want; output identical to expected/)"
  else
    echo "FAIL $name (exit $st, expected $want)"; status=1
  fi
}
# the certificate (claims (i), (ii), (iii), sharp bracket, exact positive controls)
run cert_full        ok   gkdv_full.json                 gkdv_cert.py
# control (a): mu0 above the constrained bottom
run ctl_mu0_1_5      fail gkdv_p5_mu1_5.json             gkdv_cert.py --mu0 1/5
# control (b): one constraint dropped, certified negative direction reported
run ctl_drop_Q       fail gkdv_p5_mu17_100_dropQ.json    gkdv_cert.py --drop Q
run ctl_drop_yLQ     fail gkdv_p5_mu17_100_dropyLQ.json  gkdv_cert.py --drop yLQ
# control (c): the p = 15/2 analogue (control only)
run ctl_p15_2        fail gkdv_p15_2_mu0.json            gkdv_cert.py --p 15/2 --mu0 0
# independent float cross-check (Fourier collocation), compared with out/gkdv_full.json
run crosscheck       ok   -                              crosscheck.py
# claim (iv): MM2000 Proposition 4 as printed (kappa = 1/10), (176)-(178), eigenvalues of B, kappa*
run prop4_full       ok   mm2000_prop4.json              mm2000_prop4.py
# control for (iv): kappa = 1/5 (c = 2/5) must fail with a certified odd negative direction
run ctl_prop4_c2_5   fail mm2000_c2_5.json               mm2000_prop4.py --c 2/5
# independent float cross-check of (iv) (Fourier collocation), compared with out/mm2000_prop4.json
run crosscheck_prop4 ok   -                              crosscheck_prop4.py
T1=$(now)
"$PY" -I -c "import sys; print(f'run time: {float(sys.argv[2]) - float(sys.argv[1]):.1f} s wall clock')" \
  "$T0" "$T1" | tee logs/run_time.txt
if [ "$status" -eq 0 ]; then
  echo "ALL PASS: every run gave its expected status and its expected output"
else
  echo "FAILED: at least one run did not give its expected status or output (see above)"
fi
exit "$status"
