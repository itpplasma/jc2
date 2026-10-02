# Worker 2: whole-space de Rham acyclicity and boundary extensions

MODE / RESULT: FALSIFY / REPAIR. Exact Kummer countercontrol and an actual-source
fixed-sheet constraint. No universal Keller contradiction.

## 1. Actual-source de Rham acyclicity is exact

Let R=C[P,Q] inside S=C[x,y], with J(P,Q)=c in C*, and let D_P,D_Q be the
unique lifted coordinate derivations. The commuting pair spans Der_C(S):

D_P=(Q_y ∂_x-Q_x ∂_y)/c,
D_Q=(-P_y ∂_x+P_x ∂_y)/c.

The Koszul complex on D_P,D_Q is the ordinary algebraic de Rham complex of
S written in the basis dP,dQ. Its cohomology is C in degree 0 and zero in
positive degrees, by the polynomial de Rham contraction. The analogous
complex for R has the same cohomology. Inclusion identifies both constants.
Therefore for M=S/R the long exact sequence gives

H^i DR(M)=0 for every i.

This uses the full arbitrary source and all joint P,Q data, no properness
or infinity-tameness assumption, and no restriction on mu.

## 2. Exact torsion-free whole-A2 Kummer countercontrol

Put T=C[t,u]. For alpha in Q minus Z define

N_alpha=C[t,t^{-1},u] e,
∂_t(t^k u^l e)=(k+alpha)t^{k-1}u^l e,
∂_u(t^k u^l e)=l t^k u^{l-1}e.

The two derivations commute. N_alpha is T-torsion-free. It is generated as a
D_T-module by e; presentation is

D_T /(D_T(t∂_t-alpha)+D_T∂_u).

Its characteristic variety is contained in {t xi_t=0, xi_u=0}, of dimension
2, so N_alpha is holonomic. It has a regular singularity at t=0 and infinity.
The local-system monodromy is exp(-2 pi i alpha), hence finite and nontrivial.

The operator ∂_t is bijective on N_alpha, with exact inverse

∂_t^{-1}(t^k u^l e)=t^{k+1}u^l e/(k+1+alpha).

This inverse commutes with ∂_u. Consequently the two-operator Koszul
complex is contractible. For the convention

N -> N^2 -> N,
f |-> (∂_t f, ∂_u f),
(a,b) |-> ∂_t b-∂_u a,

use homotopies (a,b)|->∂_t^{-1}a and c|->(0,∂_t^{-1}c).
Direct substitution gives dh+hd=id. Thus DR(N_alpha) is exactly acyclic.

On U={t!=0}, this is a nontrivial finite Kummer local system tensored with
the trivial u-line. It is already a D-module on the entire A2. Moreover,
j_! = j_* = j_!* for this local system: local monodromy has no eigenvalue
1, so both invariants and coinvariants vanish. There is no boundary-supported
submodule or quotient. An elementary check is that t∂_t isolates Laurent
monomials and multiplication by t and differentiation by t generate every
Laurent exponent because k+alpha never vanishes; including u shows simplicity.

Consequences: acyclicity + finite monodromy + regular holonomicity +
O-torsion-freeness + whole-space extension + absence of boundary subquotients
DO NOT imply vanishing. Calling the extension 'middle' does not repair this.

N_alpha is not O-coherent. If an integrable connection is O-coherent on the
entire simply connected analytic A2, it is a vector bundle with trivial local
system, and its nonzero rank gives nonzero de Rham H^0. But O-coherence has
not been obtained for M or S; obtaining it for S would essentially provide
finiteness of the Keller map. Holonomicity does not supply O-coherence.

## 3. Actual-source retained sheets are stronger than abstract extensions

Every target prime divisor B=V(h) has a source divisor above it. Indeed,
h(P,Q) is a nonconstant polynomial by algebraic independence. It has an
irreducible factor g, and E=V(g) maps into B. The etale morphism F is
quasi-finite, so the one-dimensional E cannot map to a point: E dominates B.
At a generic smooth point of E the etale map is a local analytic isomorphism.
Thus a small normal meridian about a generic point of B fixes at least one
retained sheet of the generic degree-mu covering.

This excludes the permutation realization of a pure cyclic Kummer covering
with all sheets missing at t=0 (whose algebra is C[z,z^{-1},u], t=z^m).
That source also has nonconstant units and is not the polynomial plane.
It does NOT exclude a Kummer constituent in the trace-zero quotient.

If a meridian permutation on mu sheets has c cycles, its eigenvalue-1
multiplicity in the trace-zero permutation representation is c-1. If a
nontrivial cycle coexists with a retained fixed sheet, c>=2. There is then
a nonzero eigenvalue-1 sector as well as the nontrivial Kummer sectors.
This is an exact local constraint, not a proof of nonzero global cohomology.
The constraint comes from actual retained sheets, not freely chosen labels.

## 4. A stronger non-Keller control: even fixed meridians can survive

Consider the finite ramified polynomial map

f:A2_(z,u) -> A2_(t,u),   t=z^3-3z.

The finite branch divisors are t=2 and t=-2. Their local sheet permutations
are transpositions of three sheets, each with one fixed sheet. The generic
monodromy is S3. The D-module finite direct image f_+ O contains the constant
O summand; its rank-2 complementary summand is the middle extension of the
standard S3 local system. It is regular holonomic, O-torsion-free, and has
finite monodromy. Compatibility of de Rham direct image with finite pushforward
and H^* DR(O_A2)=C shows the complementary summand is de Rham acyclic.

This control uses standard finite-direct-image/Riemann-Hilbert facts; it is
not an actual Keller source. It shows why fixed-point meridians alone cannot
repair the abstract acyclicity argument. Local torsion-freeness can also be
seen from the local decomposition into O and noninteger Kummer extensions.

The precise failed source adapter is

D_t z=1/(3z^2-3),

which does not preserve C[z,u]. The holonomic direct-image lattice is not
the polynomial source algebra with the stipulated commuting derivations.
Thus a new theorem must use this preservation/multiplication constraint or
the actual omitted-boundary extension, beyond generic monodromy and DR.

Literature read depth: no local matching D-module source located by filename
search. A primary-source discovery search located Etingof's lecture notes
https://math.mit.edu/~etingof/dmodwien.pdf and the paper 'D-modules and finite
maps', arXiv:1811.06796. They were not downloaded or theorem-audited here;
no literature premise is promoted by this worker. Sections 1-3 and the
Kummer control are direct proofs, not dependent on that discovery search.

## Handoff

FIRST GAP: prove nonzero global de Rham cohomology from the actual etale
polynomial-algebra carrier and all omitted/retained boundary data. Neither
finite monodromy, torsion-freeness, middle extension, nor meridian fixed points
provides that implication abstractly.

SURVIVING CONDITIONAL SUFFIX: if S is finite over R, the Keller map is finite
etale, so the simply connected target forces mu=1. This does not prove
finiteness. If M were O-coherent with an integrable connection, its whole-space
acyclicity would force M=0; that coherence is also unproved.

NEXT DISTINCT ACTION: inspect the actual boundary extension of invariant
meridian sectors, using the normalization Y and open immersion X->Y. Establish
whether its specific non-middle-extension contributions have a globally
uncancellable cohomology class. Do not substitute a generic middle extension
or a finite ramified polynomial source for this adapter.
