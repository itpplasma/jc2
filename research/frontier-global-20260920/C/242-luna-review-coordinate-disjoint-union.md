# Independent review: coordinate fibre and component-count reduction

Date: 2026-09-21.  Review mode: proof-audit / primary-source applicability.
Scope is sections 1--2 of the frozen packet only; section 7's parity/template
conclusion is not reviewed or promoted.  No repository or Git state changed.

## Frozen input and primary sources

* Source commit `c1584091babdfc6d1a2f07fda6dccc41b0cad2a7`, file
  `research/frontier-parallel-20260921/UNIFORM/parity-spectral/08-coordinate-
  case-and-component-count.md`, SHA-256
  `973c80797d6753dc57ef94c4073680e3a1e770902f7cf3cc6d6b4cb8c007c521`.
* Stacks Lemma 33.8.6 (tag 0364), generic-function-field criterion:
  <https://stacks.math.columbia.edu/tag/0364>.
* Stacks Lemma 37.27.5 (tag 0559), geometrically irreducible general fibres:
  <https://stacks.math.columbia.edu/tag/0559>.
* Stacks Zariski Main, Lemmas 37.43.2--3 (tag 02LQ):
  <https://stacks.math.columbia.edu/tag/02LQ>.
* A. Assi, *Rational curves with one place at infinity*, arXiv:1206.6189v2,
  <https://arxiv.org/pdf/1206.6189>, especially Proposition 2.1 and
  Theorem 3.1.

## Verdict

**VERDICT: PASS, for sections 1--2, with a finite-locus wording
clarification.**  The coordinate-fibre exclusion and the `k>=3` disjoint
component reduction are mathematically sound under the packet's explicit
COMPLETE nonproper-set hypothesis.  The line-110 `A_even/E6/E8` statement is
not part of this PASS: it remains conditional on the unreviewed section-7
template theorem, exactly as the packet says.

## 1. Coordinate-fibre exclusion

After a target-coordinate automorphism `T=(u,v)`, write `G=T o F=(p,q)`.
The Jacobian remains a nonzero constant and the complete nonproper locus is
transported by equality.  If it is contained in the finite union `p in E`,
then every vertical line `p=a`, `a notin E`, lies in the finite/etale locus.
This uses “nonproper set” in its standard complete-value sense: over its
complement the generically finite Keller map is proper, hence finite, and
etale follows from the Jacobian.  The packet should say this once explicitly;
it is not a new mathematical premise.

### General irreducibility

Set `K=C(x,y)`, `k=C(p)`, and let `L` be the algebraic closure of `k` in
`K`.  It is finite over `k`.  The integral closure `A` of `C[p]` in `L` is
finite over `C[p]` and lies in `C[x,y]`: an element integral over `C[p]` is
integral over the normal ring `C[x,y]`, hence belongs to it.  Thus
`C=Spec(A)` is a smooth affine curve and the inclusion gives a dominant map
`A^2 -> C`.

Restricting to a line on which `p` is nonconstant gives a nonconstant map
`P^1 -> Cbar`.  Riemann--Hurwitz forces the smooth projective completion
`Cbar` to have genus zero.  If `Cbar\C` had at least two points, a ratio of
linear functions at two omitted points would be a nonconstant unit on `C`;
its injective pullback would be a nonconstant unit of `C[x,y]`, impossible.
Since `C` is affine, exactly one point is omitted, so `C=A^1`.

Writing `A=C[r]`, one has `p=h(r)`.  The Jacobian identity is

    h'(r) J(r,q) = J(p,q) in C^*.

Both factors on the left are units of `C[x,y]`; in characteristic zero this
forces `h'` constant and `h` linear.  Therefore `L=k`.  Stacks 33.8.6 applies:
because `C` has characteristic zero, the separable algebraic closure of `k`
inside `K` is also `k`, which is exactly geometric irreducibility of the
generic `p`-fibre.  Stacks 37.27.5 then supplies a nonempty open set of
geometrically irreducible closed fibres.  Since `dp` never vanishes (otherwise
the Jacobian of `(p,q)` would vanish), those fibres are smooth and connected.
Removing the finite set `E` still leaves an admissible `a`.

### Degree-one restriction

For this `a`, the full line `p=a` is in the finite locus, so base change gives

    q: p^(-1)(a) -> A^1

as a connected finite etale cover of degree `d`, the generic degree of `G`.
Compactify and normalize to a finite map of smooth projective curves.  There
is no ramification over `A^1`; if `r_infty` points lie over infinity, all
ramification is there and has total degree `d-r_infty`.  Riemann--Hurwitz gives

    2g-2 = -2d+(d-r_infty) = -d-r_infty.

Since `g>=0` and `d,r_infty>=1`, necessarily `d=r_infty=1` and `g=0`.
Thus `G` is birational.  This uses the entire vertical line and its full
covering degree, not a selected sheet or component.

### Polynomial inverse

The birational etale map into the normal plane is an open immersion by
Stacks 37.43.2 (equivalently the normalization form of Zariski Main).  Its
image `V` cannot omit a curve: a defining polynomial would pull back to a
nowhere-zero unit `h(p,q)` in `C[x,y]`, hence a constant, contradicting the
algebraic independence of `p,q`.

Thus the complement has codimension at least two. Normality/UFD Hartogs for
the factorial plane gives `Gamma(V,O)=C[u,v]`. Since `V` is affine and
isomorphic to `A^2`, its canonical map to `Spec Gamma(V,O)=A^2` is an
isomorphism; this map is the inclusion into the target, so `V=A^2`. Hence
`G`, and therefore `F`, is a polynomial automorphism. The displayed inverse
composition then supplies both coordinate identities in each direction.

## 2. Three disjoint A1-normalized components

For pairwise disjoint irreducible curves `D_1,D_i` normalized by `A^1`, choose
reduced equations `f,g`. Restricting `g` to the polynomial normalization of
`D_1` gives a nowhere-zero polynomial, hence a nonzero constant. Therefore
`f | (g-c)`. Symmetrically `g | (f-c')`; degree comparison forces
`g=a f+c` with `a,c` nonzero. All `D_i` are consequently distinct complete
fibres of the same polynomial `H=f`.

Every `H-lambda` is irreducible: if `H-lambda=pq` with both factors
nonconstant, their restrictions to `D_1=H^{-1}(0)` are nonzero constants;
then `H | (p-b)` while `deg p<deg H`, contradiction. Thus all fibres are
reduced and irreducible, and the critical locus is zero-dimensional (a
positive-dimensional critical component would force a repeated fibre in
characteristic zero).

The normalization `A^1` of `D_1` gives one analytically irreducible place at
infinity. After a linear coordinate change the polynomial is monic in `y`
with `deg_x a_i<i`, exactly the setup of Assi Proposition 2.1. Assi's result
then supplies one place at infinity for every translate and the discriminant
regularity; if the total finite Milnor number is zero, `H` is equivalent to a
coordinate.

If the Milnor number is positive, Assi Theorem 3.1 says a one-place rational
polynomial pencil has at most two rational fibres (under the all-translates-
reduced hypothesis just proved). Since all `D_i` are rational fibres,
`k>=3` forces the zero-Milnor case and hence a coordinate. If the `D_i` are
the entire nonproper set of a Keller map, Section 1 then applies after the
coordinate target automorphism and proves automorphy. For `k=2`, the same
conclusion holds only in this coordinate alternative.

## Conditional suffix and non-claims

The reviewed result reduces a hypothetical complete counterexample with at
least three pairwise disjoint A1-normalized components to the noncoordinate
two-component case. It also proves the coordinate case is impossible for a
complete nonproper set. It does **not** certify the later claim that the
remaining two-component configuration is a single `A_even/E6/E8` graph;
that is section 7's separate, unreviewed consumer.

**FIRST BAD BRIDGE:** none in sections 1--2.  Reopen if “finite locus” is
intended weaker than properness over the full line, if the complete nonproper
set is not assumed, or if the Assi hypotheses (one analytic place and all
translates reduced) are dropped.
