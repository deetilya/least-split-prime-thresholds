"""Standalone tests of the endpoints, exact field discriminants and signed symbols."""
from math import isqrt

A, C, N = 5460, 1_154_008, 40_000_000_000
B = 4*199**3
# Remove squares from the radicand, then find the actual field discriminant.
T = isqrt(N+2048)
a = bytearray([1])*(T+1)
for p in range(2, isqrt(T)+1):
    if a[p]:
        for j in range(p*p, T+1, p):
            a[j] = 0
sq = [p*p for p in range(2, T+1) if a[p]]
pr = [p for p in range(2, 252) if a[p]]
def fundamental(d):
    m = d
    for q in sq:
        if q > m:
            break
        while m % q == 0:
            m //= q
    D = -m if -m % 4 == 1 else -4*m
    # Cross-check the two congruence branches, using the same squarefree kernel.
    assert (D == -d) == ((d%4 == 3 and d == m) or
                         (d%16 in (4,8) and d == 4*m))
    return D == -d

def kron(D, p):
    if p == 2:
        return (0,1,0,-1,0,-1,0,1)[D%8]
    s, u, v = 1, D%p, p
    while u:
        while not u%2:
            u //= 2
            if v%8 in (3,5):
                s = -s
        if u%4 == v%4 == 3:
            s = -s
        u, v = v%u, u
    return s if v == 1 else 0

# Roots of X^2 - h*X + k mod p independently test all three splitting types.
roots = {}
for p in pr:
    for h in (0,1):
        R = [0]*p
        for t in range(p):
            R[(h*t-t*t)%p] += 1
        roots[p,h] = R
def check(d):
    if not fundamental(d):
        return None
    h = d%2
    k = (d+h)//4
    b = None
    for p in pr:
        s = kron(-d,p)
        assert roots[p,h][k%p] == 1+s and (s == 0) == (d%p == 0), (d,p,s)
        if s == 1 and b is None:
            b = p
    assert b is not None, d
    for e,cut in [(2,A),(3,C)]:
        assert d <= cut or 4*b**e < d, (d,b,e)
    return b

if not __debug__:
    raise RuntimeError("Run without -O or PYTHONOPTIMIZE to enable all checks.")
assert len(pr)==54
def window(z,w):
    pairs = [(d,p) for d in range(z-w,z+w+1) if (p:=check(d)) is not None]
    print('center',z,'radius',w,'fund',len(pairs),'neighbors',
          max(t for t in pairs if t[0]<z),(z,check(z)),min(t for t in pairs if t[0]>z),
          'largest b',max(pairs,key=lambda t:t[1]))
    return len(pairs)
amount = sum(window(z,2048) for z in (A,C,B,N))
extras = {3,4,7,8,11,12,16,20,23,27,32,44,48,63,64,75,80,99,147,180,300,
          5868,7392,656755,30942935860,4*46**6}
extras.update(4*p**e+j for p in pr for e in (2,3) for j in (-1,0,1))
ev = {d:check(d) for d in sorted(extras)}
print('extra probes',len(ev),'fund',sum(p is not None for p in ev.values()))
assert check(A)==37 and check(C)==73 and ev[5868] is ev[7392] is check(N) is None
assert ev[656755]==79 and ev[30942935860]==167
for d in [A,C]:
    p = check(d)
    print(d, 'symbols up to first split', [(q,kron(-d,q)) for q in pr if q<=p],
          'square and cube', 4*p*p,4*p**3)
assert 4*37**2 == 5476 > A and 4*73**3 == 1556068 > C
assert 11**5 < 4**9 and 8**25 > N*3**25 and 46*3**4 < 8**4
assert 4*46**6 < N and 4*17**2 < A and 4*17**3 < C
assert amount == 4982 and len(ev) == 347
print('PASS',amount,'fundamental in four windows, each checked at',len(pr),'primes')
