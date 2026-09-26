# Finite-level and signed xy capacities on the original Keller source

2026-09-24. AUTHOR-PROOF; independent review required.
Owner: row8c_actual_adapter. Row 8c remains open.

## 1. Exact hypotheses and new conclusions

Use one actual polynomial Keller pair F=(P,Q) on X=A2_(x,y), its same finite
normalizer Y, and t=xy, B=x^3y^2. All missing primes are retained, including
index-one omissions. Write delta_T(Z)=f_Z n_T(image Z), with n_T=0 when
T is constant, for T=P,Q. Let W(T) be the original diagonal Laurent width
from reviewed CAP, including exponent zero. For c!=0 let W_c(T) be the
Laurent width in x of T(x,c/x)-lambda over C(lambda), again including zero.
In particular W_c(T)=0 if T is constant on xy=c.

For every nonzero complex c the exact identity is

    W(T)-W_c(T)
      = sum_(Z missing, v_Z(t-c)>0) v_Z(t-c) delta_T(Z).   (FC_c)

This holds for BOTH outputs on the same primes. Moreover every missing
prime with v_Z(t)=0 has constant residue t=c_Z in C*, and consequently
occurs in FC_(c_Z). Thus the finite-level identities account for the whole
valuation-zero sector, including P-constant primes via the Q coordinate.

There are only finitely many nonzero levels c with a missing prime above
them. They belong to the union of the nonzero roots of the nonconstant
extreme-diagonal coefficient polynomials of P and Q, specified below.
This is a global source statement, not a statement about a truncated jet.

A complete signed complement is given in Section 5. It explicitly retains
both finite-target missing poles of t and output-polar punctures. Neither
identity eliminates the valuation-negative sector by itself.

## 2. Finite-level proof and every boundary contribution

Fix c!=0 and resolve P,Q,t by boundary blowups of the original P2, leaving
X unchanged. Take a generic completed P fibre. As in reviewed CAP, the
mapping degree of t on it, summed over components if necessary, is W(P).
Subtracting c does not change that mapping degree.

Inside X, t=c is the smooth hyperbola parametrized by (x,c/x), x in C*.
For generic lambda, intersections with P=lambda are the roots of the
Laurent polynomial P(x,c/x)-lambda. Its two endpoint coefficients are
nonzero by definition of W_c, so multiplying by its lowest x power gives
exactly W_c(P) roots in C*, counted with intersection multiplicity. If the
restriction is constant, generic lambda avoids its value and there are no
intersections: W_c=0 is the correct count. Choosing generic lambda also
avoids the critical values of any nonconstant restricted Laurent polynomial.
There is no axis contribution here because c!=0.

At a horizontal boundary component C with a=v_C(t-c)>0, write
u=t-c=z^a U and B=z^b V, U,V units, b any integer. The SAME identity

    dx wedge dy = -du wedge dB/B

gives order >=a-1>=0. A pole of Q of order q>0 while P is nonconstant
would instead give order -q-1 in dP wedge dQ, impossible by full J.
Hence both outputs are finite on C and its image is a curve. The resolved
map's Stein factor over the affine target is the same Y. C maps to a prime
Z, with unchanged valuation and residue field, not a contracted point.
It is missing: its centre on the original P2 is at infinity, whereas a
retained generic point in X makes both x,y regular and has affine centre.
This is the retained-prime audit; positivity of u alone is not its reason.

Conversely every missing prime with v_Z(t-c)>0 and delta_P(Z)>0 appears as
such a component on a common resolution. A generic fibre avoids boundary
crossings and P-constant boundary components. Each horizontal C contributes
v_Z(t-c) at each of its delta_P(Z) transverse intersection points. Thus
all boundary zeros, and no Q-polar or retained boundary terms, give the
right side of FC_c. Degree of the entire zero divisor is W(P). Subtracting
the exact affine count W_c(P) proves the identity. Reversing P,Q proves
its Q version without changing the prime labels.

The argument is independent of cancellation in support or blowup choices:
W_c is defined after actual Laurent specialization and cancellation, and
the orders and residue degrees are valuations of the actual rational
functions. Further resolution preserves their divisor accounting.

## 3. Every valuation-zero missing prime has a finite constant level

Let Z be ANY missing prime with v_Z(t)=0. Put b=v_Z(B). Since
x=B/t^2 and y=t^3/B, b=0 would make x,y both units at Z. That would give
an affine centre for its valuation on the original P2, contradicting that
Z is missing by the same centre argument. Therefore b!=0.

The normal surface Y is smooth at a general point of Z. Choose local
parameters (z,w), Z={z=0}, and write B=z^b V, with V a unit. If the
nonzero residue t_0(w) of t were nonconstant, then

    dt wedge dB/B
      = b t_0'(w) dw wedge dz/z + terms of order >=0.

The displayed coefficient is nonzero in characteristic zero. Consequently
the original volume would have order -1 at Z. But the finite map Y->A2
has, at a generic divisor point, volume order e_Z-1>=0: the residue
extension is separable and e_Z>=1, including unramified omissions.
The full Keller identity is a contradiction. Hence t_0 is constant.
The constant field of the complex curve is C, so t_0=c_Z in C*.
It follows that v_Z(t-c_Z)>0. No other finite level can belong to this Z.

A finite map cannot contract Z to a point, so at least one of delta_P(Z),
delta_Q(Z) is positive. Applying that coordinate's FC identity puts c_Z
among the positive-width-drop levels. This also handles P-constant primes.

## 4. Exact finite candidate levels and the GI10 condition

Write T(x,c/x)=sum_n A_n(c)x^n, where

    A_n(c)=sum_(i-j=n) T_ij c^j.

These are actual polynomials, not formal leading coefficients. If an
extreme exponent n of W(T) is nonzero, a width drop requires A_n(c)=0
at at least one such extreme. If the extreme is zero, -lambda prevents
its loss. Thus only the finitely many nonzero roots of the extreme A_n
can support a width drop. If both nonzero extreme coefficients are
monomials in c, there is no drop at any c!=0.

For the exact FINITE GI10-repaired P from the preceding packet,

    n_plus=10, A_10(c)=c^14;
    n_minus=-1, A_-1(c)=-c.

Thus W_c(P)=W(P)=11 at every c!=0. CONDITIONAL CONSEQUENCE: any ACTUAL
polynomial completion that retains these extreme exponents and rootless
extreme coefficient polynomials has no valuation-zero missing prime with
P nonconstant. Under the complete active n_P>=2 hypothesis this excludes
ALL RAMIFIED primes with v_Z(xy)=0. P-constant index-one omissions still
require Q's identity. The finite GI10 calculation does not establish the
condition for an unknown actual completion, nor a Keller mate.

The extreme-diagonal condition cannot be inferred from any fixed finite
jet at the D0/E/M charts. Given an arbitrarily large integer K, add

    t^K B^10

to that finite P. This is the original polynomial x^(K+30)y^(K+20).
It vanishes to order K in all three named charts, does not change the axes,
and leaves the extreme exponents 10,-1. Yet

    A_10(c)=c^14(1+c^(K+6))

now has nonzero roots. This is a support-only mutation, not a full-J
counterexample; it proves exactly why finite jets do not give the required
rootless-diagonal hypothesis. The local support controls already show
capacity eight rather than the desired bound five.

## 5. Complete signed two-coordinate ledger

On one common resolved original source let H_P be the boundary components
where P is nonconstant and Q has a pole; define H_Q with P,Q reversed.
Set d_T(C)=degree of T on the normalization of C, and a_C=v_C(t).
For every C in H_P or H_Q, a_C<0. Indeed if a_C>0 the reviewed CAP volume
bound rules out the other output pole. If a_C=0, dt is regular and dB/B
has at worst a simple pole, so the volume order is >=-1, again inconsistent
with the other output's order -q-1<=-2. This proves the assertion also
when the residue of t is constant.

Define the nonnegative integers

    R_P = sum_(C in H_P) (-a_C) d_P(C),
    R_Q = sum_(C in H_Q) (-a_C) d_Q(C).

All poles of t on the generic P fibre are boundary points. Each horizontal
boundary component is either finite in Q (hence an actual missing prime)
or in H_P. The same centre argument excludes retained boundary divisors.
Generic fibres avoid every other boundary component and crossing. Counting
the pole divisor therefore gives

    W(P) = sum_(Z missing, a_Z<0) (-a_Z) delta_P(Z) + R_P,
    W(Q) = sum_(Z missing, a_Z<0) (-a_Z) delta_Q(Z) + R_Q.  (POLE)

Together with reviewed CAP for both outputs, this is the signed vector
identity

    sum_(Z missing) a_Z (delta_P(Z),delta_Q(Z))
      = (R_P-A(P), R_Q-A(Q)),                            (SIGNED)

where A(T)=deg T(x,0)+deg T(0,y). Valuation-zero primes have zero signed
weight but are separately and completely counted by FC_c. These formulas
retain P-constant and Q-constant primes and every index-one omission.
They are exact necessary source identities, not a construction of Y.

## 6. Compatible numerical ledger and the missing global hypothesis

Here is an explicit INTEGER LEDGER showing why these identities alone do
not force either capacity <=5 or absence of an extra negative-t active
prime. It is NOT an original Keller source, a covering action, or a claim
that all global source contracts can be realized together.

Take (C(P),C(Q))=(8,12), (A(P),A(Q))=(3,3), so (W(P),W(Q))=(11,15).
Keep the two split primes M0,M1 with a=1, f=1, e=3 and image degrees (2,3).
Add a positive-t prime U with a=2, f=1, e=2, degrees (2,3), and a
negative-t prime V with a=-1, f=1, e=3, degrees (2,3). Let V's image be a
third active component, distinct from the two split images; U may lie over
one existing component. Assign v_U(B)=1, avoiding the exhausted D0 centre.
There are no valuation-zero primes in this ledger.
The U valuation has a birational original-field chart
t=z^2 w, B=zw; its volume is -z dz wedge dw, consistent with e=2.
The V valuation has the birational chart t=z^-1, B=1+z^4 w; its
volume is z^2/(1+z^4 w) dz wedge dw, consistent with e=3. These
charts certify only source valuations and volume orders, not polynomial
outputs with the assigned restrictions or an actual finite normalizer.

The positive sums are exactly (8,12). The negative sums are (2,3).
Choose R_P=9,R_Q=12; then POLE reads (11,15)=(2,3)+(9,12).
SIGNED reads (6,9)=(9,12)-(3,3). Every FC_c reads zero equals zero.
Both split primes and their local (4,6) contribution are unchanged.
No index-one omissions are needed for this numerical example; they remain
allowed by the theorem. Polar totals 9,12 are positive integers and can be
formally assigned to one horizontal component in each ledger. This is not
an assertion that such polar components admit a common resolved surface.

This configuration refutes only an ARITHMETIC consequence of the displayed
capacity equations. It does not refute any actual-source exclusion. The
precise unfilled producer is a simultaneous original-polynomial full-J
realization or obstruction for the negative-t missing primes and the two
polar totals on one boundary. Finite jets, isolated local charts, and an
abstract list of indices cannot supply it. No global compatible actual
source satisfying all reviewed premises has been constructed.

## Pinned inputs and verification

- Reviewed CAP and retained/axis dictionary:
  research/coord-20260924/row8c-global-active-support/{proof.md,
  review-luna-low/review.md}.
- Exact split producer and full-J normalizer dictionary:
  research/autonomous-20260923/row8c-index-placement-max/{proof.md,
  application.md,review-astra/review.md}.
- Complete original support and nearest hostile control:
  research/autonomous-20260923/row8c-multichart-support-low/{proof.md,
  review-luna/review.md}.
- Exact finite GI10 coefficients:
  research/autonomous-20260923/campaign_row8c_alllayer/proof.md.

The proof uses exact curve divisor accounting and the full polynomial
Keller identity; no new literature or finite-jet extrapolation. The source
is two-dimensional throughout. A short calibration checks finite-level widths against an explicit generic
fibre of a polynomial automorphism. A separate non-Keller submersion
P=x^2y-x tests a constant restriction on xy=1 and the resulting boundary
zero. This verifies curve-counting conventions, not the universal source
dictionary. check.py ran under timeout 120 with exit zero; its exact output
is saved as check-results.json.
