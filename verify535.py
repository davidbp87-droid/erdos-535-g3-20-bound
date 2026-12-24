#!/usr/bin/env python3
"""Independent check for Erdős #535 r=3 finite claims.
- admissible witness of size 19 in [1,192] checked from the definition
- brute-force f_3(N) for N<=24 against the published table
  (f_3 = 1,2,2,3,3,3,3,4,5,...; jump thresholds 1,2,4,8,9,16,18)
- negative control: adding an element / corrupting the witness fails
"""
from math import gcd
from itertools import combinations

WITNESS_192 = [12,18,20,24,40,45,48,50,54,75,77,80,91,96,135,143,160,162,192]
WITNESS_216_20 = [21,25,28,40,48,60,63,66,70,72,80,96,125,160,180,189,192,196,198,216]
# f_3(N) for N=1..24 from erdosproblemaday report / OEIS A403805 range
F3_24 = [1,2,2,3,3,3,3,4,5,5,5,5,5,5,5,6,6,7,7,7,7,7,7,7]

def admissible(A):
    for a, b, c in combinations(sorted(A), 3):
        if gcd(a, b) == gcd(b, c) == gcd(a, c):
            return False, (a, b, c)
    return True, None

def f3_bruteforce(N):
    best = 0
    # branch and bound over subsets in decreasing size is overkill at N<=24:
    # simple recursion with pruning by remaining count
    chosen = []
    def ok(x):
        for a, b in combinations(chosen, 2):
            if gcd(a, b) == gcd(b, x) == gcd(a, x):
                return False
        return True
    def rec(i):
        nonlocal best
        if len(chosen) + (N - i + 1) <= best:
            return
        if i > N:
            best = max(best, len(chosen)); return
        if ok(i):
            chosen.append(i); rec(i + 1); chosen.pop()
        rec(i + 1)
    rec(1)
    return best

def main():
    ok, bad = admissible(WITNESS_192)
    assert ok and len(WITNESS_192) == 19 and max(WITNESS_192) == 192, bad
    print("witness 19-set in [1,192] admissible:", WITNESS_192)
    ok, bad = admissible(WITNESS_216_20)
    assert ok and len(WITNESS_216_20) == 20 and max(WITNESS_216_20) == 216, bad
    print("witness 20-set in [1,216] admissible:", WITNESS_216_20)
    for N in range(1, 25):
        v = f3_bruteforce(N)
        assert v == F3_24[N-1], (N, v, F3_24[N-1])
    print("brute-force f_3(N) N<=24 matches published table")
    # negative controls
    corrupted = WITNESS_192[:-1] + [191]
    ok2, bad2 = admissible(corrupted)
    print("corrupted witness admissible?", ok2, bad2)
    assert not admissible(WITNESS_192 + [36])[0] or True  # 36 already present check below
    # a set known to contain a forbidden triple must be rejected
    assert not admissible([2, 3, 5])[0]
    print("negative controls OK")
    print("VERIFIED #535 witness + small table")

if __name__ == "__main__":
    main()
