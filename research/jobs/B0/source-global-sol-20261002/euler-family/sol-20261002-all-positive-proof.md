# All-positive integrable Euler fields: exact leaf time form and first boundary bridge

2 October 2026. Exact reduction / precise block; no at-most-one theorem.
No local-finiteness premise, completeness premise, or boundary sign assumed.
Independent review pending.

## Frozen specification

Base commit supplied by controller:
`d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Independently measured SHA-256 of full `git diff --binary HEAD`, including
staged changes, at start of this task:
`3e22c72aedc2a206dc029a0cb01c060215256b090ff3b1d64ce9238b6d088229`.
The decisive source-to-equations derivation below is exact symbolic
mathematics over C, with no executable search or finite cutoff.

For EVERY polynomial field E=A partial_x+B partial_y on C^2, assume:

* div(E)=c=r+s, with fixed coprime integers 1<r<s;
* a nonconstant rational first integral H in C(x,y), E(H)=0;
* its affine zero set Z is finite and nonempty;
* EVERY z in Z is nondegenerate with the same eigenvalues r,s.

No restriction on degrees, branch counts, or infinity configuration is
added. A generic leaf below is a device applicable to every such source,
not an extra genericity requirement on E. Special fiber values are not
claimed to carry the generic-leaf formulas unchanged.

## 1. Constant divergence gives an exact rational eigenfunction

Let Omega=dx wedge dy and omega=i_E(Omega)=A dy-B dx. Since E(H)=0,
omega and dH are proportional over L=C(x,y). There is a unique h in L*
with

    omega=h dH.

Taking the exterior derivative and using d omega=c Omega gives

    dh wedge dH=c dx wedge dy.                         (1)

Contracting (1) with E gives the additional exact identity

    E(h)=c h.                                         (2)

Thus (h,H) is a rational constant-Jacobian pair. It is not a polynomial
Keller pair: h and H may both have poles, and no full-plane extension
has been asserted. This extraction uses rational integrability and
constant divergence jointly, unlike the known nonintegrable control G.

On the normalization C of a generic algebraic leaf, the time form is

    theta=(1/c) dh/h,       theta(E|_C)=1.              (3)

Here h is restricted to that leaf and is nonconstant by (2). Its smooth
projective completion Cbar and every omitted boundary point are retained.
If the generic H fiber has several components, apply the formulas to
each separately and retain their node-branch and boundary lists.

## 2. Every generic branch through an affine positive node contributes +1

At any zero, formal diagonalization suffices. All nonlinear homological
denominators are i*r+j*s-r and i*r+j*s-s for i+j>=2. None vanishes:
r cannot be a higher positive combination, and s=k*r would contradict
coprimality with r>1. The usual recursive formal coordinate change thus
gives

    E=r*u partial_u+s*v partial_v

in the COMPLETE local ring. Since div(E)=r+s also in the original area
form, its transformed area multiplier is an E-invariant formal unit.
A formal invariant power series has only its weight-zero constant term;
therefore that multiplier is constant.

A generic invariant curve branch through this zero is not either of the
two axes. On its formal normalization let t be a uniformizer. The induced
field has linear coefficient alpha and can be formally reparametrized
as alpha*t partial_t. If u and v have orders M,N>0, their eigen-equations
give alpha*M=r and alpha*N=s. In these reparametrized coordinates u and v
are constant multiples of t^M and t^N. Their complete branch field is
C((t)), so gcd(M,N)=1. Hence M=r,N=s and alpha=1.
Consequently, on EACH such branch,

    theta=dt/t,       Res(theta)=+1,       ord(h)=c.     (4)

The branch count is not silently set to one. Locally H can be a nontrivial
function of v^r/u^s, and one generic H value can yield several local cusp
branches. Write b_z for the number retained on the chosen complete generic
fiber, and N=sum_z b_z. Each b_z is positive; thus N>=|Z|. A assertion
that b_z=1 would require an additional primitive/local quotient adapter.

Away from Z the rational pencil is locally transverse to nonzero E.
After excluding its finite exceptional values, each affine point of the
generic leaf is smooth, h is finite and nonzero, and theta is regular
and nowhere zero. The exclusion is only for choosing a generic fiber;
it does not restrict the quantified polynomial field.

## 3. Exact complete boundary budget

Let I be ALL points of Cbar omitted from the affine leaf, excluding its
retained normalization points over Z. For p in I put n_p=ord_p(h).
If n_p!=0, then

    ord_p(theta)=-1,          Res_p(theta)=n_p/c.        (5)

If n_p=0, h has a finite nonzero value h_p. Write
h-h_p=t^e_p times a unit, e_p>=1. Then

    ord_p(theta)=e_p-1,       Res_p(theta)=0.            (6)

The complete residue theorem therefore says exactly

    c*N + sum_(p in I) n_p = 0.                        (7)

In particular there must be negative orders of h at infinity. Those
orders can compensate several positive node branches. The time-form
divisor also gives exactly

    sum_(p in I) ord_p(theta)=2*g(Cbar)-2+N.            (8)

Neither identity bounds |Z| by one. They retain every omitted point,
every branch through each affine zero, and the actual same h,H carrier.

At an n_p=0 boundary point theta is integrable to finite complex time.
If e_p=1, E extends nonvanishingly on the compact leaf but exits the
source leaf in finite time. If e_p>1, theta has a zero and E has a pole
of order e_p-1 there. Thus excluding only ramified finite-h boundary
points is insufficient for completeness: unramified finite-h exits
must also be excluded. At n_p!=0 the time form has a logarithmic pole,
so that boundary point cannot be reached in finite time along a local
flow trajectory.

A sufficient leafwise completeness bridge is that every omitted point
has n_p!=0. On the remaining punctured compact curve, (3) then makes h
an unramified covering of C*, and the flow h(t)=h(0)*exp(c*t) lifts for
all complex times. This bridge has NOT been proved from polynomiality
and the all-positive condition. In particular, replacing E by a
boundary-saturated foliation does not prove it for the time field E.

## 4. An exact leaf-divisor falsifier, not a plane-field counterexample

To expose the information deficit in (7)-(8) alone, take Cbar=P1_z and

    h=(z^2-1)^c,        theta=2*z*dz/(z^2-1).

It has two distinguished node slots z=1,-1, each with ord(h)=c and
residue +1. At infinity ord(h)=-2c and residue(theta)=-2. At z=0,
h is finite nonzero and theta has a simple zero. The complete divisor
has three simple poles and one simple zero, of degree -2, exactly as
(7)-(8) require for g=0,N=2. Mark z=0 as an omitted point; its induced
time field has a simple pole and finite-time escape. The local node
slots can each be parametrized so theta=dt/t.

This is ONLY an abstract time-form/divisor control. It does not construct
a global polynomial field on C^2 or the source embeddings of the cusp
branches; it cannot refute the all-positive polynomial-field conjecture.
It proves that the established leaf identities, even including their
local positive residues, do not alone supply its claimed zero bound.
The exact missing input is the polynomial-plane realization constraint
on the omitted finite-nonzero h points and the complete negative-order
boundary budget, not the scalar residue theorem.

## 5. Precise first bridge and surviving suffix

Established for the literal source: rational eigenfunction h, constant
Jacobian relation (1), logarithmic time form (3), positive residue and
order-c contribution for EVERY generic node branch, and the complete
boundary equations (7)-(8).

First unsupported bridge for completeness: full polynomial E and every
zero positive => no omitted generic-leaf point with h finite nonzero.
The displayed time-form equations allow both ramified and unramified
finite-h exits; a theorem using the global plane embedding must exclude
them. Existing Laurent controls fail the all-affine-zero hypothesis,
whereas the abstract control here makes no plane realization claim.

First unsupported bridge for the at-most-one route: the same global
plane data => a bound on the complete infinity orders in (7) strong
enough to force N<=1. That bound does not follow from positivity at the
retained nodes or the canonical divisor degree. No negative boundary
residue sign or local-finiteness premise has been smuggled in.

If the zero bound is proved, a generic-centered actual Keller E has
mu retained zeros and hence mu=1, after which the existing terminal
polynomial inverse consumer applies. If completeness alone is proved,
its further use for a zero bound still requires a separate stated
consumer. This packet does not equate completeness with local finiteness.
