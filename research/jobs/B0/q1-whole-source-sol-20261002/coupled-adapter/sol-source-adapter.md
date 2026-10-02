# Actual q=1 common root and repaired two-coordinate gap

2 October 2026. Public job `B0/q1-whole-source-sol-20261002/coupled-adapter`;
consumer `B0_NEW_GLOBAL_INPUT`. Author source-adapter candidate. Fresh
independent Sol review and controller promotion required.

## Quantified source and result

Take ONE arbitrary actual polynomial Keller pair `P,Q in S=C[x,y]`,
`J(P,Q)=kappa!=0`, with closed literal rectangle corners
`(rgp,rg),(sgp,sg)`, `p>=2`, `g>=3`, `gcd(r,s)=1`, `1<r<s`.
Write `d=rg,e=sg`. Every rectangle coefficient is retained. The leading
edge theorem permits a y translation after which the top-x edges are
exactly `x^(dp)y^d` and `beta*x^(ep)y^e`. The SAME pair's complete
top-y edges are

    [y^d]P=A(x)^r, [y^e]Q=beta*A(x)^s,
    A monic, deg A=gp, beta!=0.                  (1)

No x translation, single-root hypothesis, or perfect-power hypothesis
on A is added. Put

    X=1/x, Y=1/y, M=x^p*y,
    f=P/M^d in 1+X*C[X,Y],
    rho=M*f^(1/d) in B=C[[X,Y]][X^-1,Y^-1].     (2)

There is a finite constant Laurent polynomial

    Phi(T)=sum_(j=1-d)^e c_j*T^j, c_e=beta,

and an ACTUAL source-derived polynomial B_edge(x) such that the common
source discrepancy delta=Phi(rho)-Q satisfies

    delta=X^(dp-1)*Y^(d-1)*(S0(X)+XY*G(X,Y)),
    S0 in C[[X]], G in C[[X,Y]],
    S0(0)=C=-kappa/[d*(p-1)]!=0.               (3)

With the chosen x-infinity branch `a^g=A`, `a~x^p`, the exact first
y-strip and its critical coefficient are

    c_(1-d)=b_infinity,
    b=B_edge/a, b'=-kappa/(d*a),
    S0(X)=X^(-(dp-1))*(b_infinity*a-B_edge)/A^r. (4)

Before: the q>=2 adapter excluded this edge and could not supply a
source-complete common Phi. After: (2)--(4) give the correct common root,
the same finite cutoff, and a two-coordinate gap retaining the entire
edge polynomial and every algebraic branch. The new boundary unit is
generally `S0(X)+XYG`, not the old `C*(1+XYG)`. No N=1 or later
key-algebra consumer is assumed or promoted.

## Exact edge residue and minimal cyclic field

Choose the algebraic edge field E=C(x)(a), `a^g=A`, with its derivation
extending d/dx. Set

    C0=(P/(A^r*y^d))^(-1/d) in C(x)[[Y]],
    B_edge=(1/d)*[y^-1](Q*y^-1*C0*P_y).          (5)

This coefficient uses only finitely many binomial coefficients of the
actual polynomials, hence defines B_edge in C(x). The coefficient residue
is invariant under the formal change from y to rho: in
`Q=sum b_j(x)*rho^j`, formula (5)/a extracts EXACTLY `b_(1-d)`.

Differentiate (5)/a in x and subtract the zero coefficient residue of
the y derivative of `Q*rho^-1*P_x`. The mixed derivatives and root
derivatives cancel, exactly as in the reviewed leading-edge proof with
the two coordinates exchanged. The swapped Jacobian is -kappa, giving

    d*b'=-kappa/a,
    g*A*B_edge'-A'*B_edge=-(g*kappa/d)*A.       (6)

After division by A, any finite pole of B_edge of order h has nonzero
leading multiplier `-g*h-k`, where k is the multiplicity of that root
in A; away from A use k=0. It cannot occur. Thus B_edge is polynomial.
At every distinct root alpha of A, B_edge has a simple zero and

    mult_alpha(A)!=g,
    B_edge'(alpha)=-g*kappa/[d*(g-mult_alpha(A))].

These statements retain ALL roots of A. The degree comparison gives
`deg B_edge<=p`: a degree greater than one must equal p; degree one
is the separate single-root possibility.

If A has root multiplicities k_alpha, let

    h_A=gcd(g,{k_alpha}), m_A=g/h_A.

The minimal edge extension E/C(x) is cyclic of degree m_A, not
automatically g. Indeed A is a monic h_A-th power, and the residual
root polynomial has multiplicities with gcd one relative to m_A;
the Kummer equation is irreducible over C(x). This also includes
`m_A=1` when A is a g-th power. No point or cyclic component is deleted.

## Both coordinate expansions on the same source

The x expansion uses `z=P^(1/(dp))` with leading `x*y^(1/p)` over
C(y^(1/p)). Its exact coefficient equation from J=kappa is

    partial_y Q at fixed z=(kappa/(dp))*z^(1-dp)*partial_z x.

Coefficients above exponent `1-dp` are constants. The p characters
retain only exponents divisible by p; at exponent `1-dp` the character
is nontrivial because p>=2 and excludes its integration constant.
Exactly as in the reviewed x-coordinate derivation, this constructs
the finite Phi_x with exponents `1-d,...,e` and

    D_x=Phi_x(rho)-Q in X^(dp-1)*C[[X,Y]][Y^-1],
    [x^(1-dp)]D_x=C*y^(1-d).                    (7)

The y expansion uses rho itself over E((Y)), with leading a*y. Invert
that root formally to express y in rho. The source determinant gives

    partial_x Q at fixed rho=-(kappa/d)*rho^(1-d)*partial_rho y.

Consequently every coefficient `b_j(x)` with `j>1-d` is a constant
in C. The differential constant field of E is C: a nonconstant element
of a characteristic-zero function field of one variable has nonzero
differential. Its first critical coefficient is the b in (4)--(6).
Thus there is a finite constant Phi_y^> with exponents `2-d,...,e` and

    Q=Phi_y^>(rho)+b(x)*rho^(1-d)+O(rho^-d).     (8)

The y root and the double-completion root coincide after embedding E
at the chosen x-infinity branch. Their leading coefficient is the same
a, and both satisfy the same monic root equation. All scalar powers
in (7),(8) therefore concern ONE rho and ONE actual pair.

To justify support transfer, Phi_y^>(rho)-Q is already a finite expression
in B. Embedding B into C((X))((Y)) and using (8) shows that its
coefficients below Y-order d-1 vanish identically. Hence

    D_y=Phi_y^>(rho)-Q in Y^(d-1)*C[[X,Y]][X^-1].

This avoids any unjustified uniform bound on separate negative-rho
coefficients, and no expansion is evaluated at a finite root of A.

## Common matching and the first resonance

Compare Phi_x with Phi_y^>. A nonzero difference above exponent 1-d
has a highest exponent `j>=2-d`. Its leading monomial is M^j, with
X-exponent `-p*j<dp-1` and Y-exponent `-j<d-1`. Smaller powers cannot
cancel it; the normalized root unit has only nonnegative X,Y exponents.
But (7) and the D_y support have no such common interior monomial.
The extra critical term `c_(1-d)*rho^(1-d)` is also confined to
Y-order at least d-1. Therefore ALL coefficients above 1-d agree:

    Phi_x^>=Phi_y^>.

At the first critical y-strip, the common discrepancy consequently is

    [y^(1-d)](Phi_x(rho)-Q)
       =(c_(1-d)-b(x))*a^(1-d).

The equation `b'=-kappa/(d*a)`, with a~x^p, gives the Laurent expansion

    b=b_infinity+kappa/[d*(p-1)]*x^(1-p)+O(x^-p).

If `c_(1-d)!=b_infinity`, the preceding strip would have x-order
`dp-p<dp-1`, contradicting (7). Hence they agree, proving (4).
Now D_x has Y-order at least d-1, so intersecting the two support
spaces proves the double gap in (3). Equation (7) gives its X=0
boundary constant C, while (4) gives its Y=0 boundary S0(X).
Subtracting these two boundary restrictions yields EXACTLY XYG.

## Every branch and the remaining scope

The Galois group of the MINIMAL edge field has order m_A. Under
`a->zeta*a`, its expansion coefficients transform as `b_j->zeta^-j*b_j`;
therefore constants above 1-d vanish unless m_A divides j. The critical
b transforms by zeta^-1, and B_edge remains invariant.

More generally EVERY root choice `rho_eta=eta*rho`, eta^d=1, has
`Phi_eta(T)=Phi(eta^-1*T)`. Then `Phi_eta(rho_eta)-Q=delta` is the SAME
source discrepancy. Its critical constant becomes eta^-1*b_infinity,
its edge root becomes eta*a, and the first-strip expression
`(b_infinity*a-B_edge)/A^r` is unchanged. This explicitly preserves
all algebraic branches, including all finite zeros and infinity places
of the edge equation; no cyclic degree is substituted for mu=[L:K].

Equation (6) does not force A to be a single power. For example
`g=3,p=2`, `A=x*(x-1)^5`,
`B_edge=kappa*x*(x-1)/(2r)` satisfy it with d=3r. This is an exact
edge-row control only, not a construction of an actual Keller source.
The full-source theorem (3) was derived independently of this control.

The first downstream failure condition is replacing S0 by its constant
C without a source theorem, or applying the q>=2 strict-double-support
consumer where f has pure-X terms. The source gap is compressed, but
the marked conductor producer, legal descent, and polynomial inverse
remain open. No finite-degree or N cutoff was introduced.

## Frozen inputs

Base `a85f42fba21617d29fa86724766b9cb65f26665a`; full HEAD binary diff
SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The exact public job input, every mathematical input hash, and the
tracked patch are preserved in
`/tmp/jc2-q1-source-adapter-sol-20261002/freeze.json` and sibling files.
All consulted mathematical inputs were tracked at this freeze.
No shared-state edit, child, commit, push, host or cluster work occurred.
