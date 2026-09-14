#!/usr/bin/env python3
"""Independent oracle for h2ii-family-resj-astra-20260914.md.

PREDICTIONS, recorded before computation:
1. All modes and all moment constants give j free modes of weights
   1,...,j-1,j+1; exactly one constraint of each weight 2j+2,...,4j.
2. Direct coefficient extraction gives [z^4]I_(j+2)=-m*b_4(nu),
   kappa=x*b_3(nu) at both roots of b_4(nu), and all three exceptional
   source terms of I_1 remain present.
3. On the zero locus of those constraints, writing y=s-H, the pencil
   F=A+z*B+x*y*z^2, G=U+z*V+z^2*W+z^3*T obeys
   J_(s,z)=kappa*y*z^4-kappa*alpha*z^3+3*P1*z^2+2*Q*z+P2.
   Thus T=(kappa/x)*y and B'(H)=0.
4. Stronger prediction, recorded before its check: before imposing R_e,
   J_z^2=3*P1, J_z^3=-kappa*alpha, J_z^4=kappa*(s-H),
   deg_s J_z^0<=j and deg_s J_z^1<=j-1. The two nonconstant parts
   give exactly the GGV equation through the symbolic jet identity below.
5. The proposed identity P1^2 in (R_e) was predicted for j=2,3 and FAILED
   at j=3, both roots: coefficient-matrix ranks 18 and 19 after augmentation.
   Repair predicted before checking: P1^3 is in that ideal at j=3 (PASS).
   The checker constructs and multiplies exact certificates for P1^j,
   j=2,3. NO uniform membership or Res_4 decision is asserted.
6. Polynomial GGV reconstruction keeps both integration constants and
   the linear p2 gauge. Its leading coefficients match the pencil at
   both roots symbolically in d. The high coefficients of the scalar
   remainder recover both Jacobian defects without dividing by beta.

The construction uses the power-series differential recurrence for Phi^a,
not the other checkers' binomial expansion or an imported construction.
No repository imports, Groebner bases, remote execution, or file writes.
Default: j=2,3, both roots. --full also builds j=4, without deciding Res_4.
Each invocation has a 58-second wall-clock alarm.
"""

import argparse
import signal
import time
from functools import lru_cache

import sympy as S
from sympy.polys.domains import QQ
from sympy.polys.domainmatrix import DomainMatrix
from sympy.polys.matrices.ddm import DDM
from sympy.polys.rings import ring


def b(r, a, x):
    return S.expand(sum(S.prod(a-h for h in range(r-p)) / S.factorial(r-p)
                        * S.binomial(r-p, p) * x**p for p in range(r//2+1)))


def root_data(j):
    nu = S.Rational(3*j+1, 2*j+1)
    x = S.Symbol('x')
    return S.solve(b(4, nu, x), x)


def coefficient(p, g, degree):
    idx = p.ring.gens.index(g)
    out = p.ring.zero
    for mon, cf in p.terms():
        if mon[idx] == degree:
            mon = list(mon)
            mon[idx] = 0
            out[tuple(mon)] = cf
    return out


def laurent_mul(a, b_):
    out = {}
    for i, ai in a.items():
        for k, bk in b_.items():
            out[i+k] = out.get(i+k, 0) + ai*bk
    return {i: ai for i, ai in out.items() if ai}


class Pencil:
    def __init__(self, j, root):
        self.j, self.m, self.n = j, 2*j+1, 3*j+1
        m, n = self.m, self.n
        self.K = QQ if root.is_Rational else QQ.algebraic_field(root)
        K = self.K
        self.x = K.from_sympy(root)
        self.root = root
        self.tau = K.from_sympy(b(3, S.Rational(n, m), root))
        self.kappa = self.x*self.tau
        self.spec, names, self.weights = {}, [], {}
        for i in range(m-1):
            cap = (m-i)//j if i in (1, j+1) else (m-i-1)//j
            self.spec[i] = []
            for q in range(cap+1):
                if (i, q) in ((0, 0), (1, 2), (j+1, 1)):
                    continue
                name = f'd{i}_{q}'
                self.spec[i].append((q, name))
                names.append(name)
                self.weights[name] = m-i-j*q
        names += ['H', 'alpha']
        self.weights.update(H=1, alpha=j+1)
        for k in range(1, n):
            if k % m:
                names.append(f'c{k}')
                self.weights[f'c{k}'] = n-k
        for i in range(1, m):
            names.append(f'a{i}')
            self.weights[f'a{i}'] = n+m-i
        self.names = names
        self.R, *gens = ring(names+['z'], K)
        self.g = dict(zip(names+['z'], gens))
        R, g = self.R, self.g
        z = g['z']
        self.F = {m: R.one}
        for i, spec in self.spec.items():
            self.F[i] = sum((g[nm]*z**q for q, nm in spec), R.zero)
        self.F[1] += R(self.x)*z**2
        self.F[j+1] += z
        phi = {m-i: di for i, di in self.F.items() if i != m and di}

        @lru_cache(None)
        def powers(a, cap):
            """r*h_r=sum_l ((a+1)*l-r)*phi_l*h_(r-l)."""
            a = K.from_sympy(a)
            h = [R.one]
            for r in range(1, cap+1):
                h.append(sum((di*h[r-ell]*((a+K.one)*ell-r)
                              for ell, di in phi.items() if ell<=r), R.zero)/r)
            return h

        self.G = {}
        for k in list(range(1, n))+[n]:
            if k % m == 0:
                continue
            ck = R.one if k == n else g[f'c{k}']
            for ell, h in enumerate(powers(S.Rational(k, m), k)):
                self.G[k-ell] = self.G.get(k-ell, R.zero) + ck*h
        self.I = {}
        for i in range(1, m):
            h = powers(-S.Rational(i, m), n+m-i)
            val = R.zero
            for dg, cg in self.G.items():
                for df, cf in self.F.items():
                    r = dg+df-i
                    if df and r>=0:
                        val += cg*cf*h[r]*df
            self.I[i] = val
        alpha, H, kap = g['alpha'], g['H'], R(self.kappa)
        rhs1 = kap*(-z-alpha*z**2/2+z**3/3-alpha*z**4/4-H*z**5/5)
        self.rows = {}
        for i, Ii in self.I.items():
            rhs = rhs1 if i == 1 else kap*z**5/5 if i == 2 else R.zero
            eq = Ii-rhs-g[f'a{i}']
            for q in range(max(0, eq.degree(z))+1):
                cf = coefficient(eq, z, q)
                if cf:
                    self.rows[(i, q)] = cf

        # Literal substitution s=N=H+alpha/z-1/z^2, with no descent shortcut.
        N = {0: H, -1: alpha, -2: -R.one}
        npow, f_at_N = {0: R.one}, {}
        for i in range(m+1):
            for q in range(3):
                cf = coefficient(self.F.get(i, R.zero), z, q)
                if cf:
                    for ex, ne in npow.items():
                        f_at_N[ex+q] = f_at_N.get(ex+q, R.zero)+cf*ne
            npow = laurent_mul(npow, N)
        for q, cf in f_at_N.items():
            if q>0 and cf:
                self.rows[('descent', q)] = cf

    def degree(self, key):
        i, q = key
        return {2: 1, 1: self.j+1}[q] if i == 'descent' else self.n+self.m-i-self.j*q

    def substitute(self, p, sol):
        for nm, val in sol.items():
            if p.degree(self.g[nm]) > 0:
                p = p.compose(self.g[nm], val)
        return p

    def solve(self):
        """Solve the full row matrices over the root field, degree by degree."""
        j, R, K, g = self.j, self.R, self.K, self.g
        free = [f'c{k}' for k in list(range(3*j, 2*j+1, -1))+[2*j]]
        exceptional = [(1, 3), (1, 2), (1, 1)]
        sol, constraints, pivot_checks = {}, [], []
        zmon = (0,)*len(R.gens)
        for deg in sorted(set(self.weights.values()) | {self.degree(k) for k in self.rows}):
            cols = [nm for nm in self.names if self.weights[nm] == deg and nm not in free]
            keys = [key for key in self.rows if self.degree(key) == deg and key not in exceptional]
            if 2*j+2 <= deg <= 3*j:
                keys.sort(key=lambda key: key[1])  # the always-nonzero z^1 pivot
            mat, rem, labels = [], [], []
            for key in keys:
                p = self.substitute(self.rows[key], sol)
                if not p:
                    continue
                coeffs = []
                for nm in cols:
                    cf = p.diff(g[nm])
                    assert not cf or set(cf.monoms()) == {zmon}, (deg, key, nm)
                    coeffs.append(cf.get(zmon, K.zero))
                mat.append(coeffs)
                rem.append(p-sum((g[nm]*cf for nm, cf in zip(cols, coeffs)), R.zero))
                labels.append(key)
            rank = 0
            for ci, nm in enumerate(cols):
                pi = next((r for r in range(rank, len(mat)) if mat[r][ci]), None)
                assert pi is not None, ('missing pivot', j, self.root, deg, nm)
                mat[rank], mat[pi] = mat[pi], mat[rank]
                rem[rank], rem[pi] = rem[pi], rem[rank]
                labels[rank], labels[pi] = labels[pi], labels[rank]
                inv = K.one/mat[rank][ci]
                mat[rank] = [x*inv for x in mat[rank]]
                rem[rank] *= inv
                for r in range(len(mat)):
                    if r != rank and mat[r][ci]:
                        fac = mat[r][ci]
                        mat[r] = [a-fac*bb for a, bb in zip(mat[r], mat[rank])]
                        rem[r] -= rem[rank]*fac
                rank += 1
            sol.update({nm: -rem[r] for r, nm in enumerate(cols)})
            for r in range(rank, len(mat)):
                assert not any(mat[r])
                if rem[r]:
                    constraints.append((self.degree(labels[r]), labels[r], rem[r]))
            pivot_checks.append((deg, rank))
        self.sol, self.free, self.constraints = sol, free, constraints
        self.P1 = self.substitute(coefficient(self.I[1], g['z'], 3), sol)
        self.Q = self.substitute(coefficient(self.I[1], g['z'], 2), sol)
        self.P2 = self.substitute(coefficient(self.I[1], g['z'], 1), sol)
        self.exceptional = {key: self.substitute(self.rows[key], sol) for key in exceptional}
        self.pivots = pivot_checks
        return self


def pencil_components(p):
    """Differentiate F,G directly, then shift s=y+H; ring variable z now stores y."""
    z, H, R = p.g['z'], p.sol['H'], p.R
    F = {i: p.substitute(cf, p.sol) for i, cf in p.F.items()}
    G = {i: p.substitute(cf, p.sol) for i, cf in p.G.items()}
    jac = {}
    for i, f in F.items():
        for k, g_ in G.items():
            if i+k:
                jac[i+k-1] = jac.get(i+k-1, R.zero)+i*f*g_.diff(z)-k*f.diff(z)*g_

    def component(poly, q):
        return sum((coefficient(cf, z, q)*(z+H)**i for i, cf in poly.items()), R.zero)

    A, B, C = [component(F, q) for q in range(3)]
    U, V, W, T = [component(G, q) for q in range(4)]
    J = [component(jac, q) for q in range(5)]
    return A, B, C, U, V, W, T, J


def weighted_monomials(p, weight, idx=0):
    if weight < 0:
        return []
    if idx == len(p.free):
        return [p.R.one] if weight == 0 else []
    name = p.free[idx]
    w = p.weights[name]
    return [p.g[name]**k*h for k in range(weight//w+1)
            for h in weighted_monomials(p, weight-k*w, idx+1)]


def recover_defects(p, ode, B):
    """Use ONLY scalar coefficients 4,...,2j+2, with the monic divisor B."""
    y, j, R = p.g['z'], p.j, p.R
    work = sum((coefficient(ode, y, k)*y**(k-2) for k in range(4, 2*j+3)), R.zero)
    work *= -p.tau/(3*p.x*p.x)
    E1 = R.zero
    for k in range(j-1, 0, -1):
        cf = -coefficient(work, y, j+1+k)
        E1 += cf*y**k
        work += cf*y**k*B
    E0 = sum((coefficient(work, y, k)*y**(k-1)/(2*p.x)
              for k in range(2, j+2)), R.zero)
    return E0, E1


def ideal_certificate(p, power):
    """One weighted coefficient space; exact field linear algebra, never an ideal basis."""
    columns, factors = [], []
    for e, key, r in p.constraints:
        for h in weighted_monomials(p, power*(2*p.j+1)-e):
            columns.append(r*h)
            factors.append((r, h))
    basis, representations = {}, {}

    def add_scaled(dst, src, cf):
        for k, v in src.items():
            val = dst.get(k, p.K.zero)+cf*v
            if val:
                dst[k] = val
            else:
                dst.pop(k, None)

    for idx, col in enumerate(columns):
        vec, rep = col.copy(), {idx: p.K.one}
        while vec:
            pivot = max(vec)
            if pivot in basis:
                cf = vec[pivot]
                vec -= basis[pivot]*cf
                add_scaled(rep, representations[pivot], -cf)
            else:
                cf = vec[pivot]
                basis[pivot] = vec/cf
                representations[pivot] = {k: v/cf for k, v in rep.items()}
                break
    target = p.P1**power
    rem, solution = target.copy(), {}
    while rem:
        pivot = max(rem)
        if pivot not in basis:
            break
        cf = rem[pivot]
        rem -= basis[pivot]*cf
        add_scaled(solution, representations[pivot], cf)
    # Verify against the ORIGINAL moment constraints, not the reduced matrix.
    replay = sum((factors[k][0]*factors[k][1]*cf for k, cf in solution.items()), p.R.zero)
    assert replay == target-rem
    ranks = None
    if rem:
        # A separate dense field-rank oracle certifies nonmembership.
        mons = sorted(set().union(*(set(c) for c in columns), set(target)))
        mat = [[c.get(mon, p.K.zero) for c in columns] for mon in mons]
        aug = [row+[target.get(mon, p.K.zero)] for row, mon in zip(mat, mons)]
        dm = DomainMatrix.from_rep(DDM(mat, (len(mons), len(columns)), p.K))
        da = DomainMatrix.from_rep(DDM(aug, (len(mons), len(columns)+1), p.K))
        ranks = dm.rank(), da.rank()
    return not rem, len(columns), len(basis), ranks


def symbolic_checks(check):
    nu, x = S.symbols('nu x')
    m, j = 1/(3-2*nu), (nu-1)/(3-2*nu)
    tau, b4 = b(3, nu, x), b(4, nu, x)
    fs = [m, j+1, x]
    # Independent direct tied-series products: G*(m+(j+1)t+x*t^2)*Phi^(-i/m).
    for q, a, prediction, label in (
            (4, 3*nu-5, -m*b4, 'I_(j+2)=-m*b4'),
            (5, 4*nu-6, (x*tau+8*b4)/5, '5*I_2=x*tau+8*b4')):
        direct = sum(b(r, nu, x)*fs[h]*b(q-r-h, a, x)
                     for r in range(4) for h in range(3) if q-r-h>=0)
        check(S.cancel(direct-prediction) == 0, f'symbolic nu: {label}')
    check(S.factor(b4.subs(x, 0)) != 0 and
          S.cancel(b4.subs(x, -(nu-2)/6)+nu*(nu-1)*(nu-2)*(2*nu-1)/72) == 0,
          'x and tau nonzero on both roots for 7/5<=nu<3/2')
    leading = 2*x*nu*(nu-1)/tau-3
    numerator = S.fraction(S.cancel((4*j+1)*leading**2-6*leading-3))[0]
    check(S.rem(S.Poly(numerator, x), S.Poly(b4, x)).is_zero,
          'symbolic nu: the two scalar-ODE leading branches')

    y, x, t, B, Bp, W, Wp, V, Vp, Ap, Up, beta, rho, sigma, eta = S.symbols(
        'y x tau B Bp W Wp V Vp Ap Up beta rho sigma eta')
    D = B*W-x*y*V
    Dp = Bp*W+B*Wp-x*V-x*y*Vp
    P = 4*x*D/t-3*B**2
    Pp = 4*x*Dp/t-6*B*Bp
    E3 = t*(3*y*Bp-B-beta)+2*x*(W-y*Wp)
    E2 = 3*t*y*Ap+2*Bp*W-B*Wp+x*V-2*x*y*Vp-rho
    E1 = 2*Ap*W+Bp*V-B*Vp-2*x*y*Up-sigma
    E0 = Ap*V-B*Up-eta
    L = (2*y*P*Pp-3*(P+B**2)**2+6*beta*B*(P+B**2)
         -4*x*rho/t*y*(P+3*B**2)+24*x**2*sigma/t*y**2*B-48*x**3*eta/t*y**3)
    oracle = (24*x**2*y**2/t*(2*x*y*E0-B*E1)+16*x**2*y*D/t**2*E2
              +(12*B**3/t-24*x*B*D/t**2)*E3)
    check(S.expand(L-oracle) == 0, 'universal scalar identity in independent polynomial jets')
    ag = -P/4
    agp = -Pp/4
    mu2, mu1, mu0 = x*rho/t, x**2*sigma/t, x**3*eta/t
    ode = (6*(ag-B**2/4+beta*B/4-mu2*y/6)**2-4*y*ag*agp
           -6*(beta*B/4-mu2*y/6)**2+mu2*y*B**2-3*mu1*y**2*B+6*mu0*y**3)
    check(S.expand(L+8*ode) == 0, 'exact match with the normalized GGV equation (3.8)')

    d, lam = S.symbols('d lambda')
    nu = (3*d-2)/(2*d-1)
    gamma = (3*d-1)/(2*(d-1))
    ell = lam+gamma-S.Rational(3, 4)
    x = ((4*d-3)*lam+S.Rational(3, 4)*(2*d+1))/(3*(2*d-1))
    tau = b(3, nu, x)
    root_eq = (64*d-48)*lam**2+24*lam-3
    q0_lead = ((4*d-3)*ell-d*gamma)/(3*(2*d-1))
    p0_lead = (2*gamma*x*(2*d-1)-(d-1)*ell)/(2*(3*d-2))
    for label, expr in (
            ('q0 leading coefficient x', q0_lead-x),
            ('both c4 roots recovered', b(4, nu, x)),
            ('p1 leading coefficient', ell*tau-x*x*nu),
            ('p0 leading coefficient', p0_lead*tau-x**3)):
        numerator = S.fraction(S.cancel(expr))[0]
        check(S.rem(S.Poly(numerator, lam), S.Poly(root_eq, lam)).is_zero,
              'symbolic d reconstruction: '+label)

    # Reconstruct independent generic polynomials, including all constants.
    y, X, beta, mu2, mu0, a2, a3, a4, a5, lam, q2, cg, cq, cp = S.symbols(
        'y X beta mu2 mu0 a2 a3 a4 a5 lambda q2 gauge C_Q C_P')
    q = y**3+q2*y**2+beta
    ag = lam*y**6+a5*y**5+a4*y**4+a3*y**3+a2*y**2+mu2*y-beta**2/4
    mu1 = -beta*a2/3
    p2 = beta+cg*y+S.Rational(5, 2)*q2*y**2+2*y**3
    p1 = S.cancel((ag+q*p2-3*q**2/4)/y)
    q0p = S.cancel((mu2-2*p2*S.diff(q, y)-p1+q*S.diff(p2, y)+2*y*S.diff(p1, y))/(3*y))
    q0 = S.integrate(q0p, y)+cq
    p0p = S.cancel((2*p2*q0p+p1*S.diff(q, y)-q*S.diff(p1, y)-mu1)/(2*y))
    p0 = S.integrate(p0p, y)+cp
    # Poly raises if a division by y or a logarithm remains.
    check(all(S.Poly(f, y).is_univariate for f in (p2, p1, q0, p0))
          and S.diff(q0, cq) == 1 and S.diff(p0, cp) == 1,
          'GGV inverse is polynomial and retains both integration constants')
    pp, qq = y*X**3+p2*X**2+p1*X+p0, y*X**2+q*X+q0
    err = S.expand(S.diff(pp, X)*S.diff(qq, y)-S.diff(pp, y)*S.diff(qq, X)
                   -y*X**4-beta*X**3-mu2*X**2-mu1*X-mu0)
    check(not err.has(X), 'direct reconstructed bracket: only its constant equation remains')
    ode = S.expand(6*(ag-q**2/4+beta*q/4-mu2*y/6)**2-4*y*ag*S.diff(ag, y)
                   -6*(beta*q/4-mu2*y/6)**2+mu2*y*q**2-3*mu1*y**2*q+6*mu0*y**3)
    check(S.expand(ode+6*y**3*err) == 0,
          'GGV inverse: scalar equation supplies exactly the last bracket equation')

    # Low-order source compatibility, derived from the scalar equation itself.
    y, beta, mu2, mu1, mu0, a2, a3, q2, q3 = S.symbols(
        'y beta mu2 mu1 mu0 a2 a3 q2 q3')
    ag = -beta**2/4+mu2*y+a2*y**2+a3*y**3
    qg = beta+q2*y**2+q3*y**3
    ode = S.expand(6*(ag-qg**2/4+beta*qg/4-mu2*y/6)**2-4*y*ag*S.diff(ag, y)
                   -6*(beta*qg/4-mu2*y/6)**2+mu2*y*qg**2-3*mu1*y**2*qg+6*mu0*y**3)
    check(S.expand(ode.coeff(y, 3)-(6*mu0-2*mu2*a2)) == 0,
          'all-degree compatibility mu0=mu2*A_double_prime(0)/6')
    # A degree-zero control defeats an unrestricted "mu2 always vanishes" statement.
    ag = -beta**2/4+mu2*y
    ode = S.expand(6*(ag-beta**2/4+beta**2/4-mu2*y/6)**2-4*y*ag*S.diff(ag, y)
                   -6*(beta**2/4-mu2*y/6)**2+mu2*y*beta**2)
    check(ode == 0, 'degree-zero control q=beta, A=-beta^2/4+mu2*y with mu2 arbitrary')


def main():
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('58-second limit')))
    signal.alarm(58)
    parser = argparse.ArgumentParser()
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    started = time.monotonic()
    failures = checks = 0

    def check(ok, msg):
        nonlocal failures, checks
        checks += 1
        failures += not ok
        print(('PASS ' if ok else 'FAIL ')+msg, flush=True)

    symbolic_checks(check)
    for j in ([2, 3, 4] if args.full else [2, 3]):
        for root in root_data(j):
            t = time.monotonic()
            p = Pencil(j, root).solve()
            check([d for d, _, _ in p.constraints] == list(range(2*j+2, 4*j+1)),
                  f'j={j}, x={root}: all {2*j-1} residue constraints and all pivots')
            check(p.exceptional[(1, 3)] == p.P1-p.R(p.kappa)/3
                  and p.exceptional[(1, 2)] == p.Q+p.sol['alpha']*p.kappa/2
                  and p.exceptional[(1, 1)] == p.P2+p.R(p.kappa),
                  'all three exceptional source coefficients retained')
            B = {i: p.substitute(coefficient(cf, p.g['z'], 1), p.sol) for i, cf in p.F.items()}
            H = p.sol['H']
            deriv = sum((cf*i*H**(i-1) for i, cf in B.items() if i), p.R.zero)
            check(not deriv, 'B\'(H)=0 identically after the low-degree pivots')
            A, B, C, U, V, W, T, J = pencil_components(p)
            y, x, tau = p.g['z'], p.x, p.tau
            beta = coefficient(B, y, 0)
            rho = 3*p.P1
            sigma = coefficient(J[1], y, 0)
            eta = coefficient(J[0], y, 0)
            E0, E1 = J[0]-eta, J[1]-sigma
            check(C == y*x and T == y*tau and J[2] == rho
                  and J[3] == beta*tau and J[4] == y*p.kappa
                  and E0.degree(y) <= j and E1.degree(y) <= j-1,
                  'direct Jacobian: two defects of degrees <=j, <=j-1; all higher z rows exact')
            ag = (y*V*x*x-B*W*x)/tau+3*B**2/4
            mu2, mu1, mu0 = rho*x/tau, sigma*x*x/tau, eta*x**3/tau
            ode = (6*(ag-B**2/4+beta*B/4-mu2*y/6)**2-4*y*ag*ag.diff(y)
                   -6*(beta*B/4-mu2*y/6)**2+mu2*y*B**2-3*mu1*y**2*B+6*mu0*y**3)
            check(not (ode+3*x*x/tau*y**2*(2*x*y*E0-B*E1)),
                  'GGV remainder equals the directly differentiated Jacobian defects')
            check(recover_defects(p, ode, B) == (E0, E1),
                  'only scalar coefficients 4,...,2j+2 recover every residue defect')
            check(coefficient(ag, y, 0) == -beta**2/4
                  and coefficient(ag, y, 1) == mu2
                  and beta*2*coefficient(ag, y, 2) == -6*mu1
                  and not coefficient(B, y, 1),
                  'all corrected initial conditions, including beta=0')
            check(S.cancel(p.K.to_sympy(coefficient(ag, y, 2*j+2).get((0,)*len(p.R.gens), p.K.zero))
                           -(3-2*S.sqrt(3*(j+1)))/(12-16*(j+1))) == 0
                  or S.cancel(p.K.to_sympy(coefficient(ag, y, 2*j+2).get((0,)*len(p.R.gens), p.K.zero))
                              -(3+2*S.sqrt(3*(j+1)))/(12-16*(j+1))) == 0,
                  'degree d=j+1 and the correct leading branch in the GGV polynomial')
            if j <= 3:
                member, cols, rank, ranks = ideal_certificate(p, j)
                check(member, f'exact certificate P1^{j}=sum H_e*R_e; {cols} columns, rank {rank}')
                if j == 3:
                    member, cols, rank, ranks = ideal_certificate(p, 2)
                    check(not member and ranks == (18, 19),
                          'quadratic-certificate prediction refuted: ranks 18 and 19 at weight 14')
                if j == 2 and root == S.Rational(1, 5):
                    zero = {"c6": p.R.zero}
                    qs, aas = p.substitute(B, zero), p.substitute(ag, zero)
                    bs = p.substitute(beta, zero)
                    check(qs == y**3+bs and aas == -qs**2/4
                          and all(not p.substitute(e, zero) for e in (mu2, mu1, mu0)),
                          'nontrivial c4 family survives with all three lower source parameters zero')
            else:
                print('INFO j=4 construction and identities only; no residue decision', flush=True)
            print(f'INFO build and pivots {time.monotonic()-t:.2f}s', flush=True)
    X, Y = S.symbols('X Y')
    c, d = X**2*Y*(Y+1)**3, X*Y*(Y+1)
    check(S.expand(S.diff(c, X)*S.diff(d, Y)-S.diff(c, Y)*S.diff(d, X)-c) == 0,
          'Abhyankar control J(C,D)=C; no perfect-power inference used')
    print(f'INFO {checks} checks, {failures} failures; {time.monotonic()-started:.2f}s', flush=True)
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
