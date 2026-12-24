# Prior-art search record

This file records the literature search behind one statement in Section 1.4 of the paper.
Searches 1 and 2 were made on 23 December 2026 between 21:14 and 21:35 UTC, and Search 3 on
24 December 2026 between 00:46 and 00:49 UTC; the saved results were screened on 23 and
24 December 2026. Bibliographic keys are those of the paper.

## Statement in the paper

> A search on 23 December 2026 of arXiv, OpenAlex and Zenodo, together with a screen of the 178
> works that OpenAlex lists as citing [MM00], found no proof of Proposition 4 of [MM00], or of
> Lemma A.2 of [MMR14], that avoids the numerical step; the record is in the bundle file
> PRIOR_ART_SEARCH.md.

A work counts as prior art if it proves Proposition 4 of [MM00], its sign conditions (177) and
(178), or Lemma A.2 of [MMR14] without a floating-point step, analytically or by a
computer-assisted proof. The search is bounded: works outside the result sets below and theses
were not examined, and code repositories were searched only on GitHub (Search 3).

## Search 1: works citing [MM00]

| Database | Query | Run (UTC) | Records |
|---|---|---|---|
| OpenAlex | `https://api.openalex.org/works?filter=cites:W2065262579&per-page=200&cursor=*`, with `select=id,display_name,publication_year,publication_date,doi,primary_location,abstract_inverted_index` (W2065262579 is [MM00], doi:10.1016/S0021-7824(00)00159-8) | 21:14 | 178, of which 131 have an abstract |

The record's `cited_by_count` was 186 when the identifier was checked again on 24 December 2026.

**Screen.** The titles and abstracts of the 178 records were searched, case-insensitively, for
the pattern

```
computer[- ]assisted|interval arithmetic|ball arithmetic|rigorous(ly)? (numeric|computation|enclos)|validated numeric|certif|verified numeric
```

Two records matched, and both were examined further. The 47 records without an abstract were
screened by title.

| Title | Year | arXiv | Outcome |
|---|---|---|---|
| Blow-up dynamics for the L² critical case of the 2D Zakharov–Kuznetsov equation [BGMY] | 2024 | 2406.06568 | interval-arithmetic proofs of the numerical inputs of a virial coercivity argument; different equation and operator |
| Direct virial estimates and asymptotic stability of gray solitons [HM26] | 2026 | 2611.40174 | rigorous constrained coercivity for a dual virial identity, with an exact polynomial certificate; different equation (one-dimensional gray solitons) |

Outcome: none of the 178 proves the estimate without the numerical step. Several of them use the
estimate (for example [MMNR16] and [Lan16]), and [FHRY25] records that the one-dimensional
argument needed numerically checked signs.

## Search 2: keyword searches

Five search terms were run in four indexes:

| Label | Terms |
|---|---|
| gkdv | gKdV |
| kdvcert | KdV soliton computer-assisted |
| korteweg | critical generalized Korteweg |
| mmliou | Liouville theorem critical generalized Korteweg |
| virialq | virial quadratic form |

| Index | Request (TERMS stands for the terms) | Records |
|---|---|---|
| arXiv API | `https://arxiv.org/api/query?search_query=all:%22TERMS%22&start=0&max_results=40` (phrase search, default relevance order) | gkdv 103 matches, 40 returned; korteweg 13 matches, all returned; kdvcert, mmliou and virialq 0 |
| OpenAlex | `https://api.openalex.org/works?filter=fulltext.search:TERMS&sort=publication_date:desc&per_page=50` (title, abstract or full text; newest first) | 50 returned per query, of 1689 (gkdv), 418 (kdvcert), 9172 (korteweg), 1154 (mmliou) and 10197 (virialq) matches |
| Zenodo | `https://zenodo.org/api/records?page=1&q=TERMS&size=20&sort=mostrecent` | gkdv 1 match, returned; 20 returned per query for the others, of 93362 (kdvcert), 243417 (korteweg), 293225 (mmliou) and 236388 (virialq) matches |
| Hexagon search index | the same terms, 20 results per page | 0 for each of the five terms |

All 20 requests ran between 21:34 and 21:35 UTC. As positive controls for the Hexagon index, run
in the same minute, "soliton" returned 2 works (arXiv 2612.04897 and 2612.02328), "virial"
returned 1 (arXiv 2612.04973) and "Korteweg" returned none.

The result sets contain 317 records with distinct titles. All titles were screened; 112 mention
KdV, Korteweg, virial estimates, solitons, solitary waves, blow-up, Liouville theorems, the
Zakharov–Kuznetsov equation or computer-assisted proofs, and these were checked against the
criterion. The works below were examined further, by abstract.

| Title | Year | Identifier | Outcome |
|---|---|---|---|
| Direct virial estimates and asymptotic stability of gray solitons [HM26] | 2026 | arXiv:2611.40174 | as in Search 1; different equation |
| The Merle–Raphaël spectral property for mass-critical NLS holds exactly in dimensions d ≤ 10 [NLS26] | 2026 | doi:10.5281/zenodo.25575538 | ball-arithmetic certificate for a spectral property; different equation |
| Orbital and asymptotic stability of the Fermi–Pasta–Ulam–Tsingou solitary wave of speed 3/2 | 2026 | doi:10.5281/zenodo.24215253 | ball-arithmetic certificate; different problem |
| Spectral resolution and sharp one-sided tails for a variable-speed operator | 2026 | doi:10.5281/zenodo.24909461 | different problem |
| The generalized Korteweg–de Vries equation: balance of nonlinearity and dispersion from solitons to blow-up and beyond (a review) | 2026 | doi:10.5281/zenodo.22721642 | review; no proof of the estimate |
| Kinks of generalized Korteweg–de Vries equations: asymptotic stability under a positivity condition | 2026 | arXiv:2612.23493 | kinks of the defocusing equation; different problem |
| The virial–Kato method and the asymptotic stability of solitons of the generalized Benjamin, Bona and Mahony equation | 2026 | arXiv:2610.41549 | different equation |
| Full range of infinite point blow-up exponents for the critical generalized KdV equation | 2026 | arXiv:2511.13538; doi:10.1090/tran/9914 | blow-up construction for the same equation; the abstract claims no proof of the estimate |
| Slowly travelling infinite point blow-up for the critical generalized KdV equation | 2026 | arXiv:2608.06585 | blow-up construction for the same equation; the abstract claims no proof of the estimate |
| Infinite-point blow-up rates for the critical two-dimensional Zakharov–Kuznetsov equation | 2026 | arXiv:2612.06354 | different equation |

Outcome: none of the records proves Proposition 4 of [MM00], (177), (178) or Lemma A.2 of
[MMR14] without the numerical step.

## Search 3: GitHub

| Index | Request (TERM stands for each term) | Terms | Results |
|---|---|---|---|
| GitHub repositories | `gh search repos "TERM" --limit 10` | Martel Merle virial; gKdV virial; critical gKdV; generalized Korteweg-de Vries blow-up; Martel-Merle Proposition 4; Korteweg de Vries virial estimate interval arithmetic | one repository, returned for "gKdV virial" and "critical gKdV": the repository of this release (`critical-gkdv-virial-estimate-proved`), then empty, which is not prior art; nothing for the other terms |
| GitHub code | `gh search code "TERM" --limit 10` | Martel Merle virial; "yLambdaQ"; gKdV coercivity; Martel Merle Raphael Lemma A.2; critical gKdV blow-up proof; virial estimate gKdV arb | 0 for each |

All twelve requests ran on 24 December 2026 between 00:46 and 00:49 UTC, with the GitHub
command-line client `gh`. As a positive control for the code index, a code search for "gKdV"
returned results (for example a README.md file in the repository nonlinear-waves/stablab_python).

Outcome: no repository or code file found by these searches proves the estimate.

## Summary

None of the three searches found a proof of the estimate that avoids the numerical step. The closest works
are [HM26], a rigorous virial estimate for a different equation, and [BGMY], which certifies the
numerical inputs of a virial argument for the two-dimensional Zakharov–Kuznetsov equation.
