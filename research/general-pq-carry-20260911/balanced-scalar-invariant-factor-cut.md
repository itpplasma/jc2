# A completed scalar invariant: an early-balance factor cut and a gap exclusion

13 September 2026. **AUTHOR PROOF; independent review pending.** The results
below are universal within their stated polynomial-series hypotheses. They do
not prove unrestricted JC2, automatic transverse regularity of the finite
Magnus packet, or reduction of every balance to the gap-separated class.

## 1. Statement and exact provenance

Work in `C[w][[x]]`. A prime means a monic irreducible polynomial in `C[w]`.
Fix positive integers `delta,rho` with `N0=5*delta-3*rho>0`, and a nonzero
constant `kappa`. Suppose the four series `H,N,Q,R` satisfy

    N^2-H*Q = x^rho*R,                                      (S)

    B = (x*N_x+(rho-2*delta)*N)*Q_w
        -N_w*(x*Q_x+(2*rho-3*delta)*Q)
        -2*((x*H_x-delta*H)*R_w
            -H_w*(x*R_x+(3*rho-4*delta)*R))
      = kappa*x^N0.                                        (J)

Their constant coefficients are the nonzero saturated data

    G=D*T^3,       n=(gamma^2/6)*D*T^2*S,
    q=gamma*D*T*S^2,        r=D*S^3,
    gamma^3=36,            gcd(T,S)=1.                      (L)

Here `D,T,S` are polynomials, not necessarily squarefree or pairwise coprime.
Assume `G` is not a proper power up to a constant: the gcd of all its positive
prime multiplicities is one. Set `g=deg G`, and impose the coefficientwise
bounds

    deg_w H_i <= g,
    deg_w N_i, deg_w Q_i, deg_w R_i < g.                     (D)

In particular `deg r<g` forces `deg T>deg S`, so `T` is nonconstant.
These are the ordinary primitive saturated square-core hypotheses; no claim
is made that they cover the nonprimitive or arbitrary-p:q sectors.

**Theorem A (no jet-gap hypothesis).** If `0<rho<=5*delta/4`, then

    T divides D,
    4*deg(r)>g,       4*deg(n)>3*g,       2*deg(q)>g.         (A)

Thus this whole early-balance region is impossible whenever the normal-degree
bound is `deg_w N_i<=s<=3*g/4`. The statement allows every lower moving
coefficient, every zero correction, and every root multiplicity in (L).

**Theorem B (gap exclusion, all scalar timings).** Let `rho=2*h` for a positive
integer `h`. Under (S), (J), (L), (D), it is impossible that

    H_i=N_i=Q_i=0 for every 0<i<h.                          (GAP)

There is **no gap assumption on R**. Corrections at `h`, at intermediate
orders `h<i<2*h`, at `2*h`, and afterwards are unrestricted. This eliminates
the entire half-step-gap primitive family, not only the fixed-R affine
countercontrols or a finite list of beta values. It does not justify erasing
actual lower core jets in a general branch.

Source lineage: the normalized equations and saturated factorization are in
`saturated-balance-ufd-parametrization.md` and
`primitive-zero-lambda-universal-endpoint-order-trichotomy.md` on main
`3bf026a918c6e2854ca644522d94badb236951f3`. The first-square syzygy, first
bracket, and moving-second-row questions were read on max
`ad405fc3f6d85293508ba4702a10aa721a375b7c`, in
`first-order-balanced-deformation-cokernel.md` and
`second-bracket-resonance-control.md`. All formulas needed from that branch
are restated below; importing or merging its other claims is unnecessary.
The completed invariant, Theorem A, and the arbitrary-second-correction
primitive exclusion are the new argument in this note. Historical novelty
has not been certified. This is not an independent review of either branch.

## 2. An exact transport identity, before truncation

Put

    C=N^2-H*Q,       F=2*H*R-N*Q/3.                         (1)

The degree bound gives `deg_w F_i<2*g`. In `C(w)[[x]]`, where H is invertible,
straight differentiation gives

    B = (delta-x*H_x/H)*F_w
        +(x*F_x+(3*rho-5*delta)*F)*H_w/H + E_C,             (2)

where

    3*H^2*E_C = (-10*delta+6*rho)*C*H*N_w
                  +(5*delta-3*rho)*H*N*C_w
                  +2*x*C*H_w*N_x-2*x*C*H_x*N_w
                  -3*x*H*C_w*N_x+3*x*H*C_x*N_w
                  +x*N*C_w*H_x-x*N*C_x*H_w.                (3)

This is an algebraic identity: substitute `Q=(N^2-C)/H` and
`R=(F+N*Q/3)/(2*H)` into (J) and apply the product rule. It makes no
convergence, squarefree, or finite-jet sufficiency assumption. Because
`C=x^rho R`, the error starts at order `rho`.

At a first nonzero coefficient `F_j`, for `j<min(rho,N0)`, (2) becomes

    delta*G*F_j' + (j-N0)*G'*F_j=0.                         (4)

A nonzero rational solution has `F_j=c*G^a`, with
`a=(N0-j)/delta`. Comparing prime valuations proves that `a` is an integer
when G is primitive. If F_j is polynomial, `a>=0`; since `j<N0` and
`deg F_j<2g`, the only possibility is `a=1`. Therefore the only possible
first coefficient below both orders is

    j*=N0-delta=4*delta-3*rho,       F_j*=c*G.               (5)

When `j*>0`, replace R **for this jet argument** by

    R_tilde=R-(c/2)*x^j*.                                  (6)

The bracket (J) is unchanged exactly: its change is
`-c*(j*+3*rho-4*delta)*x^j* H_w=0`. The square equation through order rho
and all leading coefficients are unchanged. Its later rows are not claimed
unchanged. Also `F_tilde=F-c*x^j*H` removes (5). Applying the first-nonzero
argument again proves

    F_tilde=0 mod x^min(rho,N0).                           (7)

There is only one possible exceptional order, so this is not an unbounded
row-recursion argument. If no exceptional coefficient occurs, no replacement
is made. The replacement is not a new Keller pair or a source transformation.

## 3. The first forced-square row and the completed invariant

Assume `rho<=N0`. Use (7), and write F for the normalized F. At order rho,
(3) depends only on G,n,r and equals

    (5/18)*n^3/G^4 * (delta*G*n'+(rho-2*delta)*n*G').        (8)

Here `r=n^3/(6G^2)`, which follows from (L). Consequently, with

    Phi = F_rho + (5/72)*n^4/G^3
        = F_rho + (5*gamma^2/72)*D*S^4/T,                 (9)

the full coefficient at that order is exactly

    B_rho = delta*Phi'+(4*rho-5*delta)*(G'/G)*Phi.          (10)

Equation (10) includes **all** lower moving jets: they occur in F_rho.
They disappear from (8) because C first occurs at order rho and all earlier
F coefficients have been normalized to zero. Discarding arbitrary lower H
or N coefficients was not used.

## 4. Proof of Theorem A

If `rho<N0`, (10) is homogeneous. If Phi is nonzero it is a rational
constant multiple of `G^a`, where `a=(5*delta-4*rho)/delta` is an integer by
primitivity. At a prime of T put `d=ord_pi D`, `e=ord_pi T>0`. Since S is a
unit there, a putative `d<e` gives

    ord_pi Phi=d-e<0,

because F_rho is polynomial. This cannot equal `a*(d+3e)`: a nonnegative
integer gives a nonnegative order, while a negative integer gives order at
most `-(d+3e)<d-e`. Phi=0 is equally incompatible with that pole. Thus
`d>=e` at every T-prime, proving `T|D`.

If `rho=N0`, (10) is instead `delta*Phi'=kappa`. A rational function with
constant derivative is affine and has no finite poles, so the same conclusion
`T|D` follows. This also covers the scalar-coincidence endpoint exactly.

Write `D=T*E`. E cannot be constant, since otherwise `G=E*T^4` is a proper
power. Therefore

    deg D > deg T,
    4*deg r-g = 3*(deg D-deg T)+12*deg S > 0.

The saturated degree identities
`deg n=(2g+deg r)/3` and `deg q=(g+2deg r)/3` prove (A).
No rational function has been promoted to plane polynomiality; polynomiality
of the actual coefficients F_rho is an input of (D).

## 5. First and second half-step jets

For Theorem B, first suppose R also has no corrections below h. Write

    H=G+x^h*a+...+x^(2h)*a2+...,
    N=n+x^h*u+...+x^(2h)*u2+...,
    Q=q+x^h*v+...+x^(2h)*v2+...,
    R=r+x^h*b+...+x^(2h)*b2+... .

Only products of the h coefficients can contribute nonlinearly at 2h.
The omitted intermediate coefficients are not zero but cannot affect these
two rows. The first square row is

    2*n*u=a*q+G*v.

Its complete polynomial solution, using only gcd(T,S)=1, is

    a=T*A,       u=(3/gamma)*S*A+T*L,
    v=(gamma^2/3)*S*L.                                    (11)

Set

    M=T*L-(3/gamma)*S*A,
    Xi=S^3*A-gamma*T*S^2*L+2*T^2*b.

Then

    F_h=D*T*Xi,
    C2 := r-u^2+a*v = D*S^3-M^2.                          (12)

The second square row is `2*n*u2-a2*q-G*v2=C2`. Its left side is divisible
by DT, so `DT|C2` is necessary; no division by a potentially vanishing
coefficient is involved in this assertion.

When the h bracket is zero, (4) and the degree bound force `F_h=0`, except
at `7h=4delta`, where `F_h=cG`. In the latter case replacing `b` by `b-c/2`
removes it. It leaves the square rows through 2h unchanged and leaves both
bracket rows unchanged, because both changes have the factor `7h-4delta`.
Thus the rows can be analyzed with

    Xi=0.                                                  (13)

From (13), expressed in terms of M,

    A=T^2*b/S^3-gamma*M/(2S),
    T*L=(3/gamma)*T^2*b/S^2-M/2.                          (14)

Localizing at each T-prime (where S is a unit), polynomiality of L gives
`T|M`. Together with `DT|DS^3-M^2`, valuation comparison now gives, at every
T-prime,

    d=2*ord_pi M >= 2e.                                  (15)

Indeed, if the two orders d and 2*ord_pi M differed, their minimum would be
at most d, below the required d+e. This includes arbitrary repeated factors.
In particular `T^2|D`.

Define the actual second coefficient and its completion by

    F2=2*(G*b2+a*b+a2*r)-(n*v2+u*v+u2*q)/3,
    Phi2=F2+(5/72)*n^4/G^3.                               (16)

Substitution of (14) gives the cancellation

    2*a*b-u*v/3=-(gamma^2/9)*S*M^2/T.                      (17)

Every linear second-coefficient term in F2 is divisible by D. Writing
`DS^3-M^2=DT*Cbar`, equations (16)-(17) therefore prove

    Phi2=(D/T)*(T*J-(gamma^2/24)*S^4),   J in C[w].        (18)

For precision, one may take

    J=(2*(G*b2+a2*r)-(n*v2+u2*q)/3)/D
        +(gamma^2/9)*S*Cbar.

This is the key **produced** congruence. It is not an assumed divisibility
premise. In particular Phi2 is nonzero and, for every T-prime,

    ord_pi Phi2=d-e,        0<d-e<d+3e=ord_pi G.          (19)

The second-row calculation gives

    B_(2h)=delta*Phi2'+(8h-5delta)*(G'/G)*Phi2.             (20)

The transport identity (2)-(3) controls intermediate `F` coefficients by
(4)-(5), but a single exceptional mode `F_j=cG` can remain unless it is
separately normalized. No vanishing of all intermediate coefficients is
needed here: direct expansion of the two isolated rows proves (20) without
imposing a condition on those intermediate coefficients.

## 6. All scalar timings, and removal of the R gap

Keep `rho=2h` and `N0=5delta-6h>0`.

* If `N0>2h`, both rows in (20) are homogeneous. A nonzero rational solution
  is `Phi2=c G^a` with an integer a. Its valuation at a T-prime cannot be
  strictly between zero and `ord_pi G`, contradicting (19).
* If `N0=2h`, the h row is nonresonant and (20) gives
  `delta*Phi2'=kappa`, so Phi2 is affine. But (18) makes it divisible by
  D/T. This divisor has degree at least two: degree one would force linear
  T and D a constant multiple of T squared, making G a fifth power. Thus
  an affine Phi2 with nonzero slope is impossible.
* If `h<=N0<2h`, the scalar row has no quadratic contribution and precedes
  the forced square row. Its first square syzygy implies `DT|F_N0`, while
  its bracket is `delta*F_N0'=kappa`. But `deg DT>=2`: otherwise D is
  constant and T linear, making G a cube. Again a nonzero-slope affine
  polynomial is impossible.
* If `N0<h`, no bracket coefficient can supply the nonzero scalar when all
  four series have a gap.

Finally allow every coefficient of R below h while retaining (GAP) only for
H,N,Q. Before order h, `F_j=2G R_j`. Every pre-scalar nonzero first row is
again restricted by (4) to the single constant R mode at j*. Remove it by
(6). The leading data and square through rho=2h are unchanged. If the scalar
arrives before h, its row requires `2G R_N0` to be affine with nonzero slope,
which is impossible since g>=2. Otherwise all R coefficients below h vanish
after that one permitted jet normalization, and the preceding four cases
apply. This proves Theorem B with a completely moving remainder.

Only the indicated square and bracket rows are used. No assertion is made
that the auxiliary R normalization preserves the full square equation past
rho, or represents an allowable transformation of the actual plane pair.
It is enough that any alleged solution supplies these incompatible jets.

## 7. What to do with this result

Theorem A is a genuine new necessary factor/degree cut for the primitive
producer, with arbitrary early moving jets. Apply it before allocating
low-normal-degree early-balance work. Theorem B discharges all half-step-gap
primitive attempts, including arbitrary polynomial second corrections and
moving R. Do not reopen that class by changing a fixed ansatz to a generic
second-row matrix.

The general primitive problem still permits **earlier moving H/N/Q jets**,
particularly when the scalar arrives before the first forced-square row.
The next mathematical task is to use (2)-(3), not another fixed-depth rank
sample, to control their nonlinear contribution to F. A claim that those jets
can always be absorbed into polynomial saturated factors needs its own proof;
the non-tangent deformations on max prevent assuming it.

The nonprimitive and arbitrary-p:q sectors, the unrestricted front-end, and
the finite-Magnus transverse producer are not closed by this note.

## 8. Replay and evidence boundary

Run `python research/general-pq-carry-20260911/check_balanced_scalar_invariant_factor_cut.py`
with SymPy installed (or the repository's uv invocation). It checks the
identities with symbolic parameters and free functions, the complete syzygy
and second-row congruence, resonance normalization, multiplicity arithmetic,
and the proper-power controls. The written UFD/degree argument proves the
stated families; finite replay is only self-audit. No independent reviewer,
Lean kernel, or historical novelty certificate is claimed.
