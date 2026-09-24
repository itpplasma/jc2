# Trace-dual extension of the paired marked outputs

**Disposition: NARROWED / full-module no-go.** The actual finite-normalizer
relative dualizing module has no obstruction to extending the two marked
polynomial outputs simultaneously across omitted points: each is already a
section of the same full module by the trace pairing. This does not identify
those sections with the dualizing modules of individual normalized primes, or
bound their conductor and infinity corrections. No source exclusion follows.

## Carrier and exact paired outputs

Use, separately, the same hypothetical Keller pair F=(P,Q) and actual finite
normalizer Y=Spec(A) in the reviewed m=7 and m=9 carriers. Let R=C[P,Q],
K=Frac(R), and L=Frac(A)=C(x,y). The reviewed finite-flat result establishes
that A is finite projective over the regular ring R, and that the full relative
dualizing module is

    omega(A/R) = Hom_R(A,R).

All actual primes and components of each marked fiber remain in
A tensor_R R/(f3); no prime is replaced by a formal slot.

For an actual prime B over Gamma_3, the paired restrictions are
h_i = (g_i composed with pi)|_{B-tilde}. In the m=7 source frame,

    g_1 - g_0 = c(X - x_*),
    h_1 - h_0 = c(p - x_*)

on every same-source normalization. In m=9, g_1=H+kappa and g_0=H, with
kappa nonzero, so h_1-h_0=kappa on every actual B-tilde. Thus both members
of each pair are pullbacks of elements of the same R, not independently
chosen sections.

## Trace gives a simultaneous full-module extension

Since L/K is finite separable, its field trace pairing is nondegenerate.
For a in A, define

    lambda_a: A -> R,    b |-> Tr_{L/K}(a b).

This is well-defined: a b is integral over R, its trace is integral over R
and lies in K, and R is integrally closed. Therefore

    A -> Hom_R(A,R),    a |-> lambda_a

is an injective A-linear map. It remains valid at non-Gorenstein points; it
does not require the dualizing module to be invertible.

Each g_i(P,Q) lies in R, hence in A. Therefore lambda_g0 and lambda_g1 are
simultaneous global sections on the same actual finite normalizer, including
its omitted locus. They preserve the exact pair relation: in m=7,
lambda_g1-lambda_g0=c lambda_(P-x_*); in m=9,
lambda_g1-lambda_g0=kappa lambda_1. On the retained etale source locus, trace
duality is perfect and lambda_1 is a common frame, so these sections restrict
to the two marked outputs in one frame. Finite projectivity gives the
reviewed arbitrary-base-change identity, so the sections also restrict to
each whole marked fiber with its nilpotents and all actual components.

This is a source-level no-go for an obstruction that lives solely in the
full module Hom_R(A,R): the proposed pair has explicit extensions there. It
says nothing about whether the restrictions of those sections equal a chosen
generator or a chosen section of a particular normalized-branch dualizing
line.

## Marked-point check and local lifting criterion

In the reviewed m=9 adapter, each marked point p_i lies on
M_i contained in Y minus X, while the unique prime B_i over Gamma_3 through
it is retained and has local residue index three. Thus p_i is not an actual
point of the original affine source X, even though the generic point of B_i
is retained. The local chart gives order_{M_i}(g_i composed with pi)=3; the
companion output is a unit at p_i because the two polynomials differ by
nonzero kappa.

The normalized residue map on B_i has local form z=t^3 up to a unit. Its
curve codifferent is generated, up to a unit, by t^(-2). The two output
functions have orders three and zero at b_i, so both lie in this curve
codifferent; trace gives their local dualizing-module extensions. This is a
curve-level local calculation, not an identification with the restriction
of the surface module at all points. In the smooth surface chart, the surface
different has coefficient two along M_i, and adjunction restricted to B_i
contributes 2[p_i], the exact curve different at the marked index-three
point. For the separate fiber Gamma_i, the generic component correction
cancels as (epsilon_{M_i}-1)+1-epsilon_{M_i}=2+1-3=0. These checks rule out a
generic or marked-point dualizing obstruction in the reviewed m=9 adapter.
They do not compute the normalized-branch comparison at every other closed
point.

For comparison, if two restrictions were independently specified at an
actual common point p in X, put I_i for the two pullback-curve ideals in
O_{X,p} and L_p for the relative dualizing line. Their pair lifts to one
local section exactly when their images agree in L_p/(I_0+I_1)L_p. This is
the equalizer sequence for restrictions modulo I_0 and I_1; at tangency,
compatibility is on the full intersection scheme, not just the reduced
point. Etaleness of F at p supplies a frame but does not compare unrelated
prescribed germs. In the present task the two outputs are the same global
R-polynomials, so their trace lifts supply compatibility. The m=9 marked
p_i are outside X, so this etale local test cannot be applied there. The
m=7 evidence records the actual first-exceptional primes M_i and paired
restrictions but supplies no common marked germ in one affine local ring.

## First gap and exact boundary

The closest reviewed control proves base change only for the whole possibly
nonreduced fiber and gives component adjunction/conductor formulae only on
the Gorenstein-Cartier locus. It leaves open the map from the restricted
surface module to each normalized-prime dualizing module at non-Gorenstein or
non-Cartier closed points, the conductor orders, and compactified infinity
terms. The trace sections therefore yield no new value or bound for delta_B,
mu, the complete T_{i,B} ledgers, or the signed residue/contact sums. They do
not synthesize a common geometric source between the m=7 and m=9 carriers.

**First missing bridge:** compute, in each unchanged carrier and for every
actual B over Gamma_3, the comparison of omega(A/R) tensor_R R/(f3) with the
dualizing module on the normalization of B, retaining every component,
conductor term, omitted closed point, and infinity correction. Apply it to
lambda_g0 and lambda_g1. Only a bounded source term beyond the existing
complete contact ledger would help NORMALIZER_DIVISOR_BRIDGE.

**Consumer:** NORMALIZER_DIVISOR_BRIDGE, as a no-go for the proposed full-module
obstruction and a precise boundary for any branch-level duality route.

**Sharpness:** the full-module subclaim sharpens from L2 (unknown obstruction)
to L3 (explicit simultaneous trace lifts; branch-normalization comparison
still open). The consumer remains open at L2; no parent node is promoted.

**Next test:** on each actual m=7 and m=9 prime over Gamma_3, compute the
source-specific normalized-branch map and its conductor/infinity correction
on the two trace sections. Keep the full prime/component list and report
whether the correction contributes a new bounded signed term; do not infer it
from the degree-three local model alone.

**Nonclaims:** no componentwise base-change formula beyond its reviewed good
locus; no Gorenstein or lci claim for all of Y; no source exclusion, row-8c
closure, or JC2 conclusion.
