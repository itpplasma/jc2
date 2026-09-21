# Removing the monic graph-polynomial restriction

21 September 2026. Author scope extension; independent review required.
Consumer: C/156--159 and the branch-preserving mutual-contact adapter.

Let f_i(t)=a_i*t^(n_i)+..., a_i!=0, n_i>=4, be fixed ordinary graph
polynomials. The monic hypothesis in the fixed-shape generating-core and
relative-transport arguments can be removed without making a simultaneous
componentwise target coordinate change.

## Individual marked data

For ONE component write g_i=f_i/a_i. Its graph dual satisfies

    D_(f_i)=a_i*D_(g_i).

The affine dilation (x,y)->(x/a_i,y/a_i) identifies its single-component
complement with the monic one. Its literal root polynomial
f_i(t)+x*t+y becomes g_i(t)+(x/a_i)*t+y/a_i after division by a_i, with
identical roots. Thus the marked B_(n_i) group, own peripheral centralizer
and local intrinsic pair paths transfer to each fixed component separately.
This constructs individual finite compact witnesses only; it does not
apply different coordinate changes to the actual union.

In the original common coordinates, each x=-f_i'(t) projection remains
proper. The finite witnesses are compact and a sufficiently separated
vertical translation puts them in rectangles missing the other components.
The discriminant in y has constant nonzero leading coefficient; normalizing
each defining equation by that coefficient makes the union monic in y.
The common-fibre generation proof of C/149,C/156 is therefore unchanged.

## Exact infinity ledger

At the unique smooth infinity point use U=x/y,V=1/y. With s=1/t,

    U=-n_i/(n_i-1)*s+O(s^2),
    V=1/((n_i-1)*a_i)*s^(n_i)+O(s^(n_i+1)).

Hence V=g_i^infty(U) has leading coefficient

    A_i=(-1)^(n_i)*(n_i-1)^(n_i-1)/(n_i^(n_i)*a_i).

The vertical shift first changes this graph at order 2*n_i, with term
(n_i-1)*b_i*A_i^2*U^(2*n_i). If n_i!=n_j the infinity contact is
min(n_i,n_j), as before. If n_i=n_j=n but a_i!=a_j, then A_i!=A_j and
the contact is n. If n_i=n_j=n and a_i=a_j, apply the SAME dilation to
this pair only to compute its intersection; the reviewed monic pair
formula gives contact 2*n-k, where k=deg(f_j-f_i) after shifts, with
coincidences excluded. This is an invariant intersection calculation,
not a proposed global coordinate change.

Thus every contact order is constant on the same coincidence-hyperplane
complement T_0. The new unequal-leading case separates before either
shift-dependent jet. The explicit labelled shared-jet blowups of C/156
apply unchanged. Its finite residual-intersection proof uses Bezout; the
new unequal-leading/equal-degree case has finite length n^2-n. The same
properness, finite bad loci, connected good locus and marked transport
follow. Smooth-point tangency still means equality of parameters and
f_i'(t)=f_j'(t), with finitely many roots unless the shapes differ by a
constant. Hence the inductive separated good tuple construction persists.

The small-perturbation exterior/collar argument uses only this resolution
over T_0 and fixed translated intrinsic germs. It also has no remaining
need for monic f_i. All source Euler and retained-system claims remain
their separate reviewed or pending inputs.

This removes only a coefficient normalization from the fixed graph-dual
family. It does not classify arbitrary nonproper components as graph duals,
change the degree threshold, or establish any pending action/retention
gluing theorem. It is not unrestricted JC2.
