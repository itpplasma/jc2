# Canonical quartic exclusion by retained support

21 September 2026. **AUTHOR COMPOSITION; fresh vertical review pending.**
Inputs frozen at research `72fe4adf`; C/71 records the additional exact
FRZ centralizer import. This theorem concerns the complete nonproper set,
not a component in an arbitrary larger divisor.

## Statement

There is no polynomial Keller map `F:C^2 -> C^2` of generic degree
`mu>1` whose complete nonproper set is the canonical curve

    D={(t^3-3t,t^4-2t^2): t in C}.

The same conclusion holds after an explicitly supplied invertible affine
target change carrying the entire divisor to this curve. No assertion about
all two-cuspidal quartics or arbitrary nonproper curves is made.

## The actual cover and its marking

Assume such a map exists. Put `V=C^2\D` and `U=F^-1(V)`. The restriction
is a connected finite etale cover of degree `mu`, with sheet set `Omega`.
C/14 and its review C/20 identify the affine complement group with `B_4`.
The repaired C/21 root map is surjective onto `B_4`; together with the
abstract isomorphism and Hopfianity this makes the literal root map an
isomorphism. C/63 independently replays and checks this transport. Write
`a,b,c` for its standard root-frame Artin generators, not the protected
old presentation tuple.

The actual normal peripheral image computed in C/21 is

    Gamma=<a,c,ba^2b>.

C/71 specializes FRZ Theorem 4.4 in the full braid group to prove
`Gamma=C_B4(a)`. This uses neither a projective quotient nor the unreviewed
all-degree peripheral theorem C/70.

The plane source supplies retained-meridian normal generation C4. Therefore
the independently reviewed C/22--23 strand obstruction forces the image of
`P_4` to act transitively on `Omega`. Only this strand consequence is used;
no fold-kernel, finite-image classification, or filling theorem is needed.

## Retained labels and the exact Euler equation

Let `R subset Fix(rho(a))` be the actual retained set. Its invariance under
the actual normal peripheral group and the centralizer equality make

    R_s=rho(g)R,  s=gag^-1,

independent of the conjugator. The family is equivariant, pointwise fixed
by its indexed meridian, and every set has cardinality `d=|R|`. This
construction does not replace `R` by all fixed sheets.

C/30's actual local pairs in this common frame are

    cusp -: (a,b),
    cusp +: (eae^-1,e), e=c^-1bc,
    node: (a,c).

Use precisely those connector paths for the C/31 branch labels. The repaired
C/30 paragraph and C/31's independently checked local section argument give
the same test for the two slice points of one analytic cusp branch, on sheets
fixed by the whole local cusp group. Thus each cusp count is the intersection
of its two transported retained sets; the node has two actual branch tests.
The equivariance calculation in C/52, reviewed conditionally in C/59 and C/67,
then gives

    n_-=|R_a intersect R_b|,
    n_+=|R_b intersect R_c|,
    n_0=|R_a intersect R_c|.

Here the second equality follows by conjugating its displayed cusp pair
first by `e^-1`, then by `c`, and using the rotation `abc` to carry the
adjacent pair `(a,b)` to `(b,c)`. There is no assumption that retained
membership follows merely from being fixed by a local meridian.

The canonical curve has normalization `A^1`, two cusps and one node, hence
`chi(V)=1` and `chi(D_reg)=-3`. The affine-open finite-normalization theorem
excludes isolated missing points and gives constant retained degree on the
smooth locus. C/31, repaired and reviewed in C/62 and C/67, therefore gives

    1=chi(C^2)=mu-3d+n_-+n_++n_0.

No point lies in all three retained sets: it would be fixed by every braid
generator, contradicting transitivity and `mu>1`. Inclusion--exclusion now
identifies the right side with

    |Omega\(R_a union R_b union R_c)|=1.

Since each retained set is contained in the corresponding fixed set, at
most one sheet is moved by all three standard generators.

## Contradiction

For three generators, the weight in the independently reviewed C/60--61
theorem is exactly the number of sheets moved by all three. The actual
action is nontrivial and transitive, and its `P_4` image is transitive by C4.
That theorem forces the weight to be at least two, contradicting the bound
at most one. This proves the stated exclusion, subject to final verification
of this composition and its exact source transports.

## Review boundary

The final review must check the C/21--C/30--C/31 common-source composition,
including the newly explicit C/30 path/label paragraph, rather than counting
leaf PASS labels. The FRZ import is a mathematical input, not a Lean theorem.
The argument does not use T3, unknown filling slopes, maximal retention,
enumeration of covers, or a generic-slice theorem. It establishes neither
universal divisor coverage nor unrestricted JC2.
