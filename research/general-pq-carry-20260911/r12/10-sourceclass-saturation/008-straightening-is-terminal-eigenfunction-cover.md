# The formal straightening coordinate is the terminal eigenfunction cover

Date: 2026-09-16.
Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Status: **AUTHOR PROOF; independent review pending.**

This note identifies the exact formal Hamiltonian straightening of note 007
with the finite algebraic eigenfunction cover constructed independently in
R12-04.  The identification is useful because it shows that the source-class,
Hamiltonian and Sol-globalization routes have the same missing object.  It does
not prove that object rational.

## 1. Exact invariant equations in straightened coordinates

Keep `alpha=mD`, `beta=nD`, `gcd(m,n)=1` and the unique formal straightening

    F=T^alpha h(Z),
    G=T^beta  k(Z),                                    (1)

where `Z=z+O(t^-1)` and `T=t*(1+O(t^-1))`.  Choose integers `a,b` with

    a*m+b*n=1.                                         (2)

Put

    zeta=G^m/F^n,
    r=F^a G^b,
    psi=k^m/h^n,
    R0=h^a k^b.                                        (3)

Then there are exact identities in the formal field

    zeta=psi(Z),
    r=T^D R0(Z).                                       (4)

The first follows because `m*beta=n*alpha=mnD`; the entire T-power cancels.
The second follows because `a*alpha+b*beta=D(am+bn)=D`.  Negative `a` or `b`
are harmless in the function field; no claim of polynomiality is made for
`R0` separately when a Bezout exponent is negative.

Set

    Theta=T^-1.                                        (5)

Then (4) is exactly

    psi(Z)=zeta,
    Theta^D=R0(Z)/r.                                   (6)

These are the defining equations of the finite angular/radial algebraization
in R12-04, with the branch normalized by `Z=z+O(t^-1)` and
`Theta=t^-1+O(t^-2)`.

## 2. The radial straightening coordinate is the normalized eigenfunction

Let `partial_F,partial_G` be the derivations dual to `dF,dG` in the finite
separable straightening field, and define

    V=mF partial_F+nG partial_G.                       (7)

The derivation

    V0=(T/D) partial_T                                  (8)

satisfies

    V0(F)=mF,
    V0(G)=nG.                                          (9)

A derivation of an algebraic separable extension is uniquely determined by
its restriction to the base field `C(F,G)`, so

    V=(T/D) partial_T.                                 (10)

Consequently

    V(Theta)=-(1/D)Theta,
    V(Theta^H)=-(H/D)Theta^H.                          (11)

The series `Theta^H` has leading term `t^-H` with coefficient one.  R12-04
proves uniqueness of the formal solution of

    V(Y)=-(H/D)Y,
    Y=t^-H*(1+O(t^-1)).                                (12)

Therefore

**Theorem 15 (bridge).** The normalized terminal eigenfunction is exactly

    Yhat=Theta^H=T^-H.                                 (13)

The R12-04 finite cover is precisely the finite algebraization of the radial
coordinate of the unique source-class straightening.  In particular the
rational-globalization question

    Yhat in C(x,y)                                     (14)

is exactly the question whether the H-th inverse power of the straightening
radial coordinate descends to the original source field.

This makes the three formulations equivalent at the terminal state:

1. source-class zero plus complete marks gives a formal exact Hamiltonian
   straightening;
2. the radial component of that straightening gives `Yhat` by (13);
3. rational descent of that component activates the independently reviewed
   Sol obstruction.

No one of these bullets supplies (14) automatically.

## 3. Why the obvious source-deck shortcut does not globalize the branch

The terminal source chart is

    x=A(t)+z*t^R,
    y=t^-H.                                            (15)

As a function-field cover, adjoining `t` to `C(x,y)` gives the cyclic
`H`-fold Kummer deck action.  For `xi^H=1`, fixing `x,y` requires

    t -> xi*t,
    z -> xi^-R*z
         +xi^-R*(A(t)-A(xi*t))*t^-R.                  (16)

This is an exact substitution.  If `A` has a term `a_L t^L` with `L>R` and
`xi^L != 1`, then the second summand in (16) contains

    xi^-R*a_L*(1-xi^L)*t^(L-R),                       (17)

which has positive t-degree.  Hence that deck element moves the selected
`t=infinity,z=finite` terminal valuation to a different boundary branch.  It
is therefore invalid to apply local uniqueness of (12) at one completion and
conclude that every source-deck element fixes that local series.

This is the completion-level form of the deck/endpoint warning recorded in the
R10/R11 packets.  The high polynomial centre is not decorative: a centre term
whose exponent is nontrivial modulo H can make the terminal place fail to be
stable under the corresponding deck element.  Terms with exponent divisible
by H do not produce this particular movement and are not discarded.

Even on a chart where the selected valuation is deck-stable, local deck
invariance would only put `Yhat` in the corresponding **completed** fixed
field.  It would still not imply (14).  A basic control is an algebraic power
series such as `sqrt(1+s)` in `C[[s]]`: it is algebraic over `C(s)` and lies in
the completion, but is not rational in `C(s)`.  Thus completion membership or
local deck invariance cannot replace the rational-descent theorem.

## 4. Relation to the exact Hamiltonian factorization

By note 007 the straightening map is exact weighted-symplectic once the
complete polynomial-descent flux mark is imposed.  Theorem 15 says that the
same map nevertheless carries a generally nontrivial algebraic radial
coordinate.  Exact Hamiltonianity therefore does not imply rationality of its
coordinates.

Conversely, if a future marked-orbit theorem proves that the exact Hamiltonian
straightening is rational over the original source field, then (13) immediately
gives R12-04's missing rational eigenfunction.  Under the reviewed R12-05 Sol
scope this would exclude the terminal state.  It is enough, more weakly, to
prove rationality of the logarithmic angular scalar of R12-04/06; the present
identification does not supply that scalar descent either.

## 5. Exact remaining bridge

The source-class lane may therefore target one sharply stated producer:

> prove from the COMPLETE finite original-image, both-endpoint, deck/root,
> pair-tail and H6/U1 marks that the exact formal Hamiltonian straightening has
> `T^-H` (or the R12-04 logarithmic scalar) in the original field.

A finite algebraic equation, local deck invariance, zero flux, and formal
Hamiltonian factorization are all necessary structure but are individually
insufficient.  This note removes ambiguity about which algebraic cover those
structures describe; it does not hide the remaining globalization step.
