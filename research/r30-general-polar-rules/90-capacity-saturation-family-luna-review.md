# Luna Max review — capacity-saturation family

19 September 2026. **PASS WITH SCOPE.** This is an independent audit of the
capacity-saturation candidate and checker. It does not edit `PLAN.md`,
`docs/proof-graph.yaml`, or any authoritative status.

## Frozen packet

Reviewed base:

```text
4f6770b4f605224bf9ef6facf8b37e2a12c52e30
```

Input hashes:

```text
7ba2f865738d1fd73b507207e9291b84c7c503bd40d7efdf1ca061c6b9574910  capacity-saturation-family-20260919.md
b7b58a271a4345c3ac8ae3777b90c6d28a7d246915a66f77852f66a5d70233e1  check_capacity_saturation_family.py
```

The worktree has unrelated local edits/untracked research files; the two
review inputs above are the committed files at the frozen base.

## Replay

```text
python3 research/r30-general-polar-rules/check_capacity_saturation_family.py
PASS capacity saturation family controls; author review pending
```

The checker covers (n=1,2,3,5), (d=2), the source certificate, moving
chart, primary resultant, budget arithmetic, and direct opposite resultants
for (n=1,2,d=1). It is a finite control, not the universal proof.

## 1. Source identity, support, and smoothness

For

\[
 W=xy^{2n}-1,
 \qquad P_n=y^{2n+2}W^2+2dyW,
\]

the exact expansion is

\[
 P_n=x^2y^{6n+2}-2xy^{4n+2}+y^{2n+2}
       +2dxy^{2n+1}-2dy.
\]

Thus the rectangle is ([0,2]\times[0,6n+2]), the corner coefficient is
one, and the total degree is (D=6n+4). The five displayed monomials have
the claimed exponents; no hidden term changes either degree.

The smoothness argument is exact. At (y=0), (P_y=-2d). For (y\ne0),

\[
 x_c=y^{-2n}-dy^{-4n-1},
 \qquad P_n(x_c,y)=-d^2y^{-2n},
 \qquad P_y(x_c,y)=2nd^2y^{-2n-1}\ne0.
\]

The last equality follows by differentiating the critical value because
(P_x(x_c,y)=0). The stated polynomial certificate also checks directly:
with

\[
 K=(3n+1)xy^{4n+1}-(n+1)y^{2n+1}-nd,
 \qquad R=\frac{(P_y+2d)^2}{y^{2n+1}},
\]

the quotient (R) is a polynomial for (n\ge1), and

\[
 y^{4n+2}P_y-KP_x=2nd^2y^{2n+1}.
\]

Substitution into the displayed (A_{\rm Bez},B_{\rm Bez}) gives
(A_{\rm Bez}P_x+B_{\rm Bez}P_y=1). The only denominators are powers of
the nonzero (d) and positive integer (n). Hence the no-affine-critical-
point claim is valid for every (n\ge1,d\ne0), not merely the checker
slices.

## 2. Moving chart and Jacobian

The source-fraction-field identity

\[
 P_n=(xy^{3n+1}-y^{n+1}+dy^{-n})^2-d^2y^{-2n}
\]

is obtained by direct expansion. Under

\[
 y=t^{-1},
 \qquad x=t^{2n}-dt^{4n+1}+t^{3n+1}v,
\]

the bracket is exactly (v), so

\[
 P_n=v^2-d^2t^{2n},
 \qquad
 \det\frac{\partial(x,y)}{\partial(t,v)}=t^{3n-1}.
\]

This is a rational/formal chart, not a polynomial source automorphism. The
candidate correctly labels it as a moving-center slice and explicitly keeps
it separate from the canonical kernel of notes 64/70.

## 3. Primary polar order

Set (z=\sigma^{2n+1}). Exact homogenization gives

\[
 \Phi=(X-z+dz^2)^2-d^2z^4,
 \qquad F=2(X-z+dz^2).
\]

At the unique (F)-root, (Phi=-d^2z^4). Since
(\sigma\partial_\sigma z=(2n+1)z), direct differentiation gives

\[
 G\big|_{F=0}=2nd^2z^4=2nd^2\sigma^{8n+4}.
\]

Because (F) is linear in (X) with leading coefficient 2 and (G) has
(X)-degree 2,

\[
 \operatorname{Res}_X(F,G)=4G\big|_{F=0}
 =8nd^2\sigma^{8n+4}.
\]

At (sigma=0), the only common primary-chart root is (X=0), and the
leading coefficient of (F) is a unit. Therefore this resultant order is
the local primary intersection order (I_{\rm primary}=8n+4), as claimed.

## 4. Opposite order and capacity saturation

The explicit Bezout certificate makes the affine gradient intersection empty.
The top homogeneous gradient terms are (2XY^{6n+2}) and
((6n+2)X^2Y^{6n+1}); neither polar contains the line at infinity. Thus
there is no common projective component, and the only infinity points are
the two coordinate points. Ordinary projective Bezout applies.

With (M=2,N=6n+2,D=6n+4), substitution into the rectangular budget gives

\[
 B_{\rm extra}
 =(D-1)^2-I_{\rm primary}-N(N-1)
 =10n+3.
\]

This equals

\[
 (M-1)(N-1)+Mk+b
 =(N-1)+2(n+1)+2n
 =10n+3
\]

for (k=n+1,b=2n). Hence the P-only family genuinely attains the full
submersion capacity for every (n\ge1), assuming the stated rectangular
Bezout identity. The direct opposite-resultant controls at (n=1,2) agree
with the predicted excess orders (13,23); they are checks, not the reason
the all-(n) statement follows.

This is a valid refutation of an overbroad P-only strict-capacity claim. It
does not produce a Keller pair: the empty affine critical locus is a
submersion condition on (P_n), not a mate construction.

## 5. Mate obstruction and scope

For a polynomial mate (Q), its pullback through this rational chart lies in
(\mathbb C[[t,v]][1/t]), and the chain rule gives

\[
 J_{(t,v)}(P_n\circ\chi,Q\circ\chi)=\kappa t^{3n-1}.
\]

Here (B=v^2-d^2t^{2n}) has (r=2), (b=2n), nonzero leading parameter,
and (h=3n-1\ge0). The reviewed terminal resonance lemma therefore requires
(2n\mid(h+1)=3n), which is impossible for positive (n). The candidate's
independent weight-(2n) check gives the same obstruction: the only even-
character monomial that can produce the RHS also produces an uncancellable
(t^{n-1}v^2) term. Thus the no-polynomial-mate conclusion is valid at the
displayed local scope, subject to the already reviewed resonance lemma.

The family is not a Keller/source counterexample. It does not establish that
an arbitrary RNS source reaches this moving-center chart, the canonical
kernel of notes 64/70, or the displayed coefficient image. The candidate
correctly leaves those source bridges and the resonant sectors open.

## Verdict and first unsupported bridge

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: exact family expansion; rectangle/corner/degree claims;
  all-n smoothness and polynomial Bezout certificate; moving chart and
  Jacobian; primary resultant/order; projective properness and global budget;
  opposite-capacity saturation; and the local no-mate resonance application.
FIRST BAD BRIDGE: none inside the stated P-only family and its explicit
  local mate obstruction. The first unsupported implication is any promotion
  from this P-only moving-center family to an actual RNS/Keller source or to
  the canonical retained-prefix kernel/capacity theorem.
CONDITIONAL SUFFIX THAT SURVIVES: the family supplies all-degree smooth
  P-only controls with B_extra equal to the submersion value, while every
  member has the displayed local polynomial-mate obstruction.
UNNECESSARY DEPENDENCIES: direct opposite resultants are finite controls;
  the all-n capacity equality follows from projective Bezout plus the primary
  formula. The no-mate claim can use either the reviewed resonance lemma or
  the displayed homogeneous weight calculation.
NON-CLAIMS: no Keller pair, no JC2 counterexample, no arbitrary-source
  coverage, no strict capacity bound under the enlarged moving-prefix
  hypotheses, and no closure of resonant cases.
REOPENING CONDITION: prove a source-faithful bridge to this chart or derive
  additional full-Keller restrictions; separately resolve the resonant
  sectors if a mate obstruction is needed there.
```
