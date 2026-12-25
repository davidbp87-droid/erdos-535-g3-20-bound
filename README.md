# Erdős #535 (r=3) — g_3(20) ≤ 216 witness (finite partial result)

## Correction / follow-up (2026-12-25)

Correction / follow-up (2026-12-25, review): another reader claimed g_3(19) <= 192 on 24 December 2026. The 19-set in [1,192] below is therefore an independent witness for that bound, not a new one. The main claim of this package, g_3(20) <= 216, is unaffected.

$f_r(N)$ is the largest size of $A\subseteq\{1,\dots,N\}$ with no $r$
distinct elements whose pairwise gcds are all equal;
$g_3(k)=\min\{N:f_3(N)\ge k\}$. The asymptotic estimate of $f_r(N)$
is claimed solved in Dec 2026 Lean work (Hughes, conditional on
OpenAI's sunflower proof; Plasma AI), while erdosproblemaday still
lists #535 open; this package makes no asymptotic claim and no
prize claim. It is finite $r=3$ data only.

## Result
An admissible 20-set in $[1,216]$:
$$21,25,28,40,48,60,63,66,70,72,80,96,125,160,180,189,192,196,198,216$$
hence $g_3(20)\le216$ and $f_3(216)\ge20$. We found no published
$g_3(20)$ bound (search-limited, below); the previous finite frontier
we found was $177\le g_3(19)\le192$ (erdosproblemaday PARTIAL
submission hjuxjk, 2026-12-24; LRAT-certified to $N=176$,
solver-only UNSAT $177$–$184$, $185$–$191$ not run there).
We also record a 19-set in $[1,192]$ (independent witness for
$g_3(19)\le192$):
$$12,18,20,24,40,45,48,50,54,75,77,80,91,96,135,143,160,162,192.$$

## What is not claimed
$g_3(19)$ and $g_3(20)$ are not determined. Our UNSAT attempts at
$N=188,191$ (K=19) were inconclusive after >24 CPU-minutes each
under shared CPU (see `results535.log`); simulated annealing found
only cost-1 near-misses for $K=19$, $185\le N\le191$, consistent
with but not proving $g_3(19)=192$.

## Reproduce
```
pip install python-sat   # provides CaDiCaL/Glucose/MapleCM
python3 sat535.py 220 20     # SAT witness search (finds max element 216)
python3 sat535.py 192 19
gcc -O2 -o anneal535 anneal535.c -lm && ./anneal535 192 19 2000000 1
python3 verify535.py         # independent check from the definition
```
`verify535.py` checks both witnesses triple-by-triple from the
definition, brute-force $f_3(N)$ for $N\le24$ against the published
table, and negative controls. `sat535b.py` is the clique-constraint
encoding variant used for the UNSAT attempts.

## Novelty search (2026-12-24, search-limited)
OEIS A403805 ($f_3$ to $N\le80$ in entry), erdosproblemaday report
($f_3$ exact to 125) and submissions hjuxjk ($g_3$ to 19) and
mp7vmf ($f_4,f_5,f_6$ tables), Zenodo/DataCite Dec 2026, arXiv/claims
Dec 2026 checked; no $g_3(20)$ value or bound found. Not a proof of
priority.

AI disclosure: produced with Muse Spark 1.3 under David Balsa's
authorisation; David did not personally check the mathematics.
No peer review claimed.
