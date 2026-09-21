# FINAL dependency-closure addendum: balanced trigonal source composition

Date: 2026-09-21.  This is a new final review file; the earlier
`luna-review-balanced-trigonal-source-composition.md` is left unchanged
(SHA-256 `e4e8df07d38ecdaf197cbe7f6613c0f344e17e9bbab1d0caf0e5d8b2cac3eeed`).

## Frozen dependencies and closure

The composition candidate remains frozen at SHA-256
`952c3fc5eb5afd945b7a599f533d9d313327c05af90f79ece488bc78fbd2041e`.
Its normal-form input is frozen at
`4ca6e5c25f3a243cb3bca9bfe6e9400cd346ccf208354a2817e75ebd8bf39fc8`, with
independent review
`luna-review-balanced-trigonal-normal-form.md`, SHA-256
`b3921e2f6f3aee12ca7254872c37f736518718c7baee3701f8839496b0dc1853`.
Its iterated-cubic node input is frozen at
`431ee9863a9e571b23f23ef9ad768a9d8a627f8e2e6dd5a3bf13bfdd8f9cedb3`, with
independent review
`luna-review-iterated-cubic-node-theorem.md`, SHA-256
`1c3e641ab6f43081814371c25e75e901697be746df8a3b7e2093a09e23f71fa0`.

I independently checked that both review files hash against the exact
candidate hashes pinned by the composition. Both reviews are PASS in their
stated target-curve scopes. The corridor review remains frozen at
`e20f0bb4348e7032461a99ef4037266d7d6899a17a415ee0adbd43c08c9d7af8`, and the
actual-source C201/C202/C31/C126 prerequisites are the already reviewed
interfaces imported by that corridor review.

The normal-form review received a transcription-only correction: its
integrality sentence now uses the monic polynomial obtained by dividing
`p_0(X)-p_0(t)` by the leading coefficient of `p_0`, instead of the malformed
shorthand `X^3-p_0(t)`.  The candidate hash and all mathematical conclusions
are unchanged; no new mathematical review was required.

**FINAL VERDICT: PASS, unconditional within the exact complete-family scope
and the packet's explicit generic-degree condition `mu>1`.** The prior
conditional status is discharged; no composition bridge remains pending.

## What the normal-form review now certifies

For every `k>=1`, a polynomially parametrized irreducible curve of degrees
`(3,3k+1)` with two distinct finite unibranch analytic `A_(2k)` points is
carried, by affine normalization-parameter changes and a lawful polynomial
triangular target automorphism, to

    p=t^3/3-t^2/2,   q=F_k,
    F_0=t,           F_(j+1)'=p'F_j.

The review explicitly checks polynomiality of the repeated `D=f'/p'`
division, the exact triangular inverse, and the integral-difference signs.
It therefore certifies both the complex-to-real target transport and the
absence of a middle-branch collision on the real normalization interval
`(0,1)`, including no extra endpoint normalization preimage.

The target automorphism is postcomposition only.  It preserves the original
affine source, generic degree, properness/nonproperness, finite normalization,
and retained sheet object.  Thus the complete nonproper divisor is transported
by equality, not replaced by a selected component or an abstract target.

## What the ODE review now certifies

For the same exact `F_k`, the iterated-cubic review independently verifies:

* the two endpoint germs are exactly unibranch `A_(2k)` points;
* every other finite collision is an ordinary transverse node;
* no triple collision occurs;
* neither endpoint image has an additional normalization branch; and
* the finite node count is exactly `N=k`.

The projective infinity delta calculation is included in that review, so the
node count does not silently omit or double-count infinity.  In particular,
the corridor input receives all of its hypotheses: nodes are derived, not
assumed in the original balanced cusp stratum.

## Closed composition and source Euler cancellation

The reviewed corridor packet supplies one actual frame

    K_0=<D,B>,  K_1=<B,C>,  <K_0,K_1>=pi_1(C^2 minus C),

and one actual retained test `R_B` transported along the same smooth
normalization interval `(0,1)`.  Its outer-node half-detours are justified by
the actual local relation `DC=CD`, not by a bare monodromy-identity claim.

Let `N` be the (finite) node count and `d=|R_B|`.  Since the normalization is
`A1`, the two unibranch endpoints contribute one removed normalization point
each, and each node contributes two.  Hence

    chi(C_reg)=-1-2N,
    chi(C)=1-N,
    chi(C^2 minus C)=N.

For a complete divisor, the actual-source C31 identity and C126 node formula
are

    1=N*mu-(1+2N)d+n_0+n_1+sum_j n_node,j,
    n_node,j=2d-mu.

All `N` terms cancel, giving `1=n_0+n_1-d`.  Since the endpoint groups
jointly generate the global complement group, transitivity of the nontrivial
degree-`mu>1` complement action gives disjoint fixed subsets inside the same
`R_B`, hence `n_0+n_1<=d`, a contradiction.

This cancellation is uniform in `k`; the exact value `N=k` is not needed by
the terminal contradiction.

## Exact scope and non-claims

The closed theorem excludes an actual Keller map whose **complete reduced
nonproper support is one irreducible affine curve** with a polynomial
parametrization of degrees `(3,3k+1)`, `k>=1`, and two distinct finite
unibranch `A_(2k)` singularities, at generic degree `mu>1`.

It does not cover additional nonproper components, reducible divisors,
asymmetric cusp orders, cusp points at infinity, arbitrary complex corridors
without the certified real target transport, or unrestricted JC2.  The
actual-source interface remains an imported reviewed theorem, not reproved in
this addendum.  No repository or Git state was edited.

**REOPENING CONDITION:** reopen only if one pinned prerequisite changes hash
or scope, if target transport ceases to be a polynomial automorphism carrying
the complete divisor by equality, or if the consumer drops the explicit
complete-divisor and `mu>1` hypotheses.
