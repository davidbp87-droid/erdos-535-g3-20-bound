#!/usr/bin/env python3
"""Variant SAT for #535 r=3 with clique at-most-2 constraints.
For each d, K_d = {d} U {d*p^a_p} U {d*q: q prime in (N/(2d),N/d]}
(cofactors pairwise coprime after removing conflicts) is a set in which
any 3 elements form a forbidden triple, so sum_{K_d} x <= 2.
Usage: sat535b.py N K solvername   (cadical|glucose|maple)
"""
import sys, time
sys.path.insert(0, "/tmp/pysat")
from math import gcd
from itertools import combinations
from pysat.solvers import Cadical195, Glucose4, MapleCM
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def primes_upto(n):
    s = bytearray(b"\x01")*(n+1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = b"\x00"*len(s[i*i::i])
    return [i for i in range(n+1) if s[i]]

def main():
    N, K = int(sys.argv[1]), int(sys.argv[2]); solver = sys.argv[3]
    t0 = time.time(); clauses = []
    for a, b, c in combinations(range(1, N+1), 3):
        g = gcd(a, b)
        if g == gcd(b, c) == gcd(a, c):
            clauses.append([-a, -b, -c])
    vpool = IDPool(start_from=N+1)
    clauses.extend(CardEnc.atleast(lits=list(range(1, N+1)), bound=K,
                   vpool=vpool, encoding=EncType.seqcounter).clauses)
    pr = primes_upto(N)
    nclique = 0
    for d in range(1, N+1):
        cof = [1]; used_primes = set()
        for p in pr:
            if p > N//d: break
            a = p
            while a*p <= N//d: a *= p
            cof.append(a); used_primes.add(p)
        for q in pr:
            if N/(2*d) < q <= N//d and q not in used_primes:
                cof.append(q)
        # verify pairwise coprime, drop conflicts greedily
        keep = []
        for c in cof:
            if all(gcd(c, k) == 1 for k in keep):
                keep.append(c)
        Kd = sorted(d*c for c in keep if d*c <= N)
        if len(Kd) >= 4:
            clauses.extend(CardEnc.atmost(lits=Kd, bound=2, vpool=vpool,
                           encoding=EncType.seqcounter).clauses)
            nclique += 1
    lp = [p for p in pr if N//2 < p <= N]
    for p, q in zip(lp, lp[1:]):
        clauses.append([-q, p])
    print(f"N={N} K={K} solver={solver} cliques={nclique} clauses={len(clauses)} gen={time.time()-t0:.1f}s", flush=True)
    Solver = {"cadical": Cadical195, "glucose": Glucose4, "maple": MapleCM}[solver]
    with Solver(bootstrap_with=clauses) as s:
        res = s.solve()
        print(f"result={'SAT' if res else 'UNSAT'} time={time.time()-t0:.1f}s", flush=True)
        if res:
            print("set:", sorted(v for v in s.get_model() if 1 <= v <= N), flush=True)

if __name__ == "__main__":
    main()
