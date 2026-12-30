"""Rational checks for the inequalities in the two analytic arguments."""
from fractions import Fraction as Q
from math import factorial, prod

def require(b):
    if not b:
        raise ArithmeticError

# exp(1) lies between sum_0^3 1/j! and this plus a geometric majorant.
lower = sum(Q(1, factorial(j)) for j in range(4))
upper = lower + Q(1, factorial(4))/(1-Q(1, 5))
require(lower == Q(8, 3) and upper < Q(11, 4))
N = 40_000_000_000
require(lower**25 > N and lower**4 > 46 and upper**9 < (Q(11, 4))**9 < 11**4)
require(4*46**6 < N)
c = Q('1.075')
require(c == Q(43, 40) and c*25+19 == Q('45.875') < 46 and 6*c == Q('6.45') < 46)
print("primary: 4*46^6 =", 4*46**6, "N =", N, "margin =", N-4*46**6)

# Grenie-Molteni smoothed theorem 1.1. Substitute n=2, u=46y, D<=25y.
A = Q('0.5375')*25 - Q('1.0355')*2 + Q('5.3879')
B = Q('1.0155')*25 - Q('2.1041')*2 + Q('8.3419')
C = 25 - Q('1.415')*2 + 4
require(A == Q('16.7544') and B == Q('29.5212') and C == Q('26.17'))
lo = Q(46**2, 2) - 46*A - 8 - B - C/46**2
# omega(d) <= 2+log(d)/log(11). Cases beyond r=4 use primes >= 11.
for r in range(2,5):
    require(prod([2,3,5,7][:r]) >= 11**(r-2))
# pi(6q+r) <= 2q+1+[r>=1]+[r>=5] <= (6q+r)/3+2 for q>=1.
for r in range(6):
    require(1+(r>=1)+(r>=5) <= Q(r, 3)+2)
hi = 8*(Q(46,3)+2+2+25*Q(4,9))
require(lo == Q(1321251731, 5290000) > 249 and hi == Q(2192,9) < 244)
print("alternative: lower coefficient", lo, "> 249 > 244 >", hi, "upper coefficient")
print("PASS")
