# Worker 6: exact purity, duality, and retraction threshold

Status: exact primary-theorem adapter with a first missing hypothesis;
no properness-free decomposition and no global contradiction proved.

Use the actual etale Keller map `f:X=A^2 -> T=A^2`, source algebra
`S=C[x,y]`, target algebra `R=C[P,Q]`, fields `L/K`, generic degree mu.
`M=f_+ O_X` is the actual D-direct image, with its mixed-Hodge lift
`f_* Q_X^H[2]`; its degree-zero module is S with D_P,D_Q action.
The affine, etale, relative-dimension-zero map makes this direct image
concentrated in degree zero. Do not replace it by an integral closure.

## Primary-source check and read depth

Local literature search by Saito, Hodge, decomposition, D-module,
Kashiwara, and semisimplicity found no matching source. Read only the
needed statements and neighboring definitions from these primary PDFs:

- Morihiko Saito, *Mixed Hodge Modules*, Publ. RIMS 26 (1990), 221–333,
  published journal version, §4.5, printed pp.324–325 (PDF pp.104–105),
  especially (4.5.1)–(4.5.4); also Theorem 0.1 and the definition of
  MHM on printed pp.222–223, and the weight summary on printed p.225.
  [Publisher](https://ems.press/journals/prims/articles/3552),
  [PDF](https://ems.press/content/serial-article-files/42511).
  Local scratch `/tmp/jc2-saito-mhm-1990.pdf`, SHA256
  `dbad6d4c4e04bbb4faf201d75f1261cdcab14e452406a480d49a299bf612c06e`.
- Saito, *A young person's guide to mixed Hodge modules*,
  arXiv:1605.00435v5, 28 June 2016, printed pp.3–5, §1.2–1.4,
  especially Theorem 1.4 (the direct-image theorem).
  [Exact-version PDF](https://arxiv.org/pdf/1605.00435v5).
  Local scratch `/tmp/jc2-saito-1605.00435v5.pdf`, SHA256
  `2602de5458330222b08bb34d3f1b4152ee3e0dedc0e6e913ee23c59a471f9eaa`.

Exception recorded: the controller explicitly required scratch-only PDF
retention for this worker, overriding the contract's default request to
save absent primary PDFs under literature. No shared registry was edited.
This is a theorem-statement/hypothesis adapter, not an audit of Saito's
proofs or an independent reconstruction of the mixed-Hodge formalism.

## 1. What the exact theorem gives for the actual map

**Regularity, without properness.** Saito's Theorem 0.1 (printed p.222)
constructs the derived direct-image functors on algebraic mixed Hodge
modules for arbitrary algebraic morphisms. Printed p.223 defines MHM
on a smooth target using filtered **regular holonomic** D-modules and
explains the nonproper construction by projective factorization and
open direct image. The underlying D-direct image is f_+ (the same
notation/construction is explicit in the guide, §1.4 and Appendix B.3).
Hence every cohomological D-direct image of this source Hodge module
is regular holonomic, including the actual degree-zero module S.
Properness is not required for regularity; it is required for the purity
step below. This distinction supports Riemann-Hilbert for S without
silently importing semisimplicity or purity.

`Q_X^H[2]` is polarizable pure of weight 2 because X is smooth of
dimension 2. Saito (1990), (4.5.1) defines the derived weight conventions:
weight <=w means `Gr_i^W H^j=0` for i>w+j; weight >=w reverses it.
Equation (4.5.2) gives:

- `f_!` and `f^*` preserve the upper bound <=w;
- `f_*` and `f^!` preserve the lower bound >=w.

Therefore the actual ordinary direct image has weights >=2; the direct
image with proper supports has weights <=2. These are different carriers.
The immediately following statement says purity survives direct image
when f is **proper**, joining the bounds via `f_!=f_*`. Equation (4.5.4)
then decomposes a pure complex into its cohomology objects.

In the guide, Theorem 1.4 explicitly requires f **projective** and produces
pure cohomological direct images of weight w+i and relative hard
Lefschetz. A polynomial map between affine planes is affine; it need not
be proper or projective. Affine does not meet that theorem hypothesis.

The first unavailable adapter is the missing upper bound on the actual
`f_* Q_X^H[2]`, or equivalently a separate proof of its purity. Purity of
the source alone supplies no such bound.

## 2. Why weight separation does not split R out of the entire image

The unit embeds the pure weight-2 object `Q_T^H[2]` into M. Since M has
weights >=2, its lowest weight piece W_2 M is pure and semisimple. This
can split the constant object **inside W_2 M**. It does not split the
entire mixed object M.

Saito (1990), (4.5.3) gives `Ext^j(A,B)=0` for pure objects of weights
m,n when `m<n+j`. An extension

`0 -> (weight 2 constant object) -> E -> (weight >=3 object) -> 0`

uses `Ext^1(weight >=3,weight 2)`. The inequality would require m<3;
it is false for the boundary weight 3, and for all larger weights.
Thus the exact vanishing theorem permits precisely the extension that
would obstruct the desired retraction. Semisimplicity of weight-graded
pieces is not semisimplicity of their mixed extension.

Affineness/concentration in degree zero removes higher direct-image
degrees, not this internal weight extension. `DR(S)=C` is a statement
about global ordinary de Rham cohomology, not purity of this direct image
as a sheaf. The cited primary theorem has no hypothesis replacing
properness by acyclicity of the source affine plane.

## 3. Duality exchanges the two direct images

The constant object on smooth X is selfdual up to Tate twist:
`D(Q_X^H[2])=Q_X^H[2](2)`. Functorial duality gives

`D(f_* Q_X^H[2])=f_! Q_X^H[2](2)`.

After forgetting the Hodge structure the twist disappears, but `f_!`
does not become `f_+`. There is a natural comparison with proper
supports; its being generically an isomorphism leaves a possible
boundary kernel/cokernel. Replacing this formula by selfduality of M
silently introduces the missing identification of the two carriers.

## 4. Exact D-retraction criterion, proved on the actual source

Let `D_R=R<partial_P,partial_Q>`. Then the following conditions are
equivalent for this actual Keller source:

1. There is a nonzero D_R-linear map `S -> R`.
2. The inclusion `R -> S` has a D_R-linear retraction.
3. `Tr_{L/K}(S) ⊂ R`.
4. S is integral, hence finite, over R.
5. The Keller map has degree one and S=R.

Proof of the new Hom step: an R-linear map localizes to a K-linear map
`L -> K`. Nondegeneracy of the separable field trace writes it uniquely
as `s -> Tr(a s)` for a in L. Commutation with both derivations implies
`Tr((D_i a)s)=0` for every s in L, so `D_P a=D_Q a=0`. The inverse
Jacobian matrix is invertible over L, hence both ordinary x,y derivatives
of a vanish; a is in C. Consequently

`Hom_D(L,K)=C Tr`.

Localization of a nonzero `S -> R` cannot vanish because R is torsion-free.
Thus such a map is a nonzero constant multiple of trace, forces trace
regularity on all S, and has nonzero value `c mu` at 1. Rescaling gives
the retraction. Conversely normalized regular trace is the retraction.
Newton identities applied to `Tr(s^j)`, `1<=j<=mu`, prove 3=>4;
normality proves the converse, as detailed in worker3. Finite etaleness
and connectedness over simply connected C^2 prove 4=>5.

In particular any proposed semisimplicity of M would split its nonzero
constant submodule and prove the inverse conclusion. Any D-module
selfduality of M would also suffice: dualize `R -> M`, obtain a nonzero
map `D M -> R`, and compose with a selfduality isomorphism. This is
already the same trace-regularity threshold, not a consequence of the
source's selfduality before applying f.

## Return

The source-to-mixed-Hodge adapter is valid, and the weight lower bound is
valid without properness. The first failure is promoting that lower
bound to purity/semisimplicity or replacing `D f_+=f_! D` by selfduality
of f_+. The permitted boundary extensions are exactly in the direction
that can obstruct the unit splitting. No theorem read here eliminates
them because the source is the full affine plane.
