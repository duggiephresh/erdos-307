"""Polynomial identities used in NOTE-4.md, checked symbolically (sympy).

Run: python3 -I identities.py > identities.out   (a few seconds)
Each line prints the section of NOTE-4 it supports (the labels are NOTE-4's section numbers) and OK; any failure raises.
"""
import sympy as sp

M, A, N, B, p, q, x, y, z, j = sp.symbols('M A N B p q x y z j')
m, a, d, n, r, u, v, b, h, k, c = sp.symbols('m a d n r u v b h k c')
s, t, T = sp.symbols('s t T')


def ok(label, expr):
    assert sp.expand(expr) == 0, (label, sp.factor(expr))
    print('OK', label)


D = M * N - A * B
Tm = M * N

# §1.1 child gap after appending p to P and q to Q
Mc, Ac, Nc, Bc = M * p, A * p + M, N * q, B * q + N
dchild = Mc * Nc - Ac * Bc
ok('§1.1 child gap d = D p q - A N p - M B q - M N', dchild - (D * p * q - A * N * p - M * B * q - M * N))
# §1.1 the play identity
ok('§1.1 play identity (D p - M B)(D q - A N) = T^2 + D d', (D * p - M * B) * (D * q - A * N) - (Tm ** 2 + D * dchild))
# §1.2 forced closers satisfy the frame A' = N', B' = M'
pf, qf = (N ** 2 + M * B) / D, (M ** 2 + A * N) / D
ok('§1.2 frame at forced closers: A p + M = N q', sp.together(A * pf + M - N * qf).as_numer_denom()[0])
ok('§1.2 frame at forced closers: B q + N = M p', sp.together(B * qf + N - M * pf).as_numer_denom()[0])
# §1.3 the two divisibilities are equivalent when gcd(D, MN) = 1
ok('§1.3 A(N^2 + MB) = N(M^2 + AN) - M D', A * (N ** 2 + M * B) - (N * (M ** 2 + A * N) - M * D))
ok('§1.3 B(M^2 + AN) = M(N^2 + MB) - N D', B * (M ** 2 + A * N) - (M * (N ** 2 + M * B) - N * D))

# §2.1 square gate and shift
Tp = M ** 2 + N ** 2
ok('§2.1 T\' + 2T = (M + N)^2', Tp + 2 * Tm - (M + N) ** 2)
ok('§2.1 T\' - 2T = (M - N)^2', Tp - 2 * Tm - (M - N) ** 2)
As, Bs = N + j * M, M - j * N
ok('§2.1 A = N + jM, B = M - jN gives T\' = AN + BM = M^2 + N^2', As * N + Bs * M - Tp)
ok('§2.1 (s - j)(t + j) = 1 with s = A/M, t = B/N', sp.together((As / M - j) * (Bs / N + j) - 1).as_numer_denom()[0])
# §2.3 determinant recovery: AN and BM are the roots of z^2 - T'z + T(T - D)
Tpg = A * N + B * M
ok('§2.3 (z - AN)(z - BM) = z^2 - T\'z + T(T - D)', (z - A * N) * (z - B * M) - (z ** 2 - Tpg * z + Tm * (Tm - D)))
# §2.4 second derivative: (sum 1/p)(sum 1/q) = M''/M when N = M'  (s = N/M, t = N'/N, M'' = N')
# (identity of rationals; checked numerically in exact_checks.py)

# §2.5 the determinant line and its divisor forms
# two primes: n = pq, n' = p + q
ok('§2.5 (mp - a)(mq - a) - (md + a^2) = m(m n - a n\' - d), n = pq',
   (m * p - a) * (m * q - a) - (m * d + a ** 2) - m * (m * p * q - a * (p + q) - d))
# three primes: n = pqr, n' = pq + pr + qr, G = mp - a
G = m * p - a
lhs = (G * q - a * p) * (G * r - a * p) - (G * d + a ** 2 * p ** 2)
rhs = G * (m * p * q * r - a * (p * q + p * r + q * r) - d)
ok('§2.5 (Gq - ap)(Gr - ap) - (Gd + a^2 p^2) = G(m n - a n\' - d), n = pqr', lhs - rhs)

# §3.2 mixed triple: two added primes x, y on P and one z on Q, with core (u, a, v, b), D = uv - ab
Dm = u * v - a * b
eq1 = a * x * y + u * (x + y) - v * z        # P-side equation  A' = N'
eq2 = b * z + v - u * x * y                  # Q-side equation  B' = M'
elim = sp.expand(b * eq1 + v * eq2)          # eliminates z
ok('§3.2 b*eq1 + v*eq2 = -(D xy - ub(x + y) - v^2)', elim + (Dm * x * y - u * b * (x + y) - v ** 2))
ok('§3.2 (Dx - ub)(Dy - ub) = (ub)^2 + D v^2 on D xy - ub(x+y) = v^2',
   (Dm * x - u * b) * (Dm * y - u * b) - ((u * b) ** 2 + Dm * v ** 2) - Dm * (Dm * x * y - u * b * (x + y) - v ** 2))

# §3.3 the 2+1 quartic: x + y = 1/T - s, xy = -hT(T - t)  =>  [T(x - y)]^2 = F(T)
F = (1 - s * T) ** 2 + 4 * h * T ** 3 * (T - t)
sx, px = 1 / T - s, -h * T * (T - t)
ok('§3.3 T^2[(x+y)^2 - 4xy] = (1 - sT)^2 + 4hT^3(T - t)', sp.together(T ** 2 * (sx ** 2 - 4 * px) - F).as_numer_denom()[0])

# §3.3 the triple-root family: for q a root of 3q^2 + 6q - 1, h = 1/(4q), s = (1 + 3q)/(2q), t = 3 + q,
# F = 4h (T - 1)^3 (T - q)
qq = sp.symbols('qq')
Ffam = F.subs({h: 1 / (4 * qq), s: (1 + 3 * qq) / (2 * qq), t: 3 + qq})
numf = sp.together(Ffam - (T - 1) ** 3 * (T - qq) / qq).as_numer_denom()[0]
ok('§3.3 family: F - 4h(T - 1)^3(T - q) = 0 modulo 3q^2 + 6q - 1',
   sp.rem(sp.expand(numf), 3 * qq ** 2 + 6 * qq - 1, qq))

# §4.3 deletion quartic: gate at T with x = M/N and gate at T/p (sigma drops by c)
X = sp.symbols('X')
quartic = (X ** 2 - c * X + 1) ** 2 - 4 * X ** 2
ok('§4.3 (X^2 - cX + 1)^2 - 4X^2 = (X^2 - (c+2)X + 1)(X^2 - (c-2)X + 1)',
   quartic - (X ** 2 - (c + 2) * X + 1) * (X ** 2 - (c - 2) * X + 1))
sig = X + 1 / X - c
ok('§4.3 X^2[(X + 1/X - c)^2 - 4] = quartic', sp.together(X ** 2 * (sig ** 2 - 4) - quartic).as_numer_denom()[0])
# §4.3 the Jacobian is E_c for every c: the invariants of the quartic aX^4 + bX^3 + cX^2 + dX + e are
# I = 12ae - 3bd + c^2 and J = 72ace + 9bcd - 27ad^2 - 27eb^2 - 2c^3; the Jacobian Y^2 = X^3 - 27IX - 27J has
# c4 = 1296 I = 3^4 * 16 I and c6 = 23328 J = 3^6 * 32 J, while E_c: V^2 = X^3 + (c^2 - 8)X^2 + 16X has c4 = 16 I, c6 = 32 J
qa, qb, qc, qd, qe = [sp.Poly(quartic, X).coeff_monomial(X ** i) for i in (4, 3, 2, 1, 0)]
I4 = 12 * qa * qe - 3 * qb * qd + qc ** 2
J4 = 72 * qa * qc * qe + 9 * qb * qc * qd - 27 * qa * qd ** 2 - 27 * qe * qb ** 2 - 2 * qc ** 3
tt = c ** 2
ok('§4.3 I = c^4 - 16c^2 + 16', I4 - (c ** 4 - 16 * c ** 2 + 16))
ok('§4.3 J = -2t^3 + 48t^2 - 240t - 128, t = c^2', J4 - (-2 * tt ** 3 + 48 * tt ** 2 - 240 * tt - 128))
a2e, a4e = c ** 2 - 8, 16                    # E_c: a1 = a3 = a6 = 0
c4E = 16 * a2e ** 2 - 48 * a4e               # b2^2 - 24 b4 with b2 = 4a2, b4 = 2a4
c6E = -64 * a2e ** 3 + 288 * a2e * a4e       # -b2^3 + 36 b2 b4
ok('§4.3 c4(E_c) = 16 I', c4E - 16 * I4)
ok('§4.3 c6(E_c) = 32 J', c6E - 32 * J4)
ok('§4.3 Jacobian Y^2 = X^3 - 27IX - 27J: c4 = 3^4 c4(E_c), c6 = 3^6 c6(E_c)',
   (-48 * (-27 * I4) - 3 ** 4 * c4E) + (-864 * (-27 * J4) - 3 ** 6 * c6E))

# §5.6 determinant collision: core (M, A, N, B), d = MN - AB, c = MB; extend P by (a, x) or by (b, y)
dc, cc = M * N - A * B, M * B
uu, vv = a * dc - cc, b * dc - cc
xx, yy = b + k * vv, a + k * uu


def gap_two(e1, e2):  # gap after adding e1, e2 to P
    Mn = M * e1 * e2
    An = A * e1 * e2 + M * (e1 + e2)
    return Mn * N - An * B


common = a * b * dc - cc * (a + b) + k * uu * vv
ok('§5.6 D(P + {a, x}) = abd - c(a + b) + kuv', gap_two(a, xx) - common)
ok('§5.6 D(P + {b, y}) = abd - c(a + b) + kuv', gap_two(b, yy) - common)
kk = h * (2 + h * dc)
ok('§5.6 (1 + hd)^2 uv = d D + c^2 when k = h(2 + hd)', (1 + h * dc) ** 2 * uu * vv - (dc * common.subs(k, kk) + cc ** 2))
print('all identities OK')
