# Briançon source volume: complete generic-curve checkpoint

Status: AUTHOR-PROOF with EXACT-COMPUTATION-SCOPED replay; no independent review.
Owner: briancon_volume_low. Base: 102953b37276795ee956ff39a21d1622d669b6cb.

## Claim and scope

For the original plane polynomial
`s=xy+1`, `p=xs+1`, `u=p²(s²+y)−5ps/3−s/3`, the smooth projective
generic fibre has genus one and exactly three geometric source punctures.
The relative source volume determined by `du wedge alpha=dx wedge dy`
is a nonzero everywhere holomorphic differential. Consequently no rational
Hamiltonian slice exists, while the FULL all-boundary logarithmic coefficient
lattice contains 1 and generates the unit source ideal. This is a calibration
of the rational-slice hypothesis, not a new Keller exclusion or universal result.
The original carrier is `C[x,y]`, not an abstract replacement surface.

## Complete curve and source marking

Work over K=C(U), with U equal to the original polynomial u (no rescaling).
On the birational chart, x=(p−1)/s and y=s(s−1)/(p−1). Set

    B=8p²−4p−1,
    F=3p³s²−Bs−3U(p−1),
    w=6p³s−B,
    D=B²+36U p³(p−1).

Direct substitution gives F=0 and w²=D. The discriminant of D is
`−559872 U²(9U+16)²`, nonzero in K. Thus the smooth completion E of w²=D
is geometrically integral of genus one. Its leading coefficient is 64+36U,
nonzero; over the algebraic closure there are two distinct points at infinity.
The inverse formulas provide the same function field, not merely a finite map.

Every possible pole of x or y lies over p=0, p=1, or p=infinity:
outside these sets s is finite, and F implies s=0 only at p=1.
Here is the exhaustive marking over the algebraic closure of K.

* At p=0, w=+1 has s=−3U, hence is retained at
  `(x,y)=(1/(3U),−3U(3U+1))`.
* At p=0, w=−1 has s~−1/(3p³), x~3p³ and y~−1/(9p⁶).
  This is one missing point.
* At p=1, w=+3 has s=1+(U+1)(p−1)+higher terms. It is retained at
  `(x,y)=(0,U+1)`.
* At p=1, w=−3 has s=−U(p−1)+higher terms. It is retained at
  `(x,y)=(−1/U,U)`.
* At either infinity point write t=1/p and w~a p² with
  a²=64+36U. Then s~c t with c=(a+8)/6 nonzero, so
  x~1/(c t²), y~−c t². Both points are missing.

The expansions at p=1 follow from the implicit derivative of F (F_s=±3).
The affine source generic fibre is smooth: where p−1 is nonzero the chart
has invertible coordinate Jacobian and the quartic normalization is smooth;
at the two retained p=1 points the directly differentiated source polynomial
has nonzero differential (at x=0 its y derivative is 1; at s=0 its
restriction along xy=−1 is u=y). Thus the listed regular points really
identify the source curve with E minus these three points. Equivalently,
the rational x,y extend exactly at the retained points, and their inverse
p,s maps identify the smooth source there. No branch over a denominator is
silently discarded. The resulting b1=2g+3−1=4 agrees with the cited theorem.

## Volume and full coefficient consequence

Directly on the original source, Jac(p,s)=p−1. From the displayed curve
relation, u_s=w/[3(p−1)], so

    alpha=−3 dp/w,
    du wedge alpha=dx wedge dy.

The independent replay differentiates the original expanded polynomial and
checks `−3 Jac(u,p)=w` after original-source substitution. It rejects the
reversed sign. This pins the volume normalization independently of the
birational derivation.

On a smooth squarefree quartic curve dp/w is regular and nonzero everywhere:
at a simple finite branch root w is a parameter and dp/w is a unit times dw;
at infinity t=1/p gives dp/w a unit times dt; elsewhere p is an unramified
parameter and w is a unit. Therefore alpha has divisor zero.

Let Delta be the FULL reduced divisor of the three missing points, and define

    W={h in K(E): h alpha belongs to H^0(E,Omega^1_E(Delta))},
    M=W intersect C[x,y].

Since alpha has divisor zero, W=L(Delta). Its FULL K-basis is

    1, p, h=(w−1)/p=6p²s−8p+4.

The last identity holds already as a polynomial identity in the original
source: p*h=w−1. At p=0 on the retained branch w=+1, the curve equation
gives w=1+4p+higher terms, so h tends to 4 and is regular. On the omitted
branch w=−1, h has leading term −2/p and exactly a simple pole. At infinity,
set t=1/p and v=w t². Then v²=t⁴D(1/t), v(0)²=64+36U is nonzero,
and h=v/t−t. Thus h and p have at most simple poles at each of the two
infinity points. Neither has other poles. The sign w=+1 is the RETAINED
p=0 branch; using (w+1)/p instead would introduce a pole on that branch.

These three functions are K-independent: any dependence with nonzero h
coefficient would make w rational in p, contradicting the squarefree quartic
quadratic extension; a dependence between 1 and p contradicts transcendence
of p over K. Riemann–Roch gives dim_K L(Delta)=3: on this genus-one curve
deg Delta=3 and L(−Delta)=0. This proves completeness on the entire boundary,
not merely membership of selected sections.

Let A=C[U]=C[u] and N=A*1+A*p+A*h inside S=C[x,y]. The source total degrees
of 1,p,h,u are 0,3,8,10 respectively. Hence for every c in C, a nonzero
constant-coefficient combination of 1,p,h has degree at most 8 and cannot
belong to (u−c), since every nonzero multiple of u−c has degree at least 10.
The combination is nonzero because the three source degrees are distinct.
Their images are therefore independent in every S/(u−c), without any
smoothness or irreducibility assumption on that special fibre.

If (u−c)f lies in N for f in S, reduction modulo u−c forces each of its
three A coefficients to vanish at c. Divide all coefficients by U−c and
cancel u−c in S to obtain f in N. Factor any nonzero A polynomial into
linear factors to conclude A-saturation. Every f in W intersect S has an
A multiple in N by clearing its K coefficients. Thus the ENTIRE lattice is

    M = A*1 direct_sum A*p direct_sum A*(6p²s−8p+4),
    S M = S.

Independence over A follows from independence over K. This is an exact
all-special-fibre saturation statement, not a finite coefficient cutoff.

A rational Hamiltonian slice would give df=alpha on E. A pole of a rational
function in characteristic zero forces a pole of its derivative, so a rational
function with holomorphic differential has no poles and is constant on E.
This contradicts alpha nonzero. The same argument excludes a polynomial mate.
This does not challenge Keller inversion; this polynomial is not a Keller
component. It exhibits why smoothness, all-fibre irreducibility, and a unit
full-logarithmic coefficient ideal alone cannot produce a rational slice.

## Literature boundary, computation, and non-claims

Read depth: formula (1.5) and Theorem 1.7(1),(2),(5) in Dimca–Sticlaru,
https://arxiv.org/html/2406.19795v4 . The formula agrees exactly; their g is
our u. Their all-fibres-smooth and all-fibres-irreducible assertions are
QUOTED-CHECKED here, attributed there to ACL1994,
https://doi.org/10.1007/BF01459795 . We have not reconstructed their claims
at every special value. The generic curve and differential assertions above
are independently derived and need no special-fibre claim.

Replay: `python3 research/autonomous-20260922/briancon-volume-low/check.py`.
Exact Q(U) arithmetic, no cutoffs or Groebner search. The behavioral oracle
differentiates the original polynomial and checks the exceptional retained
points in that polynomial. The completing-square test caught an initial
12U-for-36U transcription error; the final convention is U=u throughout.
The wrong 12U coefficient and reversed volume sign are rejected mutations.
The rank-three extension additionally checks the original polynomial identity
for h, all four local boundary/retained branch tests, the exact degree bounds,
and the Riemann–Roch dimension calculation. The saturation proof is symbolic
and applies to every c, rather than sampling special fibres.
No novelty claim about elliptic Keller exclusions; no universal producer,
no authority edits. This is NOT a joint-hypothesis countercontrol: its W
contains 1 and therefore fails base-field avoidance W intersect K={0}; it
also has no rational Hamiltonian slice. Both missing hypotheses must remain
visible in any downstream use.
