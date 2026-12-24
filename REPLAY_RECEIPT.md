# Release replay

The frozen candidate package (40 files plus its `SHA256SUMS`) was replayed once, from a fresh extraction of a ZIP of
those files made read-only, before the release was assembled. `verify.sh` writes only into a separate work folder, so
no directory of the package had to stay writable.

The released files differ from the replayed bytes only as follows. In `paper/gkdv-virial.tex` the version, the DOI and
the repository address (as a footnote) were added to the first sentence of the data and code availability section, and
`paper/gkdv-virial.pdf` was rebuilt from that source with three runs of `pdflatex -halt-on-error` (21 pages, no
warnings; no numbered item was added, and the text differs from the replayed PDF only by the added words and the
footnote). In `README.md` the contents table lists the added records and the citation gives the version, the DOI and
the repository; `AI_INDEX.md` gained a version and DOI line and entries for the added records. `SHA256SUMS` was
regenerated and lists every file except itself. Added: this receipt, `CLAIM_BINDING.md`, `RESEARCH_GATES.json`,
`CITATION.cff`, `.zenodo.json` and `.github/workflows/verify.yml`. No code, certificate script, reference output or
run list changed.

- Replayed ZIP: SHA-256 `5ee69c13f50bc1fe78f7941a9f8cdc26413c562e3a0433e3f0d4afc980017c6c`.
- Started 2026-12-24T02:04:17Z; ended 2026-12-24T02:04:33Z (UTC).
- Machine: Apple M2 8 cores, 16 GB, macOS 27.3; one thread per process (OMP, OpenBLAS, MKL, vecLib, NumExpr and FLINT thread counts set
  to 1); two runs at a time, as `verify.sh` does.
- Interpreter: `python --version` gives `Python 3.13.5` (CPython); python-flint 0.9.0 FLINT 3.6.0 numpy 2.4.4 scipy 1.17.1.
- Command: `PYTHON=<that interpreter> VERIFY_WORKDIR=<a folder outside the package> ./verify.sh full`.

## Results

1. `SHA256SUMS` matched all 40 listed files before the run.
2. `./verify.sh full` exited 0 after 15.4 s wall and ended with
   `verify full: all 9 runs match the reference outputs`. Each of the 9 runs of `verify_runs.txt` gave its
   expected exit status and matched the reference outputs under the rules of `verify_compare.py` (verdict lines
   exactly; ball centres to max(1e-12, 1e-9 |c|) and intersecting the reference balls; exact rationals and decimals
   exactly; brackets intersecting; floating-point cross-check values to max(1e-8, 1e-6 |x|)): the two certificates
   (`cert_full`, claims (i)-(iii); `prop4_full`, claim (iv)) and the two floating-point cross-checks exited 0, and the
   five negative controls failed, as required. Every script ran as `python -I -O`. Peak resident memory of the run
   554 MB.
3. None of the 7 Python files contains an `assert` statement, so no check can be disabled by `python -O`.
4. The run changed no file of the read-only extraction: its hashes before and after the run are identical.

## Other runs

- Research CI on GitHub (ubuntu-24.04, CPython 3.13 from `actions/setup-python`, python-flint 0.9.0, NumPy 2.4.4,
  SciPy 1.17.1) checks `SHA256SUMS` and runs `./verify.sh quick` (all nine runs) on the committed tree; see the
  repository's Actions page. Timings are not compared.
- `ENVIRONMENT.md` gives the reference versions and timings of the producer's earlier runs, on macOS and on Linux.

This is a replay by the producer, not an independent reproduction.
