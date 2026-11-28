# Referee checks for BARRIER.md: seed (Lemma 5), Lemma 8 numerics, Section 6 numerics, Lemma 1 identity,
# Lemma 4 constants. Exact rational arithmetic where claimed.
from fractions import Fraction as F
from sympy import primerange, prime, isprime, nextprime
import math, random

ps = list(primerange(7, 272))
print("primes 7..271:", len(ps))
sk = sum(F(1, l) for l in ps)
a = F(31, 30) * sk
print("31/30*sigma(s_k) < 1:", a < 1, " 31/30*(sigma+1/277) >= 1:", F(31,30)*(sk+F(1,277)) >= 1)
print("277 prime:", isprime(277), " next prime after 271:", nextprime(271))
Ds = 1 - a
print("D_s =", float(Ds), " sigma(s_k) =", float(sk), " 0.89/D_s =", float(F(89,100)/Ds))
print("sigma(30) =", F(1,2)+F(1,3)+F(1,5))
# Lemma 8
s55 = sum(F(1, prime(i)) for i in range(1, 56))
print("p_55 =", prime(55), " sum 1/p first 55 =", float(s55), " 2*sqrt(.99) =", 2*math.sqrt(.99),
      " exact s55^2 < 4*0.99:", s55**2 < F(396,100))
pr56 = math.prod(prime(i) for i in range(1, 57))
print("prod first 56 primes > 10^105:", pr56 > 10**105, " log10 =", math.log10(pr56))
# Section 6
print("2*3*...*19 =", math.prod(primerange(2, 20)), " sum 1/p first 14 =", float(sum(F(1, prime(i)) for i in range(1, 15))),
      " 2*sqrt(.97) =", 2*math.sqrt(.97))
# Lemma 1 identity, random rational check
for _ in range(5):
    sm = F(random.randint(1, 10**6), 10**6) + 1; skk = F(random.randint(1, 10**6), 10**6) / 2
    m = random.randint(2, 10**9); k = random.randint(2, 10**9)
    d = 1 - sm*skk
    if d <= 0: continue
    p = (skk + F(k, m))/d; r = (sm + F(m, k))/d
    assert (sm + 1/p)*(skk + 1/r) == 1
    # cycle-equation check (real form): k r - m' p = m, m p - k' r = k
    assert k*r - m*sm*p == m and m*p - k*skk*r == k
print("Lemma 1 identity + real cycle equations: OK on random rationals")
# Lemma 4 constants
print("0.3*0.94/0.81 =", 0.3*0.94/0.81, " 1.06/0.59 =", 1.06/0.59, " 0.94/0.9 =", 0.94/0.9)
print("Q needed for 0.348 Q^(2/3) >= (2Q)^(5/8): Q >=", (2**(5/8)/0.348)**24)
print("theta/(1-theta^2) =", F(3,4)/(1-F(9,16)), " theta^2/(1-theta^2) =", F(9,16)/(1-F(9,16)))
print("1/log(4/3) =", 1/math.log(4/3), " 2^L exponent 3.5*ln2 =", 3.5*math.log(2))
