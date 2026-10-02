# q=1 endpoint: actual scalar primitivity and a full-J compression control

2 October 2026. Exact source implication and scoped endpoint falsifier.
No source-degree-one claim or exclusion of actual finite P,Q is proved.
Fresh independent review and controller promotion required.

## Frozen inputs and public scope

Base: `a85f42fba21617d29fa86724766b9cb65f26665a`.
Full staged-plus-unstaged `git diff --binary HEAD` at input freeze:
zero bytes, SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Exact patch preserved in /tmp/jc2-q1-endpoint-freeze.patch.
Inputs read, including untracked candidate/review files:

- q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md:
  `6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4`.
- Same directory, sol-source-audit.md:
  `d8014f429b44ec7b6b3e8d570d5c90f05b775355b357a570ad83dfa5557e3152`.
- sol-global-critical-20261002/sol-20261002-q1-global-root-continuation.md:
  `3204bb67d37dc9d0b42d8f77c0a84dce754406ef394b2b838957669d831dc656`.
- Same directory, sol-20261002-q1-global-root-independent-review.md:
  `fb9c8e97d843ac59475b47c6fe4d7fd7d28dc1e71df31954752509afe06507d1`.

Read public `proof_context.py status` and the job
`B0/q1-whole-source-sol-20261002/coupled-adapter`, lead-synthesis rules,
and the B0 path. Also read the newly admitted public endpoint capsule
`B0/whole-source-completion-sol-20261002/q1-fullpair-endpoint`: its
first falsifier expressly forbids using h=1 or a finite tail prefix as
a fullpair exclusion. The relevant current obligation is a new complete-source
producer after the accepted q=1 adapter, not a profile calculation.
The descent lead owns actual keys; the pencil lead owns endpoint facets.
This packet does not duplicate either construction or the all-root theorem.

Take ONE actual polynomial Keller pair P,Q in C[x,y], J(P,Q)=kappa nonzero,
with the accepted closed q=1 rectangles, d=rg,e=sg,g>=3,p>=2,
gcd(r,s)=1,1<r<s. The accepted adapter supplies, on the same source,

    P=rho^d, rho=x^p y f^(1/d), f in 1+X*C[X,Y],
    Phi(T)=sum_(j=1-d)^e c_j T^j, c_e=beta nonzero,
    delta=Phi(rho)-Q
         =X^(dp-1)Y^(d-1)(S0(X)+XY G(X,Y)),
    S0(0)=-kappa/[d(p-1)],
    c_(1-d)=b_infinity,
    a^g=A, a asymptotic to x^p,
    b=B_edge/a, b'=-kappa/(d a), B_edge in C[x].       (S)

The full polynomial y-edge A has degree gp. All its roots, the minimal
cyclic coefficient degree, pure-X unit terms, and all branch phases are
retained. Neither f in 1+XY*C[X,Y] nor S0 constant is assumed.

## 1. Multiple edge roots force the LAST scalar exponent

THEOREM. If A has at least two distinct roots, then

    deg B_edge=p,
    c_(1-d)=b_infinity=[x^p]B_edge nonzero,
    min supp(Phi)=1-d,
    h=gcd(d,{j:c_j nonzero})=1.                      (E)

Proof. The reviewed actual residue row gives
B_edge'-(A'/gA)B_edge=-kappa/d. Its degree alternatives are 1 and p.
The degree-one alternative forces A to be a power about ONE root, so
it is excluded by the source predicate. Hence deg B_edge=p. Since A
is monic and the chosen edge root is a asymptotic to x^p, B_edge/a
has the nonzero limit [x^p]B_edge. The accepted source matching identity
c_(1-d)=b_infinity therefore makes the cutoff exponent actually present.
Finally gcd(d,1-d)=1. This proves (E) with no new degree cutoff or
unverified statement about a local integration constant.

For another root phase eta^d=1, the accepted covariance is
Phi_eta(T)=Phi(eta^(-1)T). The critical coefficient is multiplied by
eta^(-1), so it remains nonzero. The implication holds on EVERY phase,
not only the one selected for its monic infinity expansion. The minimal
edge Galois order may still be smaller than g; it is not identified with
d, h, or the actual field degree mu.

Meaningful scalar output: the stabilizer of Phi under T->zeta T,
zeta^d=1, has order h. Equation (E) makes it trivial, so there are
d distinct scalar phase conjugates. Equivalently

    C(T^d,Phi(T))=C(T).

This follows from the cyclic extension C(T)/C(T^d), whose subgroup
fixing Phi consists precisely of the roots satisfying zeta^j=1 for
every supported j. It removes the scalar h>1 alternative on the actual
MULTIROOT q=1 source. This is a ONE-VARIABLE scalar statement. It is
not C(P,Q)=C(x,y), mu=1, or a polynomial inverse theorem. Any actual
terminal-key conclusion still needs the separately reviewed q=1 key
consumer; its ordinary degree bound is only a floor, not an upper bound.

## 2. Full unit-Jacobian model of the compressed endpoint

The following uniform construction tests the proposed shortcut

    full constant J + finite Phi + exact endpoint gap + h=1
      => the recovered original Q is polynomial on the full plane.

That shortcut is FALSE once actual finite-Q polynomiality has been
discarded during compression. The control is explicitly rational and
is NOT a polynomial Keller pair.

Take any monic A of degree gp and polynomial B satisfying the exact
row B'-(A'/gA)B=c=-kappa/d, with deg B=p. On the localization
C[x,y,1/(A y)] define the SINGLE pair

    P=A^r y^d,
    Q=beta A^s y^e+(B/A^r)y^(1-d).                   (C)

This keeps both outputs and satisfies the full rational identity

    J(P,Q)=r(A'/A)B-dB'
          =-d(B'-(A'/gA)B)=kappa.                   (J)

The leading beta term contributes zero to J because d=rg,e=sg.
The computation is a full determinant, not one highest coefficient row.

Choose a^g=A with a asymptotic to x^p, rho=a y, and b_infinity=[x^p]B.
Then set

    Phi(T)=beta T^e+b_infinity T^(1-d).

Its endpoint is nonzero and h=1. The complete formal discrepancy is

    delta=Phi(rho)-Q
         =(b_infinity*a-B)/A^r * y^(1-d).

Since b'=c/a and p>=2,

    b=b_infinity-c/(p-1)*x^(1-p)+O(x^-p),
    b_infinity*a-B=c/(p-1)*x+O(1).

Consequently the EXACT compressed gap has the accepted form

    delta=X^(dp-1)Y^(d-1)S0(X), G=0,
    S0=X^(-(dp-1))(b_infinity*a-B)/A^r,
    S0(0)=c/(p-1)=-kappa/[d(p-1)].

Also f=P/(x^p y)^d=A^r/x^(dp) is in 1+X*C[X], retaining its pure-X
terms. Every edge-root phase has the same covariance as (S). Thus the
control satisfies the FULL unit Jacobian and the compressed endpoint
identities, with no missing conjugate or substituted whole source.

For an unbounded multiroot instance use the already reviewed family

    A=x^(g+p-1)(x^(p-1)-1)^(g-1),
    B=-kappa/[r(p-1)]*(x^p-x),
    g>=3, p>=2.

Its minimal edge degree is g and it has p distinct edge roots. No
finite scan or new root classification is used. Substitution into (C)
gives one rational full-J control for EVERY allowed r,s,g,p and beta.
As an independent exact calibration, at r=2,s=3,g=3,p=2 direct
differentiation gives J=kappa, S0(0)=-kappa/6, and the failed negative
y coefficient is -kappa/[2*x^7*(x-1)^3]. This checks the full determinant
and extension failure; the unbounded formulas are proved above.

## 3. Exact failed finite extension and remaining source obligation

In (C), the coefficient at y^(1-d) is B/A^r, nonzero. It is a genuine
pole of order d-1 along y=0 at generic x. At EVERY root alpha of A,
B has a simple zero and A has multiplicity n_alpha>=1, so B/A^r has
pole order r*n_alpha-1. The leading beta term is regular there and
cannot cancel these poles. These are precisely the deleted finite
divisors in the localization; they cannot be called a full-plane source.

Thus the compressed endpoint equations do not encode the finite
polynomial extension of the recovered Q. For an ACTUAL source, whose
polynomiality is already given, one must exploit that additional
condition through the omitted tail cancellations and finite coefficient
streams. In the common formal carrier it requires, in particular,

    [y^k](Phi(rho)-delta)=0 for EVERY k<0,

and that all retained nonnegative-y coefficients be actual polynomials
in x within the original rectangle. The rational control violates the
first requirement explicitly at k=1-d. Displaying these requirements
is not a proof of their universal incompatibility.

EXACT GAIN: multiple A roots force a genuine source endpoint, scalar
h=1 and full d-phase orbit; the full-J rational model identifies the
finite polynomial extension condition absent from compressed data.
FIRST BAD BRIDGE: replacing the actual finite-Q condition by (S),(J)
and scalar primitivity, or inferring mu=1 from h=1. RESIDUAL: a theorem
using the remaining finite polynomial P,Q rows to control the entire
tail and every finite divisor. No actual Keller counterexample, q=1
fullsource exclusion, or source-degree bound is obtained here.
