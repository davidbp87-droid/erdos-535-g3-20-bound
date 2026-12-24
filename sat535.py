#!/usr/bin/env python3
"""SAT decision for Erdős #535 r=3: is there an admissible set of size K
in [1,N]? Clauses: one per forbidden triple (equal pairwise gcds),
cardinality >=K (sequential counter), symmetry breaking on primes >N/2.
Usage: sat535.py N K [time_limit_seconds]  (uses python-sat CaDiCaL)
"""
import sys, time
sys.path.insert(0, "/tmp/pysat")
from math import gcd
from itertools import combinations
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def main():
    N, K = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    clauses = []
    for a, b, c in combinations(range(1, N+1), 3):
        g = gcd(a, b)
        if g == gcd(b, c) == gcd(a, c):
            clauses.append([-a, -b, -c])
    print(f"N={N} K={K} triple_clauses={len(clauses)} gen={time.time()-t0:.1f}s", flush=True)
    vpool = IDPool(start_from=N+1)
    card = CardEnc.atleast(lits=list(range(1, N+1)), bound=K,
                           vpool=vpool, encoding=EncType.seqcounter)
    clauses.extend(card.clauses)
    # symmetry: primes in (N/2, N] interchangeable; order them decreasing
    def is_prime(n):
        return n > 1 and all(n % p for p in range(2, int(n**0.5)+1))
    lp = [p for p in range(N//2+1, N+1) if is_prime(p)]
    for p, q in zip(lp, lp[1:]):
        clauses.append([-q, p])
    print(f"total_clauses={len(clauses)} large_primes={len(lp)}", flush=True)
    with Cadical195(bootstrap_with=clauses) as s:
        res = s.solve()
        print(f"result={'SAT' if res else 'UNSAT'} time={time.time()-t0:.1f}s", flush=True)
        if res:
            model = [v for v in s.get_model() if 1 <= v <= N]
            print("set:", sorted(model), "size", len(model), flush=True)

if __name__ == "__main__":
    main()
