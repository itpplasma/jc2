# Partial repetitions: complete affine regularity and a triangular exclusion

2 October 2026. Exact genuine narrowing; arbitrary all-positive field remains
open. Controller promotion requires fresh independent review. No shared state,
commits, pushes, hosts, clusters, finite profiles, or degree cutoff used.

## Frozen inputs

Base: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full `git diff --binary HEAD` SHA-256 at read freeze:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(the tracked patch was empty). Untracked inputs read, exact SHA-256:

- whole-multiple-fibers.md in source-global-sol-20261002/euler-family:
  `e56eaab133272ce3d52b139c4b4cd9f3998669159735e0ca08d8ac31764dbb39`.
- sol-20261002-orbifold-fibers.md in that directory:
  `c8fd4a9c6ed2422778d1c76f15d0ccd5a3eab6c1faa6598a9f0b0048bbcabe5d`.
- sol-20261002-all-positive-proof.md in that directory:
  `fb0a52c7a3b99c501a957bb1b33c00f968e7783e4b7712a59003a8903659a383`.
- sol-20261002-critical-scheme.md in this directory:
  `8482617ecde86eb5e5dc6ef626eef57c4dd0e5c8d386c1c4957bf01d828be6b0`.

Tracked mathematical contract read:
`9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
The proofs below are elementary local analysis and exact polynomial algebra
in characteristic zero. No external theorem or literature adapter is imported.
A local literature filename search preceded consideration of global topology;
no additional literature theorem was needed for the actual result.

## 1. What the complete saturated critical scheme does prove

Let E be a polynomial field with div(E)=c=r+s, a finite nonempty zero set,
and every zero nondegenerate with eigenvalues r,s, where 1<r<s are coprime.
Let H=F/G be any nonconstant rational invariant in reduced form. Assume
B={F=G=0}=Z(E), as proved in the supplied whole-fiber packet. Put X=C2\B.

PROPOSITION. Every COMPLETE reduced fiber of H:X->P1 is smooth, and its
irreducible components are pairwise disjoint in X. For every component D of
multiplicity m, dH has exactly divisorial multiplicity m-1 along D and no
additional isolated critical points in X. The analogous statement at infinity
uses the target uniformizer 1/H; infinity is retained, not omitted.

Proof. At any p in X a holomorphic flowbox gives E=partial_u and transverse
coordinate v. A local target coordinate for H is a holomorphic invariant
h(v). It is nonconstant, because local constancy of the rational function
would imply global constancy. If its fiber through p has multiplicity m,
then h(v)-h(v0)=(v-v0)^m times a unit. Its reduced germ is therefore the
single smooth germ v=v0. Differentiation gives precisely m-1 as the
critical-divisor order. There is no intersection or residual critical point
in this local description. Apply the same argument at every p and every
target value, with 1/H when needed. QED.

In particular the singular points of each complete reduced affine polynomial
member are supported in B. Their basepoint singularities have NOT been
removed from the global problem; the assertion concerns their complement.
If W=(G F_y-F G_y,F G_x-G F_x), d=gcd(W_1,W_2), and E=lambda W/d,
then the complete residual saturated zero scheme has ideal (A,B_vector).
Its length is exactly |B| because all zeros are nondegenerate. This does
not constrain the multiplicities of distinct disjoint special components.

The precise failed next implication is:

    reduced fibers smooth/disjoint outside B
      => all components of each complete fiber have equal multiplicity.

The left side is already established. The implication is not a local
flowbox statement and requires a further global source interaction.

## 2. Exact control for the failed local-to-whole implication

On the whole plane take H=x^2(1+xy), G=1. Its pencil field and saturation are

    W=(x^3,-2x-3x^2 y)=x E0,
    E0=(x^2,-2-3xy),       div(E0)=-x.

E0 has no zeros. The complete zero member consists of x=0, multiplicity 2,
and xy+1=0, multiplicity 1. Both are smooth and disjoint in C2. For t!=0,
the complete fiber is the connected curve x!=0, y=(t-x^2)/x^3, isomorphic
to C*. Thus H is primitive. The infinity member is EMPTY since G=1; it is
explicitly retained as empty, not substituted by an invented component.

This is not a counterexample to the requested all-positive theorem. It drops
constant divergence and the nonempty base/zero condition. It proves that
primitive connectedness, complete affine saturation, and reduced-fiber
regularity alone do not eliminate a partially repeated member. No inference
about the full all-positive conjunction is made from this control.

## 3. Unbounded theorem for every field preserving a polynomial coordinate

THEOREM. Suppose, in polynomial coordinates x,y on C2, the field has

    E=A(x) partial_x + ((c-A'(x))y+C(x)) partial_y,
    c=r+s,

where A,C have arbitrary degrees. Assume a nonconstant rational first
integral, a finite nonempty zero set, and every zero nondegenerate with
positive eigenvalues r,s as above. Then E is polynomially conjugate to
r u partial_u+s v partial_v (possibly exchanging u,v). It has exactly
one zero. For any primitive rational first integral, precisely two complete
members are whole multiple fibers with multiplicities r,s; every other
member is reduced and irreducible. No partial repeated member exists.

This applies whenever E preserves a polynomial coordinate, meaning E(x)
is a polynomial in x. Constant divergence forces the displayed form of
the y coefficient; a polynomial coordinate change has constant Jacobian
and preserves constant divergence. Preservation of a polynomial coordinate
is an EXTRA hypothesis, not an implication proved for the arbitrary field.

Proof, including roots that might fail to produce zeros:

A cannot be a nonzero constant, since then E has no zero. It cannot vanish
identically, since then its zero set is the infinite graph cy+C(x)=0.
Thus A is nonconstant. If a is a multiple root, A'(a)=0 and c-A'(a)=c!=0,
so (a,-C(a)/c) is an actual zero with a zero eigenvalue, contradiction.
Hence all roots of A are simple.

For a simple root a put alpha=A'(a), beta=c-alpha. If beta!=0, the unique
zero on x=a is (a,-C(a)/beta), with triangular derivative matrix and
eigenvalues alpha,beta. The all-positive hypothesis implies alpha in {r,s}.
The only possibly invisible root is beta=0, equivalently alpha=c.
If C(a)=0, the entire line x=a is zeros, contradiction. If C(a)!=0,
rational integrability itself excludes the root, as follows.

Set u=x-a and expand a putative rational invariant into C(y)((u)):

    H=u^n h_n(y)+higher u powers,   h_n in C(y)*.

Since A=cu+O(u^2), beta(u)=O(u), and C(u)=C(a)+O(u), the leading
coefficient of E(H)=0 is

    c n h_n+C(a) h_n'=0.

For n!=0 this requires the logarithmic derivative of a nonzero rational
function to be a nonzero constant, impossible (its behavior at y=infinity
already disproves this). For n=0 it forces h_0 constant. Subtract h_0;
if H is nonconstant, the next nonzero term has n>0 and gives the same
contradiction. The Laurent expansion embeds C(x,y), so H was constant.
This proves that every root of A really produces a positive nondegenerate
zero, rather than silently omitting roots of a polynomial.

If deg(A)>=2, the partial fraction identity for squarefree A is

    1/A(x)=sum_(A(a)=0) 1/(A'(a)(x-a)).

Comparing the coefficient of x^(-1) at infinity gives
sum_a 1/A'(a)=0. Every summand is the strictly positive real number 1/r
or 1/s, contradiction. This calculation retains infinity through its
residue; no finite-root count is transferred while ignoring that correction.
Therefore A=alpha(x-a), with {alpha,beta}={r,s}.

Set u=x-a, write C(a+u)=sum_k C_k u^k, and define the polynomial

    p(u)=sum_k C_k/(alpha k-beta) u^k.

Every denominator is nonzero: beta/alpha is not a nonnegative integer,
using coprimality and 1<r<s. The coordinate v=y-p(u) gives exactly
E=alpha u partial_u+beta v partial_v. This polynomial change has Jacobian
one. It proves the classification and the unique-zero assertion.

Finally set T=v^alpha/u^beta. Bezout's identity gives a complementary
Laurent monomial U with E(U)=U, so C(u,v)=C(T,U) and the rational invariant
field is exactly C(T). Write any invariant H=phi(T). If deg(phi)>1,
a generic value splits into deg(phi) distinct complete components
v^alpha-z_j u^beta=0; they meet only at the removed basepoint. Coprimality
makes each component irreducible. Thus generic connectedness of H forces
phi to be a Mobius transformation. Its two complete special members are
v^alpha and u^beta, of multiplicities alpha,beta. Every other complete
member is a reduced irreducible binomial. This retains all components,
the unique affine basepoint, and both special target values. QED.

## 4. Exact remaining block

For arbitrary E the complete reduced-fiber regularity is proved, but neither
uniform component multiplicities nor a single-basepoint bound follows from
that regularity and saturation. The triangular theorem supplies a genuine
unbounded subclass exclusion, including the additive term C(x) and the
otherwise invisible roots A'(a)=c. Its first missing adapter is that every
all-positive rationally integrable constant-divergence field preserves a
polynomial coordinate, or another global theorem replacing that hypothesis.
No such adapter, all-positive partial-repetition falsifier, completeness
bridge, or source-complete infinity inequality is supplied here.
