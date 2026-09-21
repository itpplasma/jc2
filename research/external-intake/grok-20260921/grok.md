# Revision at 8b4e104b: the (3,4) chart is closed, and the three live mechanisms

Independent note. JC2 remains open. Nothing here promotes a graph node.
The previous version of this file treated chart integrality as a fresh
programme and aimed a smooth \(\mathbb P^1\) section argument at the \(I=2\)
face. Both moves are corrected below. The part that unblocks a named open
residual is Theorem 34.

Base used for the correction: `8b4e104b`. The two commits since the previous
snapshot are `ee44446a` (rank-zero and coupled-word wave) and `94ea68ba`
(CI-03 falsified, CI-04 Theorem E, mate cokernel). No proof-graph node turned
green. The architectural compression in the final-assembly addendum is real
and is adopted here.

---

## 1. What is already proved, and must not be re-derived

Reviewed, at the scopes in
`research/route-A-20260921/CI-37e70a97-astra/`:

- **CI / RL.** If \(J(A,B)\in\mathbb C[u]\setminus\{0\}\) and either
  \(\deg_c\le 2\) or the exact affine-deformation identity (AD) holds, then
  \(u\) is integral over \(\mathbb C[A,B]\). For the W16 substitution
  \(x=u^{-q}\), \(y=u^n(c-\beta(u^{-1}))\), integrality of \(u\) puts
  \(u^q=1/x\) in the fraction field of a normal ring isomorphic to
  \(\mathbb C[x,y]\), hence in that ring. Impossible.
- **WH.** The same integrality holds when \(A\) and \(B\) are exactly weighted
  homogeneous for one common pair of weights and the Jacobian is a monomial
  in \(u\).
- **Divisibility descent.** If one positive \(c\)-degree divides the other,
  a polynomial target shear strictly lowers that degree and preserves the
  Jacobian. The process terminates. It does not claim a shear exists at every
  surviving pair.

Packet 03 states the residual exactly: after these moves one can still face
\[
d,N\ge 3,\qquad d\nmid N,\qquad N\nmid d,
\]
with leading coefficients \(a=\alpha h^{d/g}\), \(b=\beta h^{N/g}\), and no
reason for the full polynomials to be powers, affine deformations, or
weighted homogeneous. The smallest such bidegree is \((3,4)\).

Also already in force, and used as constraints rather than targets:

- Smooth one-prime coprime R1 of rank one at every finite point of the
  missing prime is excluded (H1--H3). A survivor in that sector has a
  rank-zero point.
- CI-03's tangent Keller pencil reproduces the known Euler identity. Retired.
  Pole order equals escaping-cycle length minus one. That dictionary stays.
- CI-04 Theorem E is author-level, review not finished. Used below only as a
  conditional localization: if it stands, atypical infinity of \(P\) sits in
  the \(Q\)-bounded region, and no \(P\)-only ledger proves the target
  (Proposition D, the family \(P_{b,m}=x+x^{1+bm}y^b\)).
- The \(\mu=7\) counterpassport survives ledger, commutators, transitivity,
  and both signed-incidence tests, and it survives a paired affine
  intersection matrix. The next datum has to be a based complement word on
  the same carrier. A free intersection matrix is not that datum.

The addendum's identification is the right one to keep. Special infinity and
Route A ask for a polynomial solution of one fibre equation
\[
H_P(g)=-\operatorname{div} V_0
\]
on \(\mathbb C[x,y]\), where \(H_P(f)=f_x P_y-f_y P_x\). In the constant case
this is \(H_P(g)=-\kappa\), i.e. \(\operatorname{Jac}(P,g)=\kappa\). Theorem E,
if reviewed, confines the class to the \(Q\)-bounded region. The symbol
\(V_0\) is schematic in the addendum; this note does not invent coordinates
for it.

---

## 2. Corrections to the previous note

1. **CI, WH, and divisibility were re-derived as if open.** They are not.
   Lemma D of the old note (integrality descends along a nonconstant
   polynomial in \(\mathbb C[u]\)) is still the right bridge, and it is the
   same bridge as Step 4 of CI. It is not a new exclusion.

2. **Family II with monomial \(s\) is WH.** For
   \(A=Z^3+uZ\), \(B=Z^4+(4u/3)Z^2+(2/9)u^2\), the weights
   \((\operatorname{wt} Z,\operatorname{wt} u)=(1,2)\) are exact. WH already
   gives integrality. Calling that pair a new gap was wrong.

3. **The (3,5) model \(f=s^2\), \(g=s^3/3\) is WH of weight 1.** Its resultant
   leading coefficient is constant, but that is a check of WH, not a new
   stratum. The sentence that every polynomial point of the cubic gives a new
   integrality theorem was not proved.

4. **The smooth-line argument for \(j_0\in\mathbb C^\times\) aims at an empty
   survivor.** In the reviewed one-prime sector every survivor has a
   rank-zero point. A coordinate \(t\) in which \(j(0,t)\) is a nowhere-zero
   polynomial assumes the normalizer is smooth along the whole affine missing
   prime. That is the excluded rank-one picture. The local identity
   \(eG_0=-\lambda j_0+\Pi_{e-1}\) remains valid at smooth points and still
   needs a global extension through the rank-zero point. It does not by
   itself produce a constant section.

5. **A pole-section chart is the wrong place for the mate class.** Theorem E
   says those sections are degree-one and the same on every fibre. The
   cokernel, if it survives, is carried by the \(Q\)-bounded region
   (D-type dicriticals and the finite part of \(D\)). Chart integrality is an
   attack on Route A / the mate class in a one-prime algebraic chart, not a
   substitute for Theorem E.

What survives from the old note is the (3,4) calculation with a *non-monomial*
parameter, the peripheral-word caution, and the warning that a dimension-free
coframe theorem is false.

---

## 3. Theorem 34: constant-leading bidegree (3,4)

Let \(A,B\in\mathbb C[Z,u]\) with
\[
\deg_Z A=3,\qquad \deg_Z B=4,
\]
leading coefficients in \(\mathbb C^\times\), and
\(J(A,B)\in\mathbb C[u]\setminus\{0\}\). A triangular source automorphism
(Jacobian 1) depresses \(A\), and a constant target shear removes a constant
multiple of \(Z^3\) from \(B\). So
\[
A=Z^3+f(u)Z+g(u),
\]
\[
B=Z^4+\gamma Z^3+p(u)Z^2+q(u)Z+r(u).
\]

The coefficients of \(Z^4,Z^3,Z^2\) in \(J\) integrate to
\begin{align*}
p&=\frac{4f+\kappa}{3},\\
q&=\frac{4g+3\gamma f+\mu}{3},\\
r&=\gamma g+\frac29 f^2+\frac{2\kappa}{9}f+\nu,
\end{align*}
and the coefficient of \(Z^1\) is the derivative
\[
\bigl(2fg+\kappa g+\tfrac\mu2 f\bigr)'=0.
\]
Hence \(g(2f+\kappa)=\delta-(\mu/2)f\).

**Solutions in \(\mathbb C[u]\).**

- If \(f\) is constant, then \(2f+\kappa=0\) and \(g\) is an arbitrary
  polynomial, or both are constant and \(J=0\). The first subcase is
  \(A=F(Z)+g(u)\), which is (AD). CI gives integrality of \(u\).
- If \(f\) is nonconstant, degree comparison forces \(g\) constant and
  \(\mu=-4g\). After \(B\mapsto B-\gamma A\),
  \begin{align*}
  A&=Z^3+sZ+g_0,\\
  B&=Z^4+\frac{4s+\kappa}{3}Z^2+\frac29 s^2+\frac{2\kappa}{9}s+\nu,
  \end{align*}
  with \(s=f(u)\) an arbitrary nonconstant polynomial. Then
  \[
  J_{Z,u}(A,B)=s'(u)\cdot\frac{2s(2s+\kappa)}{9}\in\mathbb C[u].
  \]
  The resultant \(\operatorname{Res}_Z(A-X,B-Y)\) is a polynomial in
  \(X,Y,s\) whose degree-6 term in \(s\) has coefficient \(2/729\in\mathbb C^\times\).
  Substituting any \(s=\alpha u^m+\cdots\), \(\alpha\neq 0\), \(m\ge 1\), the
  degree in \(u\) is \(6m\) and the leading coefficient is
  \((2/729)\alpha^6\in\mathbb C^\times\). Thus \(s\), and then \(u\), is
  integral over \(\mathbb C[A,B]\).

No other polynomial solutions exist: a nonconstant linear form \(2f+\kappa\)
cannot divide the degree-\(\le\deg f\) right-hand side unless the quotient is
the constant \(-\mu/4\).

**This is outside the reviewed exclusions when \(s\) is not a monomial.**
The identity (AD) for a depressed cubic is \(f'=0\). Exact weighted
homogeneity forbids \(s=u^2+u\), whose two terms have different weights.
Both are legal members of the family, and both have \(u\) integral.

**Retained-line consequence.** The normality paragraph of Theorem RL does not
use (AD) except as a machine that produces integrality. The same paragraph
applies here. There are no \(P,Q\in\mathbb C[x,y]\) whose W16 pullbacks lie in
\(\mathbb C[c,u]\), have degrees \((3,4)\) after a triangular chart
automorphism and a polynomial target shear, have constant leading
coefficients, and have Jacobian in \(\mathbb C[u]\setminus\{0\}\).

That is the smallest nondividing residual named in packet 03, in the
constant-leading normalization. It is the piece this note actually removes.

**Not removed.** Nonconstant \(h\) in \(a=\alpha h^3\), \(b=\beta h^4\), before
a polynomial coordinate \(w=hc\) has been justified. One low-degree solution
with \(a=u^3\) reduced by \(w=uc\) to an (AD) pair and died by CI; that is a
control, not a reduction theorem. Bidegrees \((3,5)\), \((3,7)\), \((3,8)\),
\((4,5)\), \((4,6)\) are not covered by Theorem 34.

---

## 4. The cubic cascade, stopped where the proof stops

For a depressed constant-leading cubic and \(\deg B=N\in\{4,5,6,7,8\}\), the
same integration produces unique polynomials for every lower coefficient of
\(B\) in the pair \((f,g)\), up to constants of integration, and the last
positive power of \(Z\) in the Jacobian is the derivative of one explicit
polynomial \(R_N(f,g)\). The condition \(J\in\mathbb C[u]\) is exactly
\[
R_N(f,g)=\delta.
\]
The forms through \(N=8\) are:

| \(N\) | highest terms of \(R_N\), up to units and lower |
|---|---|
| 4 | \(FG\) |
| 5 | \(F^3\) and \(G^2\) |
| 6 | \(\gamma F^3\) and \(\gamma G^2\) (descends: \(3\mid 6\)) |
| 7 | \(F^4\) and \(F G^2\) |
| 8 | \(\gamma F^4\), \(F^3 G\), \(G^3\) |

So a constant-leading cubic chart is never an arbitrary pair of polynomials.
It is a polynomial map \(u\mapsto(f(u),g(u))\) into the fixed curve \(R_N=\delta\),
with \(B\) then determined.

- \(N=4\) is solved by Theorem 34. One coordinate on the curve is free and is
  an arbitrary polynomial \(s(u)\).
- The top face of \(N=5\) and of \(N=7\) is weighted homogeneous
  (\(f\sim s^2\), \(g\sim s^3\), and \(f\sim s^2\), \(g\sim s^3\) again after
  rescaling for \(N=7\)). WH gives integrality of that eigen-coordinate.
  Composition with a further polynomial \(s(u)\) preserves a constant
  resultant leading coefficient, hence integrality of \(u\), on that face.
- What is not proved: that every polynomial point of \(R_5\) and \(R_7\),
  including lower-order deformations of the top face, is a polynomial
  reparametrization of the weighted model. A single exotic point whose
  resultant leading coefficient depends on \((X,Y)\) would be a
  counterexample to extending Theorem 34, and would be the next chart to
  test against the W16 Newton support. Until that point is written down, it
  is not a counterexample.

The cascade is the reason a further scalar weight optimization is the wrong
tool. The obstruction is one algebraic curve in the two coefficient functions,
not a missing linear inequality.

---

## 5. Where this sits among the three live mechanisms

```
                         JC2
                          |
            mate / rank-zero / one tube
                          |
        +-----------------+------------------+
        |                 |                  |
   R1 rank-zero     mate cokernel      nongraph tube
   same-tube, I=2   Route A + Thm E    based word
        |                 |                  |
   section through    Theorem 34 kills    mu=7 passport
   the rank-zero      constant-leading    still open;
   point, not a       (3,4); higher N     intersection
   smooth j_0         is the curve R_N    matrix failed
```

**Mate cokernel.** Theorem 34 deletes the constant-leading (3,4) chart as a
place the class \(H_P(g)+\operatorname{div} V_0\) can hide, whenever that
class is represented by a W16 pullback of those degrees. It does not show the
class is nonzero, and it does not show every Q-bounded witness has such a
chart. The useful join with Theorem E is only this: do not spend the next
chart argument on a pole section. Those are degree one and fibrewise trivial
if Theorem E stands. The chart, if it exists, is on the Q-bounded side, or on
the missing prime of the normalization, which is a different divisor.

**Rank-zero / \(I=2\).** The local smooth identity is unchanged and should not
be recomputed. The global step has to extend \(G_0\) and \(\Pi_{e-1}\) across
a rank-zero point of the missing prime. A proof that assumes
\(j_0\in\mathbb C^\times\) on all of \(\mathbb A^1\) has no survivor left to
contradict. The invariant to compute is the order of that section at the
rank-zero point, in the source frame \(dx\wedge dy\), together with the pole
orders of \(x\) and \(y\) there. If the section is forced to have a pole of
order greater than the line bundle allows, the rank-zero point is impossible
and the one-prime sector is empty. If the order is allowed, that order is a
new numerical input to the chart in §3, fixing \(q\) and \(n\) before any
further bidegree.

**One tube.** The diagonal word
\[
\prod_\beta \mu_\beta^{m_\beta}=1
\]
in the link of a plane-curve germ is still the right shape of relation: one
word, positive exponents, one sheet set. It is not yet a theorem against the
\(\mu=7\) passport. The paired intersection matrix was a weaker datum and
failed. The cheap test is unchanged and should be run before any general
transport theorem: evaluate this word, and if it is already trivial, the
cable word of the first Puiseux pair, in that fixed passport. A geometric
isotopy whose correction is only a peripheral word preserves missing orbits
for the same reason as before (foreign meridians act trivially on a missing
orbit; the longitude is a meridian word for an iterated torus link). That
remains a proposed absorption lemma for blocker-style transport, not a
substitute for the passport test.

**Dimension two, in one place.** The fibre derivation \(H_P\) of a single
polynomial on \(\mathbb A^2\), the triviality of a line bundle on a smooth
affine line, and the reduction of an algebraic-link longitude to a meridian
word are plane facts. None of them survives in the known three-dimensional
polynomial Keller collisions, which is why none of the three arguments is
stated as a dimension-free étale theorem.

**Escapes.** No scalar Euler identity, no positive local surplus, no linear
coframe rank, no Hamiltonian average, no rewhiskering, no treatment of smooth
contact as intrinsic multiplicity. CI-03 is not reused. WH and (AD) are cited
and then left, on the open side of their hypotheses.

---

## 6. Falsification, in the order that would hurt

1. A constant-leading pair of degrees \((3,4)\) with \(J\in\mathbb C[u]\setminus\{0\}\)
   whose resultant in \(u\) has leading coefficient outside \(\mathbb C^\times\).
   This would kill Theorem 34. The family in §3 was checked, including
   \(s=u^2+u\); a counterexample has to lie outside that integrated normal form,
   which the coefficient count says is impossible, or the resultant arithmetic
   has to be wrong.
2. A polynomial point on \(R_5\) or \(R_7\) that is not a reparametrization of
   the weighted top face, with nonconstant resultant leading coefficient.
   This would stop the cascade from inheriting WH.
3. A W16 pullback with nonconstant \(h\) that stays outside every constant-leading
   chart after every polynomial target shear. That is the real remaining chart
   gap, and it is smaller than "all nondividing degrees".
4. The diagonal word acting as the identity on the \(\mu=7\) passport while
   retained sets stay disjoint. Then the word is too coarse and the cable word
   is the next test, not a new permutation degree.

---

## 7. Ranking

1. **Theorem 34 and its retained-line consequence.** Proved above for
   constant-leading \((3,4)\), which is the smallest open bidegree of the
   reviewed chart packet. This is the unblock.
2. **The curve \(R_N\) for cubic charts.** Proved as a structure through
   \(N=8\). The top faces of \(N=5\) and \(N=7\) fall under WH. Exotic points
   are the falsification, not a second programme.
3. **Order of the \(I=2\) coefficient section at the forced rank-zero point.**
   The only global extension that still has a survivor. Feeds \(q,n\) into
   whatever chart remains after (1) and (2).
4. **One based word on the \(\mu=7\) passport.** Diagonal meridian word first,
   cable word if that is trivial. This is the nongraph mechanism, and it is
   independent of the cokernel.
5. **Nonconstant \(h\) for bidegree \((3,4)\).** The only chart gap that can
   still hide a constant-leading-free \((3,4)\) pair. A reduction \(w=hc\)
   with \(h\mid\rho\), available when \(\rho\) is a monomial, would put it
   under Theorem 34.

Not ranked: another linear coframe table, a \(P\)-only infinity invariant, a
smooth \(j_0\in\mathbb C^\times\) argument, a larger permutation search.

---

## 8. First thing to prove next, and the dependency

**Next theorem:** every constant-leading depressed cubic with
\(J\in\mathbb C[u]\setminus\{0\}\) has \(u\) integral over \(\mathbb C[A,B]\).
Theorem 34 is the case \(N=4\). The missing step for \(N=5\) and \(N=7\) is the
absence of exotic polynomial points on \(R_N\), or a resultant argument that
does not need that absence. Nonconstant \(h\), with \(\rho\) a monomial, is
the step after that, not before.

If that cubic theorem holds, the dependency is:

- The reviewed divisibility descent plus CI/WH plus the cubic theorem empty
  the one-prime polynomial chart whenever one transverse degree is at most 3.
  Route A's algebraic residual starts at \(\min(d,N)\ge 4\), both degrees
  at least 4, neither dividing the other: the first case is \((4,5)\).
- The mate cokernel, localized by Theorem E to the \(Q\)-bounded region, can
  no longer be realized by a one-prime chart of transverse degree \(\le 3\).
  A realization must use \((4,5)\) or higher, several missing primes, or a
  singular normalizer. That is a smaller source class than "special infinity".
- Rank-zero \(I=2\) stays open and is no longer asked to rerun local
  arithmetic. Its output is an order at one point. If that order contradicts
  the line bundle, the one-prime R1 sector is empty and coverage loses a
  branch. If it does not, the order is a coefficient in the \((4,5)\) chart.
- The nongraph branch does not wait on this. It is one word in one fixed
  passport. A kill there removes the coupled-word mechanism; a failure there
  names the cable word as the next relation, still on that passport.

The route that should stop is the enumeration of further singularity families
inside transverse degree 3, and any infinity invariant that uses only \(P\).
The route that remains is the cubic curve for degrees above 4, the rank-zero
order, and one word.
