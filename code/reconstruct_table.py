"""Reconstruct A330162 through 1,154,008 with no input table.

Use --emit to print the two-column table alone, or --compare FILE to
compare every index and value after completing the enumeration.
"""
import argparse
from math import isqrt
from pathlib import Path

LIMIT = 1_154_008
PRIMES = [p for p in range(3, 200, 2) if all(p % i for i in range(2, isqrt(p) + 1))]


def first(d):
    if d % 8 == 7:
        return 2
    for p in PRIMES:
        if pow(-d, (p - 1) // 2, p) == 1:
            return p
    raise ArithmeticError(("no split prime through 199", d))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--compare", type=Path, metavar="FILE")
    options.add_argument("--emit", action="store_true")
    args = parser.parse_args()

    squarefree = bytearray([1]) * (LIMIT + 1)
    for a in range(2, isqrt(LIMIT) + 1):
        squarefree[a*a::a*a] = bytes(LIMIT // (a*a))

    def fundamental(d):
        return bool((d % 4 == 3 and squarefree[d]) or
                    (d % 16 in (4, 8) and squarefree[d // 4]))

    terms = []
    failures = []
    count = 0
    for d in range(1, LIMIT + 1):
        if not fundamental(d):
            continue
        count += 1
        p = first(d)
        if 4*p**2 >= d:
            failures.append((d, p))
        if 4*p**2 < d < 4*p**3:
            terms.append(d)

    result = count, len(failures), failures[-1], len(terms), terms[-1]
    if result != (350_782, 65, (5460, 37), 810, LIMIT):
        raise ArithmeticError(("unexpected totals", result))
    rows = list(enumerate(terms, 1))
    if args.emit:
        for i, d in rows:
            print(i, d)
        return

    print("fundamental", count, "square failures", len(failures),
          "last", failures[-1], "terms", len(terms), "largest", terms[-1])
    print("boundaries", [(d, first(d), 4*first(d)**2, 4*first(d)**3)
                         for d in (5460, LIMIT)])
    print("audit exclusions", [(d, d % 16, fundamental(d), first(d)) for d in (5868, 7392)])
    print("8^25 - 40000000000*3^25 =", 8**25 - 40_000_000_000*3**25,
          "4*46^6 =", 4*46**6)
    if args.compare is None:
        print("PASS independent reconstruction")
        return

    # No file is opened until all terms have been computed and checked.
    lines = args.compare.read_text(encoding="utf-8").splitlines()
    expected = [tuple(map(int, line.split())) for line in lines
                if line.strip() and not line.lstrip().startswith("#")]
    if rows != expected:
        raise ValueError("OEIS index or value mismatch")
    print("PASS exact OEIS index and value comparison", len(rows))


if __name__ == "__main__":
    main()
