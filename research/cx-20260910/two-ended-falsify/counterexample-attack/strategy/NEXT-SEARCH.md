# Search supports before coefficients

This is a continuation packet within the authorized research lane, not a
replacement for PLAN.md. No new general JC2 degree bound or historical
novelty is claimed. The classical line theorem is attributed in
axis-residual.md; circuit and support derivations have independent review.

## A proved support lower bound in the fixed target form

Fix x+x^32 y^40 and permit additional monomials strictly inside its
rectangle, excluding the constant and x. A counterexample requires at least
three additional nonzero monomials. With exactly three they MUST be

    P=x+x^32 y^40+c x^r+d y^s+e x^u y,
    2<=r<=31,  2<=s<=39,  0<=u<=31,  c*d*e!=0.          (1)

Proof. The reviewed line gate requires a pure x term of degree at least
two and a pure y term of degree at least two. Without any term of y-degree
one, P_y(x,0) is identically zero and P_x(x,0) is nonconstant; a root of
the latter is a critical point. With exactly three additions, the last
term must therefore have y-degree one, giving (1).

All members of (1) pass both axis-gradient tests. On y=0, the gradient
entries are 1+cr*x^(r-1) and e*x^u (the second is e if u=0), with no
common root. On x=0, P_x=1 unless u=1, in which case it is 1+e*y;
the second derivative at its possible nonzero root is d*s*y^(s-1),
which is nonzero. If u=0, P_x=1 still settles the test.

The family also avoids the degree-at-most-one restriction of P on every
affine line: on a direction with both coordinates nonzero the top term
has degree 72; on a translated horizontal or vertical line the degree
is respectively 32 or 40 unless that line is the corresponding axis,
where the degrees are r and s. All are at least two.

These are necessary eligibility conditions only. A gradient zero in the
torus, a stronger injectivity test involving Q, or the full Jacobian
equations can still eliminate the candidate.

## A new immutable finite domain

With c,d,e independently in {-1,1}, (1) contains

    30*38*32*8=291,840

cases. Use domain ID `target-minimal-three-v1`, with order r, then s,
then u, then lexicographic signs. Its zero-based ID is

    8 * (32 * (38*(r-2)+(s-2)) + u) + sign_index.

The first 256 IDs, r=s=2, were run in 7.336 seconds. All have exact
exclusion certificates for Q in [0,48]x[0,60], independently replayed
with 765,184 monomial identities. There were no survivors or timeouts.
This covers ONLY that pilot, not all coefficients or the whole domain.
Coverage and hashes are indexed in ../coverage. Future batches start
after ID 255, unless a new theorem excludes more.

## Pruning order

1. Apply exact support and line gates before assigning a case to a worker.
2. Test the two axis gradient ideals; exploit univariate gcd calculations.
3. Test torus gradient compatibility before solving for Q. For FOUR-term
   inputs, circuit-bound.md gives a primitive integer relation and, in
   the nonconstant case, at most two exceptional coefficient invariants.
   That theorem must not be silently applied to the FIVE-term family (1).
4. Only surviving cases reach the exact linear mate system. Every rejection
   must return a dual certificate and every survivor an actual Q.
5. Differentiate a surviving pair in C[x,y], then test noninvertibility.
   A solvable mate system by itself is not a counterexample.

The next useful optimization is a safe torus-gradient test for (1), or
a coefficient relation forced by the original full equations. Enlarging
a +/-1 alphabet without such a filter is not a demonstrated improvement.

## Bounds that are, and are not, obtained

The support bound applies to this fixed presentation. The circuit bound
limits exceptional values of a coefficient invariant, not the number of
coefficient pairs and not a JC2 degree. The coverage ledger records finite
and mathematical exclusions with different statuses. No count of tested
cases is evidence that a genuine counterexample exists nearby.
