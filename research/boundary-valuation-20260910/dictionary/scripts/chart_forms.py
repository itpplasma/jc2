"""Symbolic verification of the chart 2-form and bracket identities.

Chart: x = z**beta, y = (t - k(z))/z**alpha, with k an arbitrary Laurent
polynomial in z.  Verified here:

 (C1) dx ^ dy = beta * z**(beta-alpha-1) dz ^ dt, for ANY k.
 (C2) [A,B]_(z,t) = c*beta*z**(beta-alpha-1)  when [P,Q]_(x,y)=c.
 (C3) y + kappa(x) = t*z**(-alpha) where kappa(x) = k(z)/z**alpha is a
      Laurent polynomial in x = z**beta  (checked on the actual normal-form
      k of the two-line sector).
 (C4) ord_{z=0}(dx^dy) = beta-alpha-1 >= 0 and
      ord_{z=inf}(dx^dy) = alpha-beta-1 < 0.
Exit 0 on success.
"""
import sympy as sp

z, t, x, y = sp.symbols('z t x y')
ok = True

def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---------- (C1) generic k ----------
for (alpha, beta) in [(1,2),(1,3),(2,3),(3,5),(2,5),(3,4),(4,7)]:
    k = sp.Function('k')(z)
    X = z**beta
    Y = (t - k)/z**alpha
    # dX ^ dY coefficient of dz ^ dt  =  X_z*Y_t - X_t*Y_z
    jac = sp.simplify(sp.diff(X, z)*sp.diff(Y, t) - sp.diff(X, t)*sp.diff(Y, z))
    check(f"C1 alpha={alpha},beta={beta}", sp.simplify(jac - beta*z**(beta-alpha-1)) == 0)

# ---------- (C2) bracket transport, tested on explicit polynomial pairs ----------
# take an arbitrary (not necessarily Keller) P,Q; verify
#   [A,B]_(z,t) = beta*z**(beta-alpha-1) * [P,Q]_(x,y)|_{x=z^b,y=(t-k)/z^a}
for (alpha, beta) in [(1,2),(2,3),(3,5)]:
    kexpr = 3*z**(alpha-beta) + 5*z**(alpha-3*beta)      # deck-character exponents = alpha mod beta
    P = x**3*y**2 + 7*x*y + x**2 - 4*y + 11
    Q = x**2*y**5 - 3*x**3 + y**2 + 2
    br_xy = sp.expand(sp.diff(P,x)*sp.diff(Q,y) - sp.diff(P,y)*sp.diff(Q,x))
    sub = {x: z**beta, y: (t - kexpr)/z**alpha}
    A = sp.together(sp.expand(P.subs(sub)))
    B = sp.together(sp.expand(Q.subs(sub)))
    br_zt = sp.simplify(sp.diff(A,z)*sp.diff(B,t) - sp.diff(A,t)*sp.diff(B,z))
    rhs = sp.simplify(beta*z**(beta-alpha-1)*br_xy.subs(sub))
    check(f"C2 alpha={alpha},beta={beta}", sp.simplify(br_zt - rhs) == 0)

# ---------- (C3) kappa is a Laurent polynomial in x ----------
# normal-form k(z) = ([y^{beta p -1}]P)(z^beta) / (beta p * z^{alpha(beta p -1)})
for (alpha, beta, p) in [(1,2,2),(2,3,2),(1,3,3),(3,5,2)]:
    n = beta*p
    coeffs = sp.symbols(f'c0:{alpha*p}')          # row [y^{n-1}]P = sum_i c_i x^i, i < alpha p
    row_x = sum(coeffs[i]*x**i for i in range(alpha*p))
    kz = row_x.subs(x, z**beta)/(n*z**(alpha*(n-1)))
    kappa_x = sp.simplify(sp.expand(kz/z**alpha))
    kappa_target = (row_x/(n*x**(alpha*p))).subs(x, z**beta)
    kappa_in_x = sp.simplify(sp.expand(kappa_x - kappa_target))
    check(f"C3 kappa in C[x,1/x]  alpha={alpha},beta={beta},p={p}", sp.simplify(kappa_in_x) == 0)
    # deck character of k: exponents = alpha mod beta
    exps = [alpha*(1-n) + beta*i for i in range(alpha*p)]
    check(f"C3 deck character alpha={alpha},beta={beta},p={p}",
          all((e - alpha) % beta == 0 for e in exps))
    # every exponent is < 0 and the top one is alpha-beta
    check(f"C3 k has no regular part alpha={alpha},beta={beta},p={p}",
          max(exps) == alpha-beta and max(exps) < 0)

# ---------- (C4) orders at the two ends ----------
for (alpha, beta) in [(1,2),(2,3),(3,5),(1,5)]:
    o0 = beta-alpha-1
    oinf = -(beta-alpha-1)-2
    check(f"C4 ord0>=0, ordinf<0 alpha={alpha},beta={beta}", o0 >= 0 and oinf < 0 and oinf == alpha-beta-1)

print("ALL OK" if ok else "FAILURES PRESENT")
raise SystemExit(0 if ok else 1)
