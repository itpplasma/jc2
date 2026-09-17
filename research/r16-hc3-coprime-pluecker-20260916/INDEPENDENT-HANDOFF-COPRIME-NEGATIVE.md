# Cross-lane closure of the negative-(4,5) residual

2026-09-16. Additive handoff; existing HC3 equations and certificates are preserved.

## Decisive imported theorem: INDEPENDENT-PASS

R16-X3 `research/r16-x3-minimal-poisson-20260916/01-negative-end-obstruction.md`
at 25d2004943666a0119e1b07016f20d12f9845b46 proves that any actual B_2 pair
with nonzero constant bracket and negative depths a,b has gcd(a,b)>1.
This run independently reconstructed its formal coefficient and reciprocal-
polynomial contradiction. R16-U4 independently gives the same theorem and
prime-depth descent in note 01 at 1ebfd33a349ff72424da97fc1e1c649aa0a4978b.
The X3 independent derivation/replay is at afd41f02a629375e468125df7761e73b6d20ce49,
under research/general-pq-carry-20260911/r16/x3-minimal-poisson-counterexample/independent-bottom23.

## Consequence for HC3: INDEPENDENT-PASS

The system in HC3 02-residual-and-certificate.md at
03de20aa45f0318fdb711f45db23f8377d23c103 has ACTUAL bottom depths (4,5):
H and c5 are required nonzero, so its coefficients H^4 and c5 H^5 do not
vanish. Since gcd(4,5)=1, NO polynomial-coefficient solution exists,
regardless of the degrees of R,A,C,D1,D2,D3,H or the positive support.
The six-row residual is therefore globally inconsistent in its full
stated polynomial coefficient class, not merely in the bounded box.

The mechanism is exact. Its putative full pair gives, in the formal
parameter Z=F^(1/4), a rational coefficient a_-3(w) with

    a_-3'=-1/(4H).

Regularity forces H(0)=H(1)=0. A reciprocal polynomial with two distinct
roots has no rational primitive: simple roots give residues; when every
root is multiple, the required zero order of a primitive at infinity
exceeds its total finite pole degree. This is an unbounded algebraic
obstruction, not a numerical no-solution report or a constant quadratic
Pluecker separator.

## Status of existing HC3 work

The lower-row identities and the bounded -48 coefficient certificate retain
their EXACT-COMPUTATION label. They are not invalidated as calculations.
Reopening the (4,5) residual as a live construction class is now DUPLICATE:
a stronger cross-lane theorem already excludes all of it.

The first not-yet-excluded negative depths after legal divisible-depth
cancellation are (4,6). These are NOT obtained by dividing weights by a
gcd, and negative-end target changes need not preserve positive tops (2,3).
For fixed top (2,3), preserve the complete top prefix and consult X3 note 02:
at bottom (4,6), the smallest allowed common-root degree is six, with
h=c*w*(w-1)*(2*w-1)^4 and further forced divisibilities. That data is not
a pair and higher root degrees remain unexcluded.

No unrestricted JC2 proof, universal positive Jung theorem, terminal
counterexample or full repository gate is asserted.

OPEN
