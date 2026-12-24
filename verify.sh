#!/bin/bash
# Re-run the two certificates, their five negative controls and the two float cross-checks, and
# compare the results with the reference outputs in cert/expected/.
#
#   ./verify.sh quick     all nine runs listed in verify_runs.txt (about 15 s on the reference
#                         machine)
#   ./verify.sh full      the same nine runs.  The whole suite is short, so the two modes coincide;
#                         both names are accepted so that the command is the same as in other bundles.
#
# Environment:
#   PYTHON          interpreter to use (default: python3); needs python-flint 0.9.0, and numpy
#                   and scipy for the float cross-checks (see ENVIRONMENT.md)
#   VERIFY_WORKDIR  new or empty folder for the run (default: a fresh folder from mktemp)
#
# Every script runs as  $PYTHON -I -O  (isolated mode, assertions stripped) inside a copy of its
# folder, single-threaded, at most two at a time, in the order of verify_runs.txt.  Standard
# output goes to <work>/<folder>/logs/<name>.out; standard error, which holds only timings, goes
# to <work>/<folder>/logs/<name>.err.  Nothing in the bundle is modified and nothing is deleted.
# Exit status: 0 if every run matches its reference, 1 on any mismatch, 2 on a setup error.
# Comparison rules: see verify_compare.py and README.md.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
MODE="${1:-}"
if [ "$MODE" != quick ] && [ "$MODE" != full ]; then
  echo "usage: $0 quick|full" >&2; exit 2
fi
PYTHON="${PYTHON:-python3}"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
       NUMEXPR_NUM_THREADS=1 FLINT_NUM_THREADS=1

# ---- work folder (created, never removed) ----
if [ -n "${VERIFY_WORKDIR:-}" ]; then
  WORK="$VERIFY_WORKDIR"
  if [ -e "$WORK" ] && [ -n "$(find "$WORK" -mindepth 1 -maxdepth 1 2>/dev/null | head -n 1)" ]; then
    echo "setup error: VERIFY_WORKDIR $WORK exists and is not empty" >&2; exit 2
  fi
  mkdir -p "$WORK" || { echo "setup error: cannot create $WORK" >&2; exit 2; }
else
  WORK="$(mktemp -d "${TMPDIR:-/tmp}/gkdv-verify.XXXXXX")" || { echo "setup error: mktemp failed" >&2; exit 2; }
fi
WORK="$(cd "$WORK" && pwd)"
mkdir -p "$WORK/status"

# ---- interpreter and libraries ----
"$PYTHON" -I -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' 2>/dev/null \
  || { echo "setup error: $PYTHON is not a usable Python >= 3.9" >&2; exit 2; }
"$PYTHON" -I - > "$WORK/environment.txt" 2>&1 <<'EOF'
import platform, sys
print('python', platform.python_version(), platform.python_implementation())
print('platform', platform.platform())
import flint
print('python-flint', flint.__version__, 'FLINT', getattr(flint, '__FLINT_VERSION__', '?'))
try:
    import numpy, scipy
    print('numpy', numpy.__version__, 'scipy', scipy.__version__)
except Exception as e:
    print('numpy/scipy unavailable:', e)
EOF
if [ $? -ne 0 ]; then
  cat "$WORK/environment.txt" >&2; echo "setup error: python-flint is not importable" >&2; exit 2
fi
echo "verify.sh $MODE"
echo "work folder: $WORK"
sed 's/^/  /' "$WORK/environment.txt"
if ! grep -q '^python-flint 0\.9\.0 ' "$WORK/environment.txt"; then
  echo "  note: the reference outputs were produced with python-flint 0.9.0"
fi

# ---- select the runs of this mode ----
NAMES=(); DIRS=(); EXPECTS=(); CMDS=()
while read -r name dir expect modes json cmd; do
  case "$name" in ''|\#*) continue ;; esac
  case ",$modes," in *",$MODE,"*) ;; *) continue ;; esac
  NAMES+=("$name"); DIRS+=("$dir"); EXPECTS+=("$expect"); CMDS+=("$cmd")
done < "$HERE/verify_runs.txt"
N=${#NAMES[@]}
[ "$N" -gt 0 ] || { echo "setup error: no runs selected" >&2; exit 2; }

# ---- copy the script folders; refuse scripts that use assert (it is stripped by -O) ----
COPIED=" "
i=0
while [ $i -lt $N ]; do
  d="${DIRS[$i]}"
  case "$COPIED" in *" $d "*) ;; *)
    [ -d "$HERE/$d" ] || { echo "setup error: missing folder $d" >&2; exit 2; }
    if grep -nE '^[[:space:]]*assert([[:space:](]|$)' "$HERE/$d"/*.py; then
      echo "setup error: assert statement in $d (checks must not depend on assert)" >&2; exit 2
    fi
    mkdir -p "$WORK/$d/logs"
    cp -p "$HERE/$d"/*.py "$WORK/$d/" || { echo "setup error: copy of $d failed" >&2; exit 2; }
    COPIED="$COPIED$d "
  ;; esac
  i=$((i + 1))
done

# ---- run, two at a time ----
run_one() {  # index
  local k=$1 name="${NAMES[$1]}" dir="${DIRS[$1]}" cmd="${CMDS[$1]}" st t0 t1
  t0=$(date +%s)
  ( cd "$WORK/$dir" && exec "$PYTHON" -I -O $cmd ) \
    > "$WORK/$dir/logs/$name.out" 2> "$WORK/$dir/logs/$name.err"
  st=$?
  t1=$(date +%s)
  echo "$st" > "$WORK/status/$name.status"
  echo "  finished $name: exit $st (expected ${EXPECTS[$k]}), $((t1 - t0)) s"
}
echo "running $N runs (two at a time, one thread each)"
T0=$(date +%s)
i=0
while [ $i -lt $N ]; do
  run_one $i &
  P1=$!
  P2=""
  if [ $((i + 1)) -lt $N ]; then run_one $((i + 1)) & P2=$!; fi
  wait $P1
  [ -n "$P2" ] && wait $P2
  i=$((i + 2))
done
echo "all runs finished in $(( $(date +%s) - T0 )) s"

# ---- compare with the reference outputs ----
"$PYTHON" -I "$HERE/verify_compare.py" --bundle "$HERE" --work "$WORK" --mode "$MODE"
RC=$?
echo "logs and outputs kept in $WORK"
exit $RC
