# Independent audit of sheared cubic-cover secants

Reviewer: fresh Astra Low agent `audit_sheared_all_lines_low`, 2026-09-22.

VERDICT: PASS

REVIEWED SCOPE: For the displayed map from the polynomial source plane to
`P^2 W=v(v+4/27)`, every affine line in the displayed coordinates `(X,Y)`
contains a distinct full-output collision. The map is etale and symplectic,
and its pulled-back target one-form has the asserted polynomial primitive.
The proof was reconstructed from the frozen packet, without relying on the
older linked proofs or their reviews.

FIRST BAD BRIDGE: none.

## Frozen inputs

- Base: `abd26e9aa9fcd5307e6dcbdd0e12f73a166cf45c`.
- `proof.md` SHA-256: `5c503379b1a80583a345f7bcd145a4b7ade7c639baa780392b04bf2a684dbcfd`.
- `check_exact.py` SHA-256: `5e18bbfc104ee93f5901ad1ce56354a74b7bef0dccfdfe8af1ba38cfd28d4e45`.
- Candidate patch SHA-256: `a61d7508fc97e4b73d387272e01a1e95be572d4b3430403cbaa6c605b43468e1`.

All supplied digests matched; the stated base is the frozen candidate base, not a claim about the shared checkout's current HEAD.

## Evidence and reconstruction

1. The target is smooth: for `P!=0` its equation has nonzero W derivative;
   for `P=0`, v is 0 or -4/27 and its v derivative is nonzero. The displayed
   brackets give a nonvanishing source differential everywhere, including
   `P=0`. This proves local analytic injectivity. The regular extension of
   beta follows by differentiating the target equation. Differentiating H
   gives `-Y dX-dH=-2t ds-s dt`, so both the primitive and symplectic claim
   follow independently of the line argument.

2. The exceptional fibres are exhaustive. With `P=0`, either s=0 (forcing
   k=1 and W=4t/27), k=0 (forcing s nonzero, t=-1/s^2 and W=t/27), or k=2/3
   (forcing t=-1/(3s^2) and W=t/9). These give exactly the table. With
   `P!=0`, the roots 0 and 2/3 cannot be source sheets. The special cubic
   levels leave just k=1 and k=-1/3, respectively.

3. The residual quadratic is obtained by exact division of
   `h^3-h^2-(k^3-k^2)` by h-k. Its two sheets are generically distinct from
   each other and the original, since k is nonconstant on every listed
   line. Symmetric multiplication gives a rational function on the line.
   An identically zero product already yields a distinct collision at a
   generic finite parameter, outside the finite degeneracy set.

4. The proof does not assume that a zero of a cleared norm numerator is a
   collision. Instead, under absence of collisions, every finite limiting
   residual sheet has nonzero F. A finite sheet could not limit to the
   original point: both branches would then lie in one injectivity
   neighbourhood with identical outputs. For a nonfinite meromorphic
   sheet, bounded h and `s_h^2 t_h=h-1` force either a pole of s_h and a zero
   of t_h, or a pole of t_h and a zero of s_h. Thus X and Y have respective
   dominant terms s_h and s_h^2, or t_h^2 and t_h^4. Every specified F has a
   pole. The two Puiseux orders therefore sum to a nonpositive order; no
   finite zero of G is possible. This covers all exceptional fibres, not
   merely the generic cubic cover.

5. At k=2/3, implicit differentiation of the residual quadratic gives
   slopes -1 and 0 for its roots 2/3 and -1/3. As P has leading term 2s_0 q,
   their source limits are `(-s_0,t_0)` and
   `(2s_0 q,-1/(3s_0^2 q^2))`. The first is distinct. Its line equation is
   `2s_0(b-2t_0^2)` or `-2s_0`. If this is zero the theorem is proved
   directly; otherwise its order is zero. The other factor has pole order
   8e or 4e. Nonzero leading coefficients of k on the two line types give
   degree 10 or 5 for all parameters, including tangencies. Hence the
   finite pole lower bounds 80 and 20 hold without genericity assumptions.

6. The infinity expansions can be recovered directly by solving the
   quadratic to constant order: `h=xi k+(1-xi)/3+O(k^-1)`. In p(h), the
   linear coefficient becomes `-2xi^2 k`, giving
   `p(h)=xi^2 p(k)+O(1)`. Substitution yields the stated A and B. For a
   nonvertical line, `t/s^2=-z^-6+O(z^-7)` and X=z; the first correction to
   F is consequently `-2xi B z^-5`. For a vertical line,
   `t/s^2=z^-3+O(z^-5)`. Products use
   `(xi-1)(xi^2-1)=3` and `xi*xi^2=1`. They give exactly
   `3b^2 z^2`, `3c^2`, `(64/3)z^-10`, `3c^2`, and `(16/3)z^-6` in the five
   disjoint parameter cases. The remainder orders are strictly smaller
   than the retained terms, also for b=c=0. Cancellation cannot create an
   unlisted parameter case.

7. For a nonzero rational G with no finite zeros, its order at infinity
   equals the total finite pole order. The listed orders -2, 0, 10, 0, 6
   contradict the relevant lower bounds. This proves the universal line
   assertion.

The author checker was run with `sage -python .../check_exact.py` and
exited 0 with its PASS report. This is a reproduced author computation,
not an independently implemented computational oracle. The independent
evidence here is the preceding mathematical reconstruction, especially
the finite-limit and infinity arguments.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: The collision-relation coboundary follows
by pulling back the same regular target form to both factors. No added
condition is needed for this displayed source and target.

UNNECESSARY DEPENDENCIES: The older rational secant parametrization and
previous cubic-cover review are unnecessary for this proof. The exact
checker corroborates identities but is not needed for the divisor proof.

NON-CLAIMS: No actual polynomial plane target coordinates, plane Keller
counterexample, universal inverse identities, or unrestricted JC2 result
are established. Only the implication from a whole-source polynomial
coboundary to existence of an injective affine line is contradicted in
this smooth affine surface setting. No repository evidence is promoted.

REOPENING CONDITION: A change to the source map, shearing coordinates,
target, or decisive line/sheet argument requires a new scoped review.
