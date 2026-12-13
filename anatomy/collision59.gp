\\ collision59.gp -- two prime configurations of 59 primes with the same gap D (NOTE-4.md section 5.6).
\\ Core: 31 primes on P (X below) and 26 on Q; extend P by {a, x} or by {b, y}, x = b + k v, y = a + k u,
\\ u = a d - c, v = b d - c, c = M B, d the core gap, k = h(2 + h d). Both configurations have
\\ D = a b d - c(a + b) + k u v. Run: gp -q collision59.gp > collision59.out  (seconds; isprime proves primality)
X = [3, 7, 11, 13, 23, 29, 31, 37, 41, 53, 61, 71, 73, 83, 89, 97, 113, 127, 131, 137, 157, 179, 181, 191, 193, 197, 223, 227, 233, 241, 251];
Q = [2, 5, 17, 19, 43, 47, 59, 67, 79, 101, 103, 107, 109, 139, 149, 151, 163, 167, 173, 199, 229, 239, 257, 283, 317, 269];
a = 313; b = 277; h = 19992;
gap(P) = my(M = prod(i = 1, #P, P[i]), A = sum(i = 1, #P, M / P[i])); M * N - A * B;
M = prod(i = 1, #X, X[i]); N = prod(i = 1, #Q, Q[i]); B = sum(i = 1, #Q, N / Q[i]);
d = gap(X); c = M * B; u = a*d - c; v = b*d - c; k = h*(2 + h*d);
x = b + k*v; y = a + k*u; D = a*b*d - c*(a + b) + k*u*v;
print("core: ", #X, " + ", #Q, " primes, all distinct primes: ", #Set(concat(X, Q)) == 57 && #select(isprime, concat(X, Q)) == 57, "; core gap d > 0: ", d > 0);
print("D(X + {a, x}) = D(X + {b, y}) = D: ", gap(concat(X, [a, x])) == D && gap(concat(X, [b, y])) == D, ";  D > 0: ", D > 0);
print("(1 + h d)^2 u v = d D + c^2: ", (1 + h*d)^2 * u * v == d*D + c^2);
print("digits of x, y, D: ", #Str(x), ", ", #Str(y), ", ", #Str(D));
print("isprime(x) = ", isprime(x), ", isprime(y) = ", isprime(y), ", a and b prime: ", isprime(a) && isprime(b));
print("gcd(D, c N a b u v x y) = ", gcd(D, c*N*a*b*u*v*x*y));
\\ marked closing test (forced closers integral?) for both configurations
cl(P) = my(Mp = prod(i = 1, #P, P[i]), Ap = sum(i = 1, #P, Mp / P[i]), Dp = Mp*N - Ap*B); [(N^2 + Mp*B) % Dp == 0, (Mp^2 + Ap*N) % Dp == 0];
print("forced closers integral for X + {a, x}: ", cl(concat(X, [a, x])), ";  for X + {b, y}: ", cl(concat(X, [b, y])));
print("removing the largest added element leaves gaps u and v; u != v: ", u != v, ";  D > 317 max(u, v): ", D > 317 * max(u, v));
quit;
