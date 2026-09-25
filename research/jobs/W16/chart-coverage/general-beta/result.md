# W16 chart: beta orbit under marked polynomial automorphisms

25 September 2026. Author derivation, scoped to automorphisms preserving the
chosen boundary fibration and the embedded source/chart rings. It does not
classify arbitrary polynomial automorphisms of an unknown Keller source.

## Framed setup

Let \(S=\mathbb C[x,y]\), \(q,e\geq1\), \(n=q+e\), and use the admitted
chart notation

~~~
x = w^q,       c = w^n*y + beta(w),
u = 1/w,       T = C[u,c],       beta in w*C[w].
~~~

For \(q>1\), this is an embedding in \(K_{cover}=K_{source}(w)\), with

~~~
K_source = C(x,y),       w^q=x,       [K_cover:K_source]=q,
~~~

and \(w\notin K_{source}\) in general. For \(q=1\), \(w=x\) and the two
fields coincide. No residue degree \(f\) is identified with \(q\), and \(f\)
does not enter the calculation.

Call an automorphism *marked* if it preserves the base subring
\(\mathbb C[x]\), the chosen boundary valuation/chart ring, and the normalized
form above. Among polynomial source automorphisms preserving \(\mathbb C[x]\),
the general form is

~~~
x -> a*x + b0,       y -> b*y + h(x),
~~~

with \(a,b\in\mathbb C^*\), \(b0\in\mathbb C\), \(h\in\mathbb C[x]\).
Preserving the embedded chart ring with \(u=1/w\) forces \(b0=0\): otherwise
the new Kummer coordinate would have inverse
\(1/(a w^q+b0)\), which is not a polynomial in \(u=1/w\) (for \(q=1\)
this is \(u/(a+b0u)\)). Thus the marked source group has
\(x\mapsto ax,\ y\mapsto by+h(x)\).

## Exact beta action in this marked group

Choose \(\alpha\in\mathbb C^*\) with \(\alpha^q=a\), and set \(W=\alpha w\).
The new chart coordinate is

~~~
U = 1/W = alpha^(-1)*u,
C = W^n*Y + beta_new(W),       Y = b*y+h(x).
~~~

An automorphism of \(T=\mathbb C[u,c]\) preserving the base subring
\(\mathbb C[u]\) has \(u\mapsto\lambda u+\mu\) and
\(c\mapsto\gamma c+g(u)\), with \(\lambda,\gamma\ne0\). The source relation
forces \(\mu=0\) and \(\lambda=\alpha^{-1}\). The expression for the new
beta is a polynomial in \(W\) only if \(g\) is constant; since both beta
polynomials have zero constant term, that constant is zero. The coefficient
of \(c\) is then forced to be \(C=\alpha^n b\,c\). This gives the exact
formula

~~~
beta_new(W) = alpha^n*b*beta(W/alpha) - W^n*h(W^q/a).
~~~

Conversely every \(a,b\ne0\), choice \(\alpha^q=a\), and polynomial \(h\)
defines this source automorphism and the chart-ring automorphism
\((u,c)\mapsto(\alpha^{-1}u,\alpha^n b c)\); direct substitution verifies
the displayed beta formula. Hence, for fixed \(q,n\), the beta orbit in the
marked source/chart category is exactly

~~~
beta(w) -> alpha^n*b*beta(W/alpha) + W^n*C[W^q],
             alpha^q=a, alpha,b != 0.
~~~

The sign of the arbitrary added polynomial is immaterial. For \(q=1\), the
allowed shear tail is \(W^n\mathbb C[W]\). For \(q>1\), it is
\(W^n\mathbb C[W^q]\), not all of \(W^n\mathbb C[W]\). The distinction is
forced by the original source shear being a polynomial in \(x=W^q\).
The exponent \(n=q+e\) is fixed by the marked pole data; these automorphisms
do not change \(q\) or \(e\).

The group of source automorphisms that also preserve the literal target ring
\(R=\mathbb C[P,Q]\subset S\) is the stabilizer

~~~
G_(S,R;mark) = { (a,b,h) of the displayed form : phi(R)=R }.
~~~

This is an exact characterization for a specified pair \(P,Q\), but its
intersection with the marked group can depend on that pair. A target
automorphism is an automorphism of \(R\simeq\mathbb C[A,B]\); it only changes
the choice of generators of the same literal subring. It does not change
\(\beta\), and therefore adds no beta transformations. If one additionally
requires the chart pullback subring \(\mathbb C[A(u,c),B(u,c)]\subset T\) to
be fixed pointwise/setwise by the chart automorphism, impose that stabilizer
condition too; it can only shrink the orbit above.

## Explicit obstruction to beta = w normalization

Write \(\beta(w)=\sum_j b_jw^j\). The shear term has degree at least \(n\),
so for every \(j<n\),

~~~
beta_new,j = b*alpha^(n-j)*b_j.
~~~

Since \(b,\alpha\ne0\), the zero/nonzero pattern of all coefficients below
degree \(n\) is invariant. The target \(\beta(w)=w\) has exactly one
nonzero coefficient below degree \(n\), at degree one. Therefore a necessary
condition for marked normalization to \(w\) is that \(b_1\ne0\) and
\(b_j=0\) for every \(2\leq j<n\). It is also sufficient in this marked
category: choose the scale \(b\alpha^{n-1}\) to make the linear coefficient
one, then choose \(h\) to remove the tail in \(w^n\mathbb C[w^q]\), provided
the tail lies in that shear subspace. Thus for \(q>1\), coefficients at
degrees \(\geq n\) outside \(n+q\mathbb Z_{\ge0}\) are further invariants;
for \(q=1\), every tail of degree at least \(n\) is removable.

For every \(q,e\) with \(n=q+e\ge3\), a concrete obstruction is

~~~
beta(w)=w+w^2.
~~~

Its two nonzero coefficients below \(n\) cannot be reduced to the single
coefficient of \(w\). In particular, at the selected \(q=1,e=2,n=3\) cell,
\(\beta=w+w^2\) is an explicit obstruction. This remains an obstruction
after intersecting with the literal-target stabilizer, since that only
removes allowed transformations. If \(n=2\), an interior beta has only a
linear term and can be scaled to \(w\) in the marked group; this is the
small exceptional cell, not evidence for a universal selector.

For \(q>1\), another obstruction can occur even with only one coefficient
below \(n\): an allowed source shear cannot remove a tail monomial \(w^m\)
unless \(m=n+qk\) for some \(k\ge0\). This records the actual source-field
restriction instead of treating the Kummer coordinate \(w\) as a source
coordinate.

## Scope boundary / exact block

This classifies beta changes inside the marked fibration-preserving group.
It does **not** prove that every automorphism of a hypothetical source that
preserves only \(S\), \(R\), and a boundary component must preserve
\(\mathbb C[x]\). The full stabilizer of the pair of embedded rings
\((S,R)\), without the marked fibration hypothesis, depends on the unknown
pair and its boundary valuations; the available source-admission data do not
classify it. Thus it would be invalid to infer from this calculation that no
unmarked polynomial automorphism can ever change beta to \(w\). The exact
global selector question remains open until one proves the fibration
stabilization premise or analyzes the full stabilizer for the actual source.

The calculation is algebraic and works over any algebraically closed field
of characteristic zero; it uses only nonzero scalars, polynomial
automorphisms of \(\mathbb A^1\), and the Kummer relation. It makes no
claim over positive characteristic, where inseparability and extra
automorphisms may change the field and valuation arguments.

**Result:** exact beta orbit and a concrete obstruction in the marked
category; exact source-target stabilizer outside that category is blocked by
the missing theorem that an unmarked ring-preserving source automorphism
preserves the chosen base fibration. No chart admission, literal-ring
integrality, W16 closure, or JC2 conclusion follows.
