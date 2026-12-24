# Submission — Erdős Problem #535, r=3 (finite partial result)

**Author:** David Balsa <davidbp87@gmail.com>
**Consent to publish:** yes.
**AI disclosure:** This work was produced with Muse Spark 1.3 (AI agent)
under David Balsa's authorisation. David authorised the work and did not
personally check the mathematics. No peer review is claimed.

## Claim
$g_3(20)\le216$, witnessed by the admissible 20-set
21, 25, 28, 40, 48, 60, 63, 66, 70, 72, 80, 96, 125, 160, 180, 189,
192, 196, 198, 216 (no three elements with equal pairwise gcds),
found by SAT search and checked directly from the definition.
Also an independent 19-set in $[1,192]$ witnessing $g_3(19)\le192$.

## What is not claimed
$g_3(19)$, $g_3(20)$ exact values and all asymptotics: not claimed.
UNSAT attempts at $N=188,191$ for $K=19$ were inconclusive
(>24 CPU-min each, shared CPU). The asymptotic problem is claimed
solved by Dec 2026 Lean work conditional on OpenAI's sunflower
proof; erdosproblemaday still lists #535 open. No prize eligibility
is claimed.

## Method and verification
SAT encoding: one clause per forbidden triple, sequential-counter
cardinality, symmetry breaking on primes $>N/2$ (`sat535.py`,
CaDiCaL via python-sat); clique-constraint variant `sat535b.py`;
simulated annealing `anneal535.c` for near-misses. Independent
verifier `verify535.py`: witnesses from the definition, brute-force
$f_3(N)$, $N\le24$, negative controls.

## Prior work / novelty search
OEIS, Zenodo/DataCite, arXiv/Dec-2026 claims and erdosproblemaday
checked 2026-12-24; prior finite frontier $177\le g_3(19)\le192$,
no $g_3(20)$ bound found. Search-limited, not a priority proof.
