# R11-19: ONE variable in the pencil closes JC2, and the Keller condition is exactly a linear system of submersions

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does not prove JC2; it reduces it to a single classical question.

Inputs: `18` sections 2d, 2e of this lane. The Abhyankar-Moh-Suzuki theorem is
used ONLY in Corollary 2.3 and is flagged there as a quoted external input.

## 1. The Keller condition is a linear system of submersions

**Theorem 1.1.** For `P,Q in C[x,y]` the following are equivalent:
1. `J(P,Q) in C^*` (Keller);
2. every nonzero linear combination `alpha P + beta Q` has nowhere-vanishing
   gradient, i.e. is a polynomial SUBMERSION `C^2 -> C`;
3. the Jacobian matrix of `(P,Q)` is invertible at every point of `C^2`.

*Proof.* `grad(alpha P+beta Q)=0` at a point says the Jacobian matrix there kills
the nonzero vector `(alpha,beta)`, i.e. its determinant `J(P,Q)` vanishes there.
So 2 and 3 both say `J(P,Q)` is nowhere zero on `C^2`; a polynomial with no zero
on `C^2` is a unit, hence a nonzero constant, which is 1. Conversely 1 gives 3. QED

So a Keller pair is exactly a two-dimensional space of polynomials every nonzero
member of which is a submersion, and (adding constants) a `P^1`-family of
submersions `f_c := Q - cP`, `c in P^1`, with `f_infinity = P`, all of whose
fibres, for every `c` and every value, are smooth affine curves (`18` 2e.1).

## 2. One variable suffices

Call `u in C[x,y]` a **variable** if there is `v` with `C[u,v]=C[x,y]`.

**Theorem 2.1.** If some member of the pencil is a variable, i.e. if `P` is a
variable or `Q-cP` is a variable for some `c in C`, then `(P,Q)` is a polynomial
automorphism and all four inverse identities hold.

*Proof.* Say `u := Q - c_1 P` is a variable, with partner `v`, so `(u,v)` is a
coordinate system and `J_{x,y}(u,v) =: c in C^*`. Read `P,Q` in the coordinates
`(u,v)`. The chain rule gives
`J_{u,v}(P,Q) = J_{x,y}(P,Q)/J_{x,y}(u,v) = kappa/c in C^*`. Since
`Q = u + c_1 P`,
```
J_{u,v}(P,Q) = J_{u,v}(P, u + c_1 P) = J_{u,v}(P,u) = P_u u_v - P_v u_u = -P_v,
```
so `P_v = -kappa/c =: a in C^*` and therefore `P = a v + phi(u)` for some
`phi in C[u]`. Hence `(u,P) = (u, a v + phi(u))` is a triangular automorphism of
`C^2` in the coordinates `(u,v)`. Finally `(P,Q) = (P, u + c_1 P)` is the image
of `(u,P)` under the linear map with matrix `[[0,1],[1,c_1]]`, of determinant
`-1`, so `(P,Q)` is an automorphism. The case where `P` itself is the variable is
the same argument with the roles of `P` and `Q` exchanged. QED

**Corollary 2.2.** `JC2` holds for a given pair iff SOME member of its pencil is
a variable. Equivalently, a counterexample would be a `P^1`-family of
submersions, no member of which is a variable.

**Corollary 2.3 (quoting Abhyankar-Moh-Suzuki).** Assume the AMS theorem in the
form: *a smooth affine plane curve isomorphic to `A^1` is a coordinate line, so
its reduced equation is a variable* (characteristic zero; QUOTED, not proved
here). Then
```
JC2 (for a given pair)  <=>  some member C_c = {Q - cP = 0} of the pencil is
                             isomorphic to A^1.                          (1)
```
*Proof.* `C_c` is smooth by `18` Lemma 2d.1, and `Q-cP` is reduced because a
multiple factor would make the gradient vanish along it, contradicting
Theorem 1.1; it is irreducible because `C_c ~= A^1` is. So AMS applies and
`Q-cP` is a variable; Theorem 2.1 finishes. Conversely an automorphism has
`C_c ~= A^1` for every `c`. QED

**Corollary 2.4 (numerical form).** With `18` (12), for a counterexample every
member of the pencil has `2g + r >= 2` where `g` is its genus and `r` its number
of places at infinity, i.e. **no member is rational with a single place at
infinity**; and the escape weight is `Sigma = mu + 2g + r - 2 >= mu`.

## 3. What this changes

Before this file, the lane's terminal statements were about divisors at
infinity, escape weights and charts. Theorem 2.1 and Corollary 2.3 replace all of
them by a single classical question about ONE curve:

> is some member of the pencil `{Q - cP}` isomorphic to the affine line?

and Theorem 1.1 says the ambient object is a linear system of submersions. This
is the form in which the Abhyankar-Moh-Suzuki circle of ideas, the theory of
curves with one place at infinity, and the literature on polynomials without
critical points all apply directly.

**It does not prove JC2.** Corollary 2.4 shows precisely what a counterexample
must look like, and nothing here excludes it.

## First gap

Exclude a `P^1`-family of polynomial submersions of `C^2`, sharing a base locus,
no member of which is isomorphic to `A^1`. Equivalently, prove `2g+r<=1` for
some member, equivalently `Sigma=0`.

## Controls

- `P=x, Q=y`: `C_c = {y=cx}` is a line, `~= A^1`, and the pair is an
  automorphism, as Theorem 2.1 requires.
- `P=x, Q=y+x^2`: `C_c={y=cx-x^2} ~= A^1`; automorphism.
- `P=x+y^3, Q=y`: `C_c = {y = c(x+y^3)}`, the graph of `x=(y-cy^3)/c`, `~= A^1`;
  automorphism.
- A non-Keller pair fails Theorem 1.1(2): for `(x,xy)`, `grad(0*P+1*Q)=(y,x)`
  vanishes at the origin, so `Q` is not a submersion.
- Theorem 2.1 must NOT be read as "some member has a smooth `A^1` fibre over
  some value"; it is about the member of the PENCIL, i.e. the fibre over `0`
  of `Q-cP`, which is where the base locus `Z` sits.

## Checker

`check_r11_one_variable.py`: verifies Theorem 1.1 on fixtures and controls;
verifies the chain-rule computation `J_{u,v}(P,Q) = -P_v` of Theorem 2.1
symbolically; verifies the reconstruction `P = a v + phi(u)` and that
`(P,Q)` is then an automorphism, on explicit examples where `u=Q-cP` is a
variable; and verifies the four inverse identities for the automorphism
controls.
