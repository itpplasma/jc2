# BD-4 independent review

19 September 2026. **PASS WITH SCOPE.** Luna independently reviewed the
frozen BD-4 finite boundary-profile packet against packet 08 and the reviewed
BD-3 screen 152. The review is not a classification of boundary profiles and
does not supply the missing source adapter.

## Frozen inputs

The author receipt was produced at base `b3a6732627e67bd0102d856863f30ca7b56df313`.
At review time the repository was `15a44ffeafc34793bec6b034eb6fe3ecab99ff94`;
the packet files were unchanged. The reviewed hashes are:

```text
note:    72a1d3a8ebe89695f37ea74a050c4db75a5bacef64156efedd92b793fb253cee
checker: 5e8dfd6a16069beb8923d07b5bb22896c1a96c2703688d6f8605d47d485d7c40
receipt: a0dbb9211c2786ec87cd2785470cfa7a6d95150b061ac4bf10c0a4619b952edd
```

The receipt hash above is copied from the author handoff; the checker was
rerun from the working tree and returned
`PASS_EXACT_BD4_FINITE_BOUNDARY_PROFILE_SCREEN_WITH_SCOPE`.

## Checks

The review independently verifies the numerical consequences of the frozen
contract

```text
N = 3 + C,       C = deg gcd(A',B'),
min(deg A,deg B) >= N-1,
max(deg A,deg B) >= N+1.
```

* `deg A=3` forces `C=1`, `N=4`, and `deg B>=5`.
* `deg A=4` allows only `C=1` or `C=2`; the required lower bounds on `deg B`
  are respectively `5` and `6`.
* The five displayed resultants have one irreducible nonconstant factor with
  exponent one, so the listed parametrizations are generically birational.
* The equal-degree controls admit the displayed legal leading-degree target
  shears and then fall below the minimum-degree bound.
* The profiles `(3,5)`, `(4,5)`, and `(4,6)` with `C=(1,1,2)` pass the tested
  necessary screens and admit no leading-degree triangular shear.
* The monomial controls `m=2,3,4` reproduce the stated cusp contradictions.

No algebraic error was found in the finite screen. The three surviving
profiles are only necessary-profile survivors; they are not finite Keller
normalizers and do not construct maps from `Y_a`.

## First unsupported bridge and status

The first unsupported implication is unchanged:

```text
arbitrary JC2 source
    -> finite Y_a normalizer satisfying packet-08/SG06 hypotheses.
```

Even after granting that contract, a new source/surface restriction would be
needed to eliminate all degree-at-least-three non-monomial profiles. Therefore
this result remains `EXACT-COMPUTATION-SCOPED`, with the graph status
`EXACT-COMPUTATION-SCOPED`; it must not be promoted to a universal boundary
classification, a finite Keller reconstruction, or a JC2 conclusion.

No repair was required. The review made no source or dashboard edits.
