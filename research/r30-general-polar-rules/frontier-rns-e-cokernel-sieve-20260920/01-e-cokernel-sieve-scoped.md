# RNS Hamiltonian image sieve (scoped)

20 September 2026. **AUTHOR-DERIVATION; INDEPENDENT REVIEW OF CORE ONLY.**

The note records a useful necessary condition for the reviewed proper-power
RNS residual equation. It is not an RNS exclusion, a legal descent, or a JC2
proof. Review found two repairs to the original fanout derivation: assume
`gcd(u,v)=1` (or replace the kernel statement as below), and formulate the
resonant condition for `1-J(U,V)`, not for `J(U,V)` itself.

## Hypotheses and exact identity

Let

\[
B=\mathbf C[x,y],\quad H=x^u y^v,\quad u,v\ge1,\quad \gcd(u,v)=1,
\]
\[
P=\alpha H^r+U,\qquad Q=\beta H^s+V,
\]
where `r,s>1`, `(r,s)=1`, `\alpha,\beta\ne0`, and `U,V\in B` satisfy the
reviewed literal RNS rectangles. Put `M=min(r,s)` and

\[
W=\alpha r H^{r-M}V-\beta s H^{s-M}U,
\qquad e=J(H,-).
\]

Then `e(H)=0`, and direct expansion gives

\[
J(P,Q)=J(U,V)+H^{M-1}e(W).
\tag{1}
\]

Thus a Keller pair satisfies

\[
1-J(U,V)=H^{M-1}e(W)=e(H^{M-1}W)\in e(B).
\tag{2}
\]

The identity and the inclusion are valid in the polynomial source; no trace,
completion, localization, or nonzero trace-dual is assumed.

## Coefficient cokernel

For a monomial `x^A y^B`,

\[
e(x^Ay^B)=(uB-vA)x^{A+u-1}y^{B+v-1}.
\tag{3}
\]

Consequently, if `D=1-J(U,V)`, every coefficient of `D` at `x^a y^b`
vanishes when either `a<u-1` or `b<v-1`; and, whenever

\[
A=a-u+1\ge0,\qquad B=b-v+1\ge0,\qquad uB=vA,
\]

the coefficient of `D` at `x^a y^b` also vanishes. The resonant constant
case is included for `D` (it says `[1]J(U,V)=1`), not for `J(U,V)` with a
zero right side. This is the full monomial cokernel test for (2).

If `gcd(u,v)=d>1`, the kernel of `e` is
`C[x^{u/d}y^{v/d}]`; the sieve (3) remains valid without changing the
coefficient statement.

For `r>s`, solving for `U` gives the exact coupled relation

\[
\beta s=\alpha r(r-s)H^{r-s-1}V e(V)-J(W,V)
       +\beta sH^{s-1}e(W).
\tag{4}
\]

This is obtained by multiplying the substituted equation for `J(U,V)` by
`\beta s`; there is no hidden denominator. The `s>r` case is its coordinate
swap/sign relabeling.

Equation (4) is an algebraic recurrence, not a descent theorem.

## Controls and failure boundary

- For the triangular automorphism `P=x,Q=y`, with `H=xy`, the corrected
  sieve and (1) hold exactly, so the sieve cannot by itself exclude degree one.
- Localized Keller controls do not satisfy the RNS polynomial rectangle
  hypotheses and cannot be used to negate (2).
- Cyclic/cusp germs and the translated full-support RNS controls are only
  coefficient tests; a surviving nonzero `D\in e(B)` remains compatible with
  every finite truncation of the sieve.
- The reviewed proper-power residual audit independently confirms the
  centralizer-peeling and terminal-weight package, but it also shows that
  `J(U_0,V_0)=0` need not put `U_0,V_0` in `C[H]`.

## First unsupported implication

\[
\boxed{
\text{the exact sieve (2)--(3) forces a legal centralizer peel or a
polynomial Jacobian mate.}
}
\]

No argument establishes this. The candidate peel requires
`J(\Delta,Q)=0`, and the expansion only factors an `e(V)` term; it does not
force that bridge. The sieve is therefore a reusable obstruction/filter, not
RNS closure.

## Finite verification

1. Recheck (1)--(4) symbolically for both orderings `r>s` and `s>r`.
2. Test the corrected resonant constant on the automorphism replay.
3. Apply the coefficient functionals to the translated full-support control.
4. Separate primitive and nonprimitive `(u,v)` in any later centralizer use.

**Nonclaims:** no unrestricted trace regularity, no generator-graph
termination, no source-to-normalizer adapter, and no JC2 conclusion.
