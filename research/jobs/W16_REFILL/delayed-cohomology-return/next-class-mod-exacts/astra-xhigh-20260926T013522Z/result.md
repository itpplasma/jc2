# All delayed return classes reduce to one source-only tower

**AUTHOR-LEVEL — genuine narrowing and scoped no-go; independent review pending.**
Consumer: W16_INTEGRALITY. Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The assigned next quadratic–linear class is already proved and independently
reviewed in `W16/strict-source-obstructions/next-kummer-forcing`. The different
implication pursued here is whether nonlinear returns of the delayed equation
produce new obstructions beyond the inverse coefficients of the same P.
They do not: modulo preceding equations and exact differentials, every return
is an explicit coefficient of a fractional power of A. This holds at all
orders, including after the square-root correction starts. An unbounded
G>=3 family passes this entire tower with a rational nonzero-J mate, while
failing polynomial termination. Thus further cohomology rows alone cannot
provide a universal exclusion of all first-exactness-passing finite P arrays.

## Scope and first gap

Work over C with the unchanged selected q_chart=1,n=3,beta=s source coordinates,
`I=C[s,t] intersect C[u,c]`, `u=1/s`, `c=s^3*t+s`. A hypothetical source pair
has P,Q in I, J=P_s Q_t-P_t Q_s=kappa in C*, and the complete finite arrays

    P=t^p A(s,z), Q=t^q B(s,z), W=Q^h-lambda P^k=t^w G(s,z), z=1/t,
    p=dh, q=dk, gcd(h,k)=1, h,k>=2,
    A0=alpha R^h, B0=beta R^k, lambda=beta^h/alpha^k,
    D=dhk-w>=1, delta=p+q-1-D>=2.

All coefficients of B^h-lambda A^k=z^D G and both Jacobian identities from
the capsule remain imposed. So do every original membership row

    sum_(i=j)^m (-1)^(i-j) binom(i,j) u^(2i+j) f_i(1/u) in C[u],
    0<=j<=m, for F=sum_(i=0)^m f_i(s)t^i equal to P and Q.

The theorem below is a necessary consequence of that full system, not a
replacement for its finite endpoints or membership. The first unresolved
implication is lifting a formal mate to these original polynomial rings.
No source translation, q>1 transfer, or additional chart entrance is used.

## 1. One exact identity removes every nonlinear return

Choose T=A0^(1/p), K=C(s,T)=C(s,R^(1/d)), and set xi=z A^(-1/p)=P^(-1/p)
in the formal algebraic extension. This is the existing lawful formal change
of coordinate on the SAME P. Put

    t(s,xi)=T^(-1) xi^(-1)+t0(s)+sum_(j>=1) L_j(s) xi^j,
    F(s,xi)=xi^q Q(s,t(s,xi)).

Holding xi fixed is holding P fixed. The full Jacobian gives
`Q_s|P=-kappa/P_t`; differentiating P=xi^(-p) gives
`P_t t_xi=-p xi^(-p-1)`. Therefore, exactly to all orders,

    F_s = (kappa/p) xi^(p+q+1) t_xi.                         (1)

Write F=sum f_n xi^n and N=p+q-1. Its complete coefficient equations are

    f_n'=0 (n<N),  f_N'=-kappa/(p T),  f_(N+1)'=0,
    f_(p+q+j)'=(kappa/p) j L_j,  j>=1.                      (2)

All lower homogeneous constants are retained. There is no nonlinear forcing
term at any later order of (1).

Formal residue substitution in the defining inverse gives, for every j>=1,

    L_j=Res_z z^(-j-2) A^(j/p) (1-z A_z/(p A)) dz
       =-(1/j) [z^(j+1)] A^(j/p).                          (3)

Indeed the derivative term contributes -(j+1)/j times the coefficient
contributed by the first term. This proves (3) at every order, without
assuming convergence or extrapolating a finite inversion.

Consequently the complete necessary tower in the quotient of meromorphic
differentials Omega^1_K/dK is

    [ds/T]=0,
    [[z^(j+1)] A^(j/p) ds]=0 for every j>=1.                 (4)

These are global exactness classes, retaining every finite and infinite
place and periods in positive genus. Residues alone are not substituted.
The j=1 class is exactly the reviewed quadratic–linear class, up to -1:
`L1=T*((p-1)(A1/A0)^2/(2p^2)-A2/(p A0))`.
As a check on endpoints already present in P, j=mp with m>=1 gives zero:
the polynomial A^m has z-degree at most mp=j, so its j+1 coefficient vanishes.

To compare with ALL delayed rows, define E=G/A^(w/p). The unchanged power
identity becomes

    F^h=lambda+xi^D E,   F0=beta alpha^(-q/p)!=0.             (5)

At n=D+r its coefficient has the triangular form

    e_r=h F0^(h-1) f_(D+r)+polynomial(f_i : i<D+r).           (6)

Differentiate (6). Once previous rows hold, the polynomial term contributes
an exact differential of a known element of K. Thus the forced cohomology
class of the r-th E row is h F0^(h-1) times the corresponding class from (2):
the first class at r=delta, zero at r=delta+1, and (4) with j=r-delta-1
thereafter. This also handles every nonlinear return beginning at delta+D.
For the logarithmic formulation, E is a nonzero constant times exp(ell),
so its coefficient change is likewise triangular with nonzero constant
diagonal; the same conclusion holds modulo preceding equations.

This is a common formula, not a common exclusion. The reviewed j=1 rejected
slice remains rejected; exact classes at all later orders can still vanish.

## 2. What passing the tower actually supplies

For a fixed finite P with the stated leading coefficient, (4) is also
sufficient for a formal mate in C(s)((z)). Integrate (2) coefficientwise.
If e=[K:C(s)], a generator sigma sends T to zeta T. Inverse substitution
gives sigma(L_j)=zeta^j L_j and sigma(T^(-1))=zeta^(-1) T^(-1).
Project each primitive to the same character; then the resulting Q descends
to C(s)((z)). Homogeneous integration constants may occur at precisely the
invariant exponents. All formal solutions are

    Q_particular + C((xi^e)),                               (7)

with xi substituted back into the original z expansion. Here e divides p
and q; no allowed resonance has been set to zero. Necessity follows from
(1), so this is an exact formal solvability statement.

The remaining source condition has a different intermediate object:

    Q_particular in I + C((xi^e)) inside C(s)((z)),           (8)

with the prescribed q, D and leading coefficients also retained when fixing
the full capsule profile. Equation (8) is a termination-and-membership
condition, not another differential exactness class. No claim is made that
this reformulation by itself solves (8).

## 3. An all-order hostile control with kappa nonzero

For EVERY d>=4 choose

    R=s^(d+1)(s-1)^(d-1), H=d s(s-1), U=R t^d, a in C*,
    P=U^2+a, Q0=U^3+(3a/2)U,
    C=-kappa H/(2d R^2 t^(2d-1)), Qrat=Q0+C, kappa in C*.

This is one unchanged polynomial P and one explicitly RATIONAL Qrat;
Qrat is deliberately not asserted to be a polynomial source. Directly,

    H'-(R'/(d R))H=1,
    J(P,Qrat)=kappa,
    Qrat^2-P^3=-(3a^2/4)U^2-a^3+2Q0 C+C^2.                 (9)

Thus its leading data are h=2,k=3,p=2d,q=3d,w=2d,D=4d,delta=d-1,
G0=-(3a^2/4)R^2 and gcd(d,deg R)=d>=4. Taking a^2=-4/3 normalizes G0=R^2,
exactly the reviewed surviving profile. The nonzero-J correction first
appears delta rows after G0 and preserves that same leading profile.

Let T=R^(1/d). Since d(H/T)=ds/T, first exactness passes. The ENTIRE inverse is

    t=xi^(-1) T^(-1) (1-a xi^(2d))^(1/(2d)).                (10)

Hence L_j=0 unless j=2dm-1 for m>=1, in which case
`L_j=T^(-1) binom(1/(2d),m)(-a)^m`. Every class in (4) is therefore zero,
at every order, by the SAME primitive H/T. No finite-prefix inference is used.
More generally, for any monic polynomial f and U=R t^d, the inverse of
P=f(U) factors as T^(-1) times a scalar Laurent series in xi. Its whole
tower similarly reduces to first exactness, on any Kummer genus.

The endpoints explain exactly why (9) is not a source counterexample.
In the second chart

    U=(1-u)^(d-1)(uc-1)^d,
    C=-(kappa/2)(1-u)^(3-2d)(uc-1)^(1-2d).

Thus P,Q0 satisfy ALL literal membership rows, and Qrat is regular along
the whole missing boundary u=0 (C there equals kappa/2). But C has a pole
at t=0 and is not in either required polynomial ring. Its t exponent
1-2d is congruent to 1 modulo d. Here e=d, and every homogeneous correction
in C((xi^d)) expands in t exponents divisible by d, so none can cancel it.
Indeed P_s and P_t are both divisible by t^(d-1), independently confirming
that this particular P has no polynomial constant-J mate. This familiar
critical-locus exclusion is not claimed as a new source-profile exclusion;
the new role of the control is passing the complete tower with exact
nonzero J and missing-boundary regularity while exposing the retained pole.

## Evidence, surviving suffix, and next action

`verify.py` checks original-coordinate full J and power identities, the chart
substitution, the primitive and closed inverse for d=4,5,7. It includes the
reviewed nonzero-residue slice and deliberately wrong forcing/primitive
controls. These exact samples check algebra; (1)-(10) prove the all-order
and all-d claims. Run `timeout 120s python3 verify.py` in this directory.
Exact input/output hashes and the base are in `freeze.json`.

**First gap:** exclude (or realize) (8) for the remaining non-composite full
finite arrays satisfying the same leading profile, kappa!=0, and all rows.
This packet does not eliminate those arrays or construct a Keller pair.
**Surviving suffix:** every reviewed source consequence, first exactness
filter, next-class rejection and conditional integrality consumer remains
valid. No actual chart entrance, literal integrality, W16 or JC2 is proved.
**Strongest next discriminator:** a source-derived condition detecting an
uncancellable endpoint pole modulo the homogeneous freedom (7), uniformly
for the admitted finite A arrays. It must reject the control in (9) by its
actual pole, not by a later exactness class that already vanishes.
**Why the action changes:** retire nonlinear-return cohomology as an
independent mechanism; use the explicit A-only tower for any genuine new
class, and direct new work toward termination/regularity of its primitives.
The identity (1) transfers to all q=1 strict h,k,delta profiles in the same
source frame; the control is scoped to the displayed G>=3 family.
