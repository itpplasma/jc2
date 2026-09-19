# The actual source line sharpens the primitive 2:3 gap

20 September 2026. **AUTHOR-PROOF CANDIDATE; independent review required.**
Continues `01-target-multipliers-and-first-gap-cubic.md`, committed in
`df37ca05664dda55f967720dfb1c9b4db9bf2c9f`. Concurrent changes through
`f13f6e0611a49acfae553112c17c1e2abc654349` were inspected, including the
explicit nonmonic valuation algebra. They are preserved and are not assumed
as inputs here. No gate, independent review, or full JC2 closure is claimed.

## 1. Fixed hypotheses, not an arbitrary positive-jet reduction

Use EXACTLY the hypotheses and conclusions of note01:

    wt(x)=a, wt(y)=-b, gcd(a,b)=1, b>a>0, D=b-a;
    J(P,q)=kappa!=0;
    P_top=H^2, q_top=beta H^3, beta!=0;
    H primitive (not a proper polynomial power) and nonmonomial;
    T=q^2-g(P), wt(T)=0, T_top=S(t), t=x^b y^a;
    H=x^(b ell-1) y^(a ell-1) f(t), ell>=1, f(0)!=0;
    S'(t)=(kappa beta/D) t^(ell-1) f(t).

Here g is the actual cubic produced by note01, with leading coefficient
beta^2. These are signed SOURCE weights. They are not the ramification
indices or local coordinate orders from a nonlinear key-polynomial chart.
No assertion applies them automatically to the nonmonic x=z^-2,
y=z^-3+z+... survivor.

## 2. The source line cannot map to a smooth or cuspidal cubic

Since every monomial of T has weight <=0 and a>0,

    T(x,0)=C:=S(0).

Let p0(x)=P(x,0), q0(x)=q(x,0). The actual source line therefore maps to

    q0(x)^2=g(p0(x))+C.                                  (2.1)

The derivative vector (p0',q0') is nonzero at EVERY finite x, since it is
DF(x,0)(1,0) and DF is invertible. Thus this is a nonconstant polynomial
immersion, not an arbitrary rational parametrization or a boundary curve.

**Theorem 1.** The cubic g(U)+C has one double root r and a distinct simple
root s. There are u!=0 and v in C such that, with h(x)=ux+v,

    p0(x)=s+h(x)^2,
    q0(x)=beta h(x)(h(x)^2+s-r),                         (2.2)

after changing the sign of h if necessary. In particular deg p0=2 and
deg q0=3. The two points h^2=r-s are distinct finite SOURCE points mapping
to the node. They must NOT be treated as two branches at the same source
point, or as a contradiction to local injectivity.

Proof. If the cubic were squarefree, its smooth projective completion
would have genus one. The nonconstant polynomial map (2.1) would extend
to a nonconstant morphism P1 to it, impossible by Riemann--Hurwitz.
Thus the cubic has a multiple root.

If it had a triple root r, write g(U)+C=beta^2(U-r)^3. In C(x) the element
h=q0/[beta(p0-r)] satisfies h^2=p0-r. It is integral over C[x], so h is
polynomial. Then p0=r+h^2 and q0=beta h^3. The nonconstant h has a zero,
where both derivatives vanish. This contradicts the source immersion.

The remaining case is g(U)+C=beta^2(U-r)^2(U-s), r!=s. The same rational
expression h=q0/[beta(p0-r)] now satisfies h^2=p0-s, hence is polynomial,
and gives (2.2). The normalization map h -> (s+h^2,beta h(h^2+s-r)) is
immersive everywhere: 2h and beta(3h^2+s-r) never vanish together.
Therefore h'(x) has no root and is a nonzero constant, so h=ux+v. QED.

## 3. A new signed-slope exclusion

**Corollary 2.** Necessarily

    a<=D=b-a, equivalently b>=2a.                       (3.1)

If the common highest face H has no y monomial factor, necessarily

    (a,b,D,ell)=(1,2,1,1).                              (3.2)

Proof. Theorem 1 gives a nonzero x^2 term in P(x,0), of signed weight 2a.
The whole polynomial P has highest weight 2D, so a<=D. If H has no y
factor then a ell-1=0; hence a=ell=1. Its x-axis restriction has degree
b-1=D, so P_top contributes an uncancellable nonzero x^(2D) term to
P(x,0). Strictly lower-weight terms cannot cancel it. Since deg p0=2,
D=1 and b=2. QED.

This closes the primitive 2:3/D gap for 1<b/a<2, and all face-meets-x-axis
cases except the stated (1,-2) direction. It is not a theorem excluding
all signed directions or all primitive 2:3 faces.

The exact first normal derivative on the line is also forced. Write
T-C=y R(x,y); then y occurs with multiplicity exactly one, and

    R(x,0)=T_y(x,0)=(kappa beta/u)(h(x)^2+s-r).          (3.3)

To check this, use (2.2) to obtain the polynomial identities on y=0

    2q0=(beta/u)(h^2+s-r)p0',
    g'(p0)=(beta/u)(h^2+s-r)q0'.

Substituting into T_y=2q q_y-g'(P)P_y and using J(P,q)=kappa gives (3.3).
Its two distinct zeros are precisely the two source points above the target
node. It is not identically zero, proving the asserted multiplicity of y.

## 4. The origin is an additional compulsory critical value

By Theorem 1, the cubic g has two distinct critical points and two distinct
critical values. Put

    V_g={-g(z): g'(z)=0}.

Note01 showed S(zeta) in V_g for every root zeta of f. Theorem 1 now also
shows S(0)=C in V_g. But the zeros of S' are exactly the roots of f and,
when ell>1, the origin. Thus S has at most two finite critical values,
and its value at the marked point t=0 belongs to the same two-element set.

Normalize away the irrelevant additive and multiplicative constants:

    B(t)=integral_0^t s^(ell-1)f(s) ds.

**Corollary 3.** There is a lambda!=0 such that

    B(zeta) in {0,lambda} for every root zeta of f.       (4.1)

At least one root has value lambda. If all had value zero, the all-root
critical-value argument of note01 section 1 would make B a monomial,
contradicting f(0)!=0 and deg f>0.

An exact root-free screen is consequently

    deg_V rad( V * Res_t(f(t), B(t)-V) ) = 2.            (4.2)

The resultant is nonzero because f is a fixed nonzero polynomial with
nonzero roots and B is a polynomial. Its roots are the finite set of
values B(zeta); taking its squarefree part removes multiplicities, while
the extra factor V includes the ACTUAL source-line value B(0)=0.
A degree greater than two is a rigorous exclusion under note01's
hypotheses. Degree two is only NECESSARY, not a Keller construction.

For example f=t^2-1, ell=1 gives B=t^3/3-t. The two face-root values are
+/-2/3, but the source line adds 0. The screen has degree three and this
primitive first-gap face is excluded. Ignoring the source line would
incorrectly leave this particular profile unconstrained.

This is the elementary two-critical-value condition often called a Shabat
polynomial condition. No classification theorem about such polynomials is
needed or imported here.

## 5. An unbounded scalar survivor: why the last arrow is still open

The restrictions above do not form a contradiction. For every n>=2 put

    B_n(t)=t(t-1)^n,
    f_n(t)=B_n'(t)=(t-1)^(n-1)((n+1)t-1).

Then f_n(0)=(-1)^n and the only values at its roots are

    0,
    lambda_n=B_n(1/(n+1))=(-1)^n n^n/(n+1)^(n+1)!=0.

Take the signed direction (1,-2), D=ell=1 and

    H_n=x f_n(x^2 y).

H_n is not a proper power (it has an x factor of multiplicity one), and
its northeast monomial has exponents (2n+1,n). The putative pair of faces
H_n^2 and beta H_n^3 has ordinary corner degrees 2(3n+1) and 3(3n+1).
For instance n=14 gives corners (29,14) and degrees (86,129), not a
small-degree cutoff example. These numbers do NOT certify every imported
minimal-counterexample condition or produce a source pair.

The scalar cubic conditions can be matched exactly: put

    mu=(27/4)lambda_n,
    g(U)=-mu U(U-1)^2,
    beta^2=-mu,
    kappa=1/beta,
    S(t)=B_n(t).

Then S'=kappa beta f_n, and V_g={0,lambda_n}, exactly as required. The
source-line model p0=x^2, q0=beta x(x^2-1) is the normalization of the
nodal fibre g(U)+S(0). It is an immersion. None of these assertions
constructs polynomial P,Q extending that line and those faces with a
constant Jacobian. That simultaneous extension is the remaining problem.

More generally B=t^ell(t-1)^n gives analogous two-critical-value scalar
profiles for the factorization t^(ell-1)f. This shows why a blanket claim
that primitive critical values must all be distinct would be false.

## 6. Exact remaining obligation and review handoff

The first-gap continuation has changed the obstruction from a bare
numerical gap to actual source data:

    primitive 2:3 face at c=D
       -> polynomial cubic target pencil (note01)
       -> nodal image of the actual line y=0
       -> b>=2a and the marked two-critical-value condition.

What remains is the GLOBAL polynomial extension of these simultaneous
face, line and first-normal-derivative data, or a new invariant proving
that extension impossible. Node collisions are between distinct source
points and do not themselves contradict the local Keller condition.
Finite or formal extensions must not be called polynomial Keller pairs.

Proper-power H, other ratios, other gaps, and arbitrary positive-essential
valuations were never reduced to this case. The nonmonic g=n=1 valuation
algebra newly on main is useful independent input, not automatically a
coordinate version of this signed-face sector.

Fresh review must check the polynomial normalization of the source line,
the cusp exclusion, its affine-linear normalization parameter, (3.3), the
extra marked value in the resultant, and every scope transition from
note01. These are written author proofs, not a Luna review or a gate run.
