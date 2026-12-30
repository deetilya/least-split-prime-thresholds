"""Standalone integer check of both finite ranges. Python >= 3.10."""
from math import isqrt

N = 40_000_000_000
P = [p for p in range(3, 200, 2) if all(p % i for i in range(2, isqrt(p)+1))]
def splits(d, p):
    return pow(-d, (p-1)//2, p) == 1

# 2 has been excluded. Small odd primes qualify throughout both intervals.
M, R = 16, [3, 4, 8, 11]
for p in P:
    if p <= 17:
        R = [r+j*M for r in R for j in range(p) if not splits(r+j*M, p)]
        M *= p
if (M, len(R)) != (4_084_080, 36_288):
    raise ArithmeticError("unexpected wheel size")
print("modulus", M, "residues", len(R))

# Bit j indicates whether p splits at d = j*M. Repeat the pattern
# far enough to allow reading from any initial shift below p.
patterns = []
for p in P:
    if p > 17:
        cycle = sum(1 << j for j in range(p) if splits(j*M, p))
        blocks = N//M//p + 2
        rep = ((1 << (blocks*p)) - 1) // ((1 << p) - 1)
        patterns.append((p, pow(M, -1, p), cycle*rep))

for lo, hi, e in [(5460, 1154008, 2), (1154008, N, 3)]:
    checked = 0
    for r in R:
        # Bit k of prefix(x) is set exactly when r + k*M <= x.
        def prefix(x):
            return (1 << ((x-r)//M+1)) - 1
        left = prefix(hi) ^ prefix(lo)
        checked += left.bit_count()
        for p, inv, pattern in patterns:
            if not left:
                break
            shift = r*inv % p
            left &= ~(pattern >> shift) | prefix(4*p**e)
        if left:
            raise ArithmeticError(("uncovered", r, left, e))
    if checked != {2: 10_205, 3: 355_399_052}[e]:
        raise ArithmeticError(("unexpected candidate count", e, checked))
    print("exponent", e, "interval", (lo, hi), "after CRT", checked, "uncovered", 0)
print("PASS")
