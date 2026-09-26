# Two-cubic profile: complete necessary field system for all weights

26 September 2026. Author reduction; fresh independent review required.
Consumer: W16_INTEGRALITY. This supplies a finite PARAMETER system, independent
of the degrees of the original pair. It does not solve that system or exclude
its source profile. No authoritative graph status is changed.

## The scope gap

The inspected independent two-cubic audit explicitly proves the case h=2,k=5,
d=2n>=4. Unless a separate reviewed source theorem forces those weights, that
receipt is not a universal [3,3] exclusion. Keep all other coprime h,k>=2.
The exact system below is a possible all-weight replacement for fixed (2,5)
coefficient certificates, not another finite-degree search in P,Q.

Use the selected q_chart=1,n=3,beta=s carrier, one unchanged P,Q in both
literal chart rings, nonzero constant J, and the delta=1 leading profile
S=sigma0*(s-a)^3*(s-b)^3, a!=b. The exact Euler compression in
`delta-one-and-chart-adapters.md` gives

    V=U*d/ds+Z*d/dt, V(P)=hP, V(Q)=kQ, div V=tau=h+k,
    U=A(s)t+b(s), A(s)=nonzero constant*S(s),
    Z=-A'/2*t^2+(tau-b')t+c(s).

## 1. Full source-chart restrictions before normalizing the field

Write A=A6*s^6+A5*s^5+..., with A6!=0. The same chart identities as in
the cubic proof give u^3 U in C[u,chi], Z in I and V(chi) in u^(-1)C[u,chi].
The first condition forces deg b<=4 and b4=A6: the term -u^5 A(1/u)
has the sole leading pole -A6/u, canceled by u^3 b(1/u).
The constant chi coefficient of Z then forces

    c(s)=-A6*s+c0.

The s^3 coefficient of V(chi) forces c0=A5/2-b3. Other conditions may remain;
these are necessary source conditions, not a sufficient construction of P,Q.

Center s at (a+b)/2 and scale the distinct roots to +/-1. With the accompanying
constant scaling of t, the polynomial field takes the form

    A=alpha*(x^2-1)^3,
    b=alpha*x^4+B3*x^3+B2*x^2+B1*x+B0,
    c=-alpha*x-B3,             alpha!=0,
    U=A*t+b, Z=-A'/2*t^2+(tau-b')*t+c.                 (T1)

The original chart is NOT assumed to have its standard form after this
change. The displayed restrictions were derived beforehand; an affine
conjugacy of the polynomial field preserves eigenfunction identities and a
nonzero constant Jacobian. The original endpoints stay part of any transfer.

## 2. The two endpoint values cannot vanish on an actual source

If b(r)=0 for r=1 or -1, then A(r)=A'(r)=0 and the source line x=r is invariant.
On it V reduces to the affine derivation ((tau-b'(r))*t+c(r))*d/dt.
If its coefficient is constant, polynomial eigenfunctions of nonzero weights
are zero, making the Jacobian vanish along the line. Otherwise center t at
its unique equilibrium. The restrictions of P,Q are either zero or monomials
with exponents h/lambda and k/lambda in positive integers, where lambda is
the nonzero linear coefficient. The invertible Jacobian at that equilibrium
forces at least one of the restrictions to have a nonzero linear term.
If both are nonzero, one exponent is one and the other is k/h or h/k, not
an integer for coprime h,k>=2. Thus precisely one restriction is zero and
the other is affine with nonzero slope. The actual source map is injective
on that affine line.

The reviewed Gwozdziewicz one-line theorem then makes the original map an
automorphism. This contradicts C[P,Q] contained in the selected intersection:
the original source coordinate s would have to belong to C[u,chi], whereas
s=1/u has a pole. Consequently every actual source in (T1) satisfies

    b(1)*b(-1)!=0.                                          (T2)

This argument does not assume h=2,k=5. It uses the original source plane,
not an arbitrary A1-normalized singular curve.

## 3. An exact finite equilibrium system with symbolic h,k

Put sigma=hk and define the polynomial

    F=alpha*(x^2-1)^4*c+(x^2-1)*(b*b'-tau*b)-3*x*b^2.         (T3)

Its degree is at most six after the necessary conditions (T1). Direct identities are

    A^2*c+A*b*b'-tau*A*b-(A'/2)*b^2 = alpha*(x^2-1)^2*F,
    F(1)=-3*b(1)^2,    F(-1)=3*b(-1)^2.

Thus (T2) ensures every root of F is away from the two special fibres. At
an equilibrium t=-b/A the determinant equals -F'(x)/(x^2-1). Source
Jacobian similarity forces it to be sigma. F cannot be identically zero;
each root is simple, and the COMPLETE necessary relation is

    F divides F'+sigma*(x^2-1).                            (T4)

In particular deg F<=3. If deg F>=4, the right-hand side has lower degree,
so would be zero; its vanishing would itself force F cubic, contradiction.
This is a degree bound for the necessary FIELD polynomial, not for P,Q.

All parameter strata, with no hidden divisions, are:

* Constant: F=d0, d0!=0.
* Linear: F=ell*x+d0, ell!=0, and
  ell^3-sigma*ell^2+sigma*d0^2=0.
* Quadratic: F=f2*x^2+f1*x+f0, f2!=0, and
  2*f2^2=sigma*f1, f2*(f1-sigma)=sigma*f0.
* Cubic: F=-(sigma/3)*x^3+sigma*x+f0.

In EVERY stratum impose alpha!=0, b(1)b(-1)!=0, tau=h+k, sigma=hk,
and the full coefficient equality with (T3), including F6=F5=F4=0.
For positive integer h,k one has tau>0, sigma>0 and tau^2>4*sigma.
These are necessary real inequalities even though alpha and the B_i are
complex. They are not a substitute for the integer-weight condition.

This system keeps all exceptional zero coefficients. Exact elimination may
be performed over the symbolic tau,sigma parameter ring, saturating only the
explicit nonzero factors and the chosen leading coefficient of each stratum.
One generic pivot, a floating-point search, or the existing (tau,sigma)=(7,10)
certificate cannot establish all-weight exclusion.

## 4. Precise next action

First independently audit (T1)-(T4), including the invariant source-line
argument. Then either prove the parameter system impossible for every
allowed weight pair, or return its exact exceptional weight loci and full
surviving fields. For a surviving field, test the rational-slice/finite-cover
obstruction in `proofs.md` on the COMPLETE field, not its leading part.
A compatible necessary field is not a Keller pair and is not a counterexample.
A uniform contradiction here still needs the unchanged-source adapter above.

The exact checker `check_delta_one_bridges.py` verifies the polynomial
identities and emits all seven coefficients of F. It proves neither the
all-weight emptiness nor the source-line theorem. The source-line input is
the already-reviewed characteristic-zero injectivity-on-one-affine-line
criterion; its exact use is described above rather than imported by analogy.
