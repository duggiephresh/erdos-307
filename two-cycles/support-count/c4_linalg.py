"""Small pure-Python float linear algebra. certify_c4.py uses it only to SUGGEST parameters; no certified bound uses it."""
from math import sqrt, log2, hypot


def zeros(n, m=None):
    m = n if m is None else m
    return [[0.0] * m for _ in range(n)]


def eye(n):
    a = zeros(n)
    for i in range(n):
        a[i][i] = 1.0
    return a


def mm(a, b):
    n, k, m = len(a), len(b), len(b[0])
    bt = list(zip(*b))
    return [[sum(a[i][t] * bt[j][t] for t in range(k)) for j in range(m)] for i in range(n)]


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def add(a, b, ca=1.0, cb=1.0):
    return [[ca * x + cb * y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def scal(c, a):
    return [[c * x for x in r] for r in a]


def outer(v, w=None):
    w = v if w is None else w
    return [[x * y for y in w] for x in v]


def kron(a, b):
    n, m = len(a), len(b)
    out = zeros(n * m)
    for i in range(n):
        for j in range(n):
            aij = a[i][j]
            if aij == 0.0:
                continue
            for k in range(m):
                for l in range(m):
                    out[i * m + k][j * m + l] = aij * b[k][l]
    return out


def jacobi(a, tol=1e-15, maxsweep=100):
    """Eigen-decomposition of a real symmetric matrix. Returns (eigenvalues, V) with columns of V eigenvectors."""
    n = len(a)
    a = [row[:] for row in a]
    v = eye(n)
    for _ in range(maxsweep):
        off = sum(a[i][j] ** 2 for i in range(n) for j in range(n) if i != j)
        scale = sum(a[i][i] ** 2 for i in range(n)) + 1e-300
        if off <= tol * tol * scale:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                apq = a[p][q]
                if abs(apq) < 1e-300:
                    continue
                theta = (a[q][q] - a[p][p]) / (2.0 * apq)
                t = (1.0 if theta >= 0 else -1.0) / (abs(theta) + sqrt(theta * theta + 1.0))
                c = 1.0 / sqrt(t * t + 1.0)
                s = t * c
                for k in range(n):
                    akp, akq = a[k][p], a[k][q]
                    a[k][p] = c * akp - s * akq
                    a[k][q] = s * akp + c * akq
                for k in range(n):
                    apk, aqk = a[p][k], a[q][k]
                    a[p][k] = c * apk - s * aqk
                    a[q][k] = s * apk + c * aqk
                for k in range(n):
                    vkp, vkq = v[k][p], v[k][q]
                    v[k][p] = c * vkp - s * vkq
                    v[k][q] = s * vkp + c * vkq
    return [a[i][i] for i in range(n)], v


def mfunc(a, fn, cut=1e-13):
    """f(A) for symmetric PSD A; eigenvalues <= cut are treated as zero (pseudo-inverse convention: fn applied only on support)."""
    w, v = jacobi(a)
    n = len(a)
    out = zeros(n)
    for k in range(n):
        if w[k] <= cut:
            continue
        fk = fn(w[k])
        for i in range(n):
            vik = v[i][k] * fk
            for j in range(n):
                out[i][j] += vik * v[j][k]
    return out


def entropy(a, cut=1e-15):
    w, _ = jacobi(a)
    return sum(-x * log2(x) for x in w if x > cut)


def pgm_success_matrix(As):
    """Given unnormalised ensemble operators A_x (= prior * state), return matrix P[x][y] = Tr(A_x M_y) for the PGM."""
    n = len(As[0])
    sig = zeros(n)
    for A in As:
        sig = add(sig, A)
    s = mfunc(sig, lambda x: x ** -0.5)
    Ms = [mm(mm(s, A), s) for A in As]
    return [[sum(A[i][j] * M[j][i] for i in range(n) for j in range(n)) for M in Ms] for A in As]


def h2(p):
    return 0.0 if p <= 0 or p >= 1 else -p * log2(p) - (1 - p) * log2(1 - p)
