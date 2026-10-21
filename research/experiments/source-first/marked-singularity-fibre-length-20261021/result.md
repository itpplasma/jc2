# Marked branch, fibre length, and the sharp support cone

Read base: 3d36234b3e951ed398cc4c7fac2bf6577b51497f.
Author reconstruction only; independent review and promotion belong to the controller.

## Frozen question and first gap

**VERIFIED scope.** One actual polynomial Keller pair in S=C[x,y], with the
same J(P,Q)=kappa in C*, its actual full normalization A of C[P,Q] in
C(x,y), and one actual affine missing prime E. In the specified source frame
v(x)=-M<0<a=v(y), a>M, d=gcd(M,a)>1, and e=a-M+1. Write
m=M/d, beta=a/d, C=beta-m>=1, so e=dC+1. The letter beta is the monomial
exponent; b below always means the correction ell-e*k.

**HYPOTHESIS initially tested.** Does the singularity of the whole curve at
gamma(0), proved in PR #38, imply singularity of its *selected analytic
branch*, hence ell>e and b>0? Singular whole curves can have only smooth
branches, so that implication needs an argument. The cheapest falsifier is
an immersed nodal parametrization, rather than another cusp calculation.

**VERIFIED preliminary finding.** PR #38 alone does not distinguish a node
from a singular individual branch. Its support-cone argument does extend to
formal equations of the selected branch. The extension and its consequences
are proved below; they do not exclude the sharp cusp controls.

## 1. The marked point belongs to the same normalization

**VERIFIED.** Use PR #38's exact rational chart, with beta*v0-m*u=1:

    t=x^beta*y^m-c,  s=x^u*y^v0,  Z=t^d/s,
    x=(c+t)^v0*t^(-M)*Z^m,
    y=(c+t)^(-u)*t^a*Z^(-beta),
    dx wedge dy=-(c+t)^(v0-u-1)*t^(dC)*Z^(-C-1) dt wedge dZ.

Here c!=0, v_E(t)=1, C(E)=C(z), z=res_E Z, and
p(z)=res_E P, q(z)=res_E Q are polynomials. At least one is nonconstant,
since E maps finitely onto a curve. The integral closure of C[p,q] in C(z)
is C[z]: z is integral over any nonconstant p (or q), and C[z] is normal.
Consequently E^nu=A1_z and z=0 is an actual finite point of E^nu over
gamma(0). Write xi for its image in Y=Spec A. No point of another
normalizer, or a point at infinity of E^nu, is being substituted.

**VERIFIED conventions.** Let B0 be the selected reduced analytic branch
of Gamma at gamma(0), k the local degree E^nu -> Gamma^nu there, and

    ell=dim_C O_(Y,xi)/(P-p(0),Q-q(0)),  b=ell-e*k.

The archived actual-plane boundary and local conservation inputs give
b>=0. They retain all other branches and retained sheets of this same map.

## 2. The selected branch is singular: formal support-cone extension

**VERIFIED lemma.** For any G in S with v_E(G)>=0, its chart expansion
G=sum_(n>=0) t^n G_n(z) satisfies

    G_n(z) in z^(-floor(n/d))*C[z].                         (1)

This is precisely PR #38's monomial-support calculation. It has the following
additional consequence: (1), with C[[z]] in place of C[z], also holds for
every formal target expression g(P-p(0),Q-q(0)).

**VERIFIED proof of the extension.** Put

    D=C[[t,z,s]]/(z*s-t^d),  s=t^d/z.

The support bounds embed both P-p(0) and Q-q(0) in the maximal ideal
(t,z,s) of D. Indeed, a term t^n z^j with j<0 becomes
t^(n+dj)*s^(-j), with n+dj>=0; terms with j>=0 are already regular.
The original polynomial has only finitely many z-exponents, and its
(c+t)-unit factors have formal power-series expansions, so this is a
well-defined element of D. Formal substitution of g is therefore defined
in the complete local ring D. Its image in C((z))[[t]] obeys (1): in a
monomial t^i z^j s^l, n=i+dl and the z-exponent j-l is at least
-floor(n/d). At a fixed n the coefficient is a z-adically convergent
series with this same pole bound. This also justifies the formal chain rule.

**VERIFIED theorem.** The selected branch B0 has multiplicity at least two.

**VERIFIED proof.** Translate gamma(0) to zero and factor the reduced global
equation h of Gamma in C[[U,V]] into its distinct branch equations. Exactly
one irreducible factor g vanishes identically on (p(z)-p(0),q(z)-q(0)); it
defines B0. Every other factor is nonzero as an element of C[[z]], and
therefore is a t-adic unit in C((z))[[t]]. Since v_E(h(P,Q))=e, we have

    g(P-p(0),Q-q(0))=t^e g_e(z)+O(t^(e+1)),
    0!=g_e(z) in z^(-C)*C[[z]],                            (2)

because floor(e/d)=C for d>1. For T=P the t^(e-1) coefficient of
dT wedge d(g(P,Q)) is -e*p'(z)*g_e(z), of pole order at most C.
The same coefficient, by the same pair and same Jacobian, is

    -kappa*c^(v0-u-1)*z^(-C-1)*g_V(p(z)-p(0),q(z)-q(0)).  (3)

For T=Q use -g_U instead. Thus both g_U(0,0) and g_V(0,0) must vanish;
otherwise (3) has pole order C+1 whereas (2)'s side has pole order at
most C. An irreducible reduced formal plane branch is smooth precisely
when at least one of these partials is nonzero. Hence B0 is singular.
Only J=kappa+O(t) was used; the theorem also applies to the non-Keller
constant-residue hosts. It is stronger than singularity of the whole curve.

## 3. Exact adapter consequences on an actual Keller source

**VERIFIED archived inputs.** At archive c63b7036:

* C_20260923_R4_OREVKOV_52_SMOOTH_BRANCH_ADAPTER and its proof/review
  identify the Stein factor of the resolution of the original plane Keller
  map with the SAME full normalizer Y. At any point xi on E, including a
  singular Y point, ell=e implies that the selected image branch is smooth.
  Orevkov's generic multiplicity is e, not e times the global residue degree.
  There is no degree-three or degree-eleven assumption in this adapter.
* C_20260923_ZERO_CORRECTION_CYCLIC_GERM and docs/zero-correction-cyclic-germs.md,
  with its review, assume the actual plane source, the full finite normalizer,
  the actual boundary separation/local conservation, and the endpoint-chain
  resolution supplied by Orevkov. They prove b=0 implies a smooth cyclic fold
  (u,w)->(u^e,w), in particular k=1, ell=e, and a smooth selected branch.
  They allow arbitrary e, singular Y, and other target branches. They are
  not theorems about arbitrary finite normal surfaces.

**VERIFIED applicability.** All source, field, finite-normalizer and prime
markings here are exactly those hypotheses. Section 1 locates the actual xi;
Section 2 supplies singularity of its selected branch, which was the missing
pointwise input. The adapters do not require that ell=e or b=0 already be
known: their contrapositives exclude those equalities at xi.

**VERIFIED consequence.** On an actual Keller pair at this point,

    b>=1,  ell>=e*k+1>=e+1,  ell!=e.                     (4)

PR #38's whole-curve singularity by itself does not imply (4). The branch
extension is essential. No missing prime is assumed to have e>1 in general;
here e=dC+1>1 follows from this particular sharp-layer hypothesis.

**VERIFIED plane-specific step.** The support calculation uses the whole
two-dimensional volume dx wedge dy and the two-generator rational torus
chart. The archived adapter additionally uses resolution of the ORIGINAL
plane at infinity into endpoint chains, its cyclic local complement, and
the knot group of a singular plane branch. The normal double cover
w^2=U^3-V^2 has ell=e=2,k=1,b=0 and a cuspidal image: it lacks that
actual-plane endpoint input and is not excluded. Neither argument is a
dimension-free claim.

## 4. Further bounds and exact countercontrols

### 4.1 The sharp chart identifies the actual local normalizer

**VERIFIED additional conclusion.** The point xi is a cyclic quotient
singularity of type A_(d-1), with local pair

    (Y,E,xi)^an = ({z*s=t^d}, {t=s=0}, 0).               (5)

This is an identification on the same full normalization, not a declaration
that an auxiliary surface is the source.

**VERIFIED proof.** Work algebraically first, with c+t invertible. The exact
unimodular chart expresses each source polynomial G as a finite sum

    G=sum_k s^k g_k(t),  g_k(t) in C[t,(c+t)^(-1)].

After substituting s=t^d/Z, distinct k give distinct Laurent powers of Z.
Thus v_E(G)>=0 implies ord_t(g_k)+dk>=0 separately for every k. For k<0,
write g_k=t^(-dk)*a_k(t); then s^k g_k=Z^(-k)*a_k(t).
Consequently P,Q are REGULAR in the algebraic surface
D0={z*s=t^d}, near its origin. Their values there are p(0),q(0).
D0 is normal: it is the invariant ring for

    t=alpha*beta, z=alpha^d, s=beta^d,
    (alpha,beta)->(zeta*alpha,zeta^(-1)*beta).

Its complement of E0={t=s=0} is s!=0. This is precisely the original
source torus chart c+t!=0, s!=0, via
x=(c+t)^v0*s^(-m), y=(c+t)^(-u)*s^beta. On this open the map has the
same nonzero Jacobian kappa, hence no contracted curve. A curve through
the origin contracted by (P,Q) would therefore have to be E0; but the
restriction (p(z),q(z)) is nonconstant. There is no positive-dimensional
local fibre. Shrink to a quasi-finite neighborhood of the origin.

The finite form of Zariski's main theorem now embeds this normal
neighborhood openly in the normalization of the target in its function
field C(t,z)=C(x,y), which is exactly Y. The divisor E0 has the fixed
valuation v_E, and z=0 is the point identified in Section 1. This proves
(5), including its analytic local ring. Other components of the full
normalizer are not removed or replaced. In particular Y is singular at xi
for d>1; ZC gives b>=1 also directly from this fact.

**VERIFIED scope.** A non-Keller host with v_E(J-kappa)>0 has J regular
in this same chart and J(0)=kappa: a positive-t-order term in (1) is in
(t,z,s). Hence J is a local unit after shrinking, and the same local
identification works for those hosts. Global critical curves away from
this neighborhood remain present. The proof therefore supplies no
global-Keller-only contradiction.

### 4.2 The C=1 bound is already archived

**VERIFIED archived consequence, not a novelty claim.** On the smooth
degree-d cover of (5), the pulled-back outputs satisfy the complete identity

    J_(alpha,beta)(P,Q)
       =d*kappa*(c+alpha*beta)^(v0-u-1)*beta^(dC).       (6)

The only lifted ramification axis is beta=0. When C=1, e=d+1 and all
hypotheses of archived R30_Y2_MAXIMAL_CYCLIC_INDEX_BOUND, local Theorem 1
in maximal-cyclic-boundary-and-index-four-budget.md, apply, with g=d.
Its checked invariant-coordinate/resonance calculation gives an integer r>=2:

    branch Puiseux pair (r,dr-1), k=1,
    ell=dr>=2d, b=d(r-1)-1>=d-1.                       (7)

The finite map, actual quotient, smooth lifted axis, index e=g+1, and
absence of other ramification have now all been checked at xi. Its global
Euler-budget corollaries are not needed here. For C>1 its hypothesis
e=g+1 FAILS, and substituting d for e-1 in that theorem would be invalid.

**VERIFIED notation warning.** A_20260923_CYCLIC_CHART_LOCAL_SURPLUS uses
the letter b for m_branch*(e-1)*k-ell+1. That is a different quantity
from this task's b=ell-e*k. Its formula cannot be copied with these
symbols unchanged. Its packet is included in the archive receipts for
exactly this reason.

### 4.3 Sharp cusp hosts and the absence of a bound by d alone

**VERIFIED controls.** The PR #38 companion residue-curve packet constructs
polynomial non-Keller pairs with the actual full-normalization prime, the
sharp chart, and J=1 to any prescribed finite t-order. Its formal local
pair, with N=dC, q=pN-C and A=C*binom(q/p,N)!=0, is

    P=z^p+phi(t),
    Q=A^(-1)*sum_(j=0)^N binom(q/p,j)*phi(t)^j*z^(q-pj),
    phi^N*phi'=t^N*(1+t)^(v0-u-1).

These are convergent local functions on (5): each negative z-power has
nonnegative remaining t-exponent after z*s=t^d. This gives (6) EXACTLY
locally. It is neither an exact global polynomial Keller pair nor a
counterexample to the target. The packet's polynomialization realizes
each finite approximation in the literal original C[x,y].

**VERIFIED fibre-length calculation for these germs.** Take phi=t first;
the analytic change phi=t*unit does not change the following orders.
Put f=gcd(p,C), assume p>C (sufficient to have A!=0), and set r=p/f.
The selected branch has primitive orders

    (r, q/f)=(p/f,(dpC-C)/f), k=f.

Eliminating P gives t=-z^p. The relation of (5) becomes
z*(s-(-1)^d*z^(dp-1))=0. On its z=0 component, Q has order C in s.
On its other component, Q has order q in z: its leading coefficient is

    A^(-1)*sum_(j=0)^N (-1)^j binom(q/p,j)
       =(-1)^(N+1)/q != 0.

Additivity of intersection multiplicity with these two reduced components
therefore gives

    ell=C+q=dpC, b=dpC-(dC+1)*f.                       (8)

For the volume-corrected phi the same unit changes leave the two orders
and the displayed leading coefficient unchanged. The literal polynomial
approximations used by the checker have higher-order errors on both
components, so the same LOCAL fibre lengths hold. These are lengths in
the actual finite germ just identified; there is no mixing of normalizers.

**VERIFIED exact examples (all non-Keller polynomial controls).**

| d | C | e | primitive branch orders | k | ell | b |
|---|---|---|---|---|---|---|
| 2 | 1 | 3 | (2,3) | 1 | 4 | 1 |
| 3 | 1 | 4 | (2,5) | 1 | 6 | 2 |
| 2 | 1 | 3 | (5,9) | 1 | 10 | 7 |
| 2 | 2 | 5 | (2,7) | 2 | 16 | 6 |
| 2 | 2 | 5 | (3,10) | 1 | 12 | 7 |

The first example also has an independent exact Groebner fibre calculation:
(t+z^2,(8/3)z^3+4tz+s,zs-t^2) has quotient C[z]/(z^4).
The smooth cover has Jacobian 2*beta^2. It is the smallest example of
positive correction paying for a singular marked branch, not an obstruction.

**VERIFIED limitation of local bounds.** With fixed d>=2 and C>=1, choose
p=r*C for any r>=2. Then f=C and the branch multiplicity is exactly r.
Thus these exact local-J germs and arbitrary-finite-order polynomial hosts
have unbounded multiplicity even at fixed d AND e. At d=3,C=1,r=2 the
multiplicity is smaller than d. Hence neither multiplicity<=d nor
multiplicity>=d follows from this local information. This does not refute
a proposed bound using the exact GLOBAL polynomial Keller identity.
The universal bound proved here is multiplicity>=2, with (7) in the
already archived C=1 subcase.

## 5. Archive comparison, surviving class, and the remaining gap

**VERIFIED archive search.** Before claiming an exclusion I searched the
live docs/proof-graph.yaml and c63b7036:docs/proof-graph.yaml, then read the
exact archived adapter proofs/reviews and the relevant maximal-cyclic,
local-surplus, node-sheet-cost, and boundary-map-rigidity packets using
git show. sources.json records hashes and matching node IDs. The two
adapters are credited in Section 3. The entire C=1 classification (7)
is equivalent to the archived maximal-cyclic local theorem once (5)
is supplied, and is NOT claimed as new. The archived node-sheet-cost
theorem starts at a smooth unramified normalizer point over an ordinary
node; it neither identifies this sharp marked point nor excludes it by
that argument. The boundary-map-rigidity packet's additional root-chart
and global residue hypotheses are not used here.
No live or archived node found states the sharp marked-branch extension
for all C, or the sharp-chart identification (5). This is a repository
comparison, not a literature-priority certification.

**VERIFIED BEFORE.** Relative to PR #38's singular marked whole-curve
condition and the inspected archived adapters at their exact scopes,
the C>1 conditions still permit the formal
marked profile (M,a,e)=(2,6,5), with gamma(0) an ordinary node, its
selected branch smooth, k=1, ell=5,b=0, and xi smooth on Y. The smooth
cyclic-fold local model is compatible with the archived zero-correction
adapter; singularity of the whole target curve can come from another
normalization point. This is an abstract previously admitted profile,
not a claimed realization by a Keller pair. Extra nonproper components
are allowed: no whole-complement cyclic hypothesis is imposed.

**VERIFIED AFTER / verdict: NEW RESTRICTION (author-checked).** Every sharp
noncoprime marked point has a singular SELECTED branch and the actual
A_(d-1) normalizer germ (5); in particular b>=1 and ell>=e*k+1.
The preceding node/smooth-selected-branch profile is excluded, as is any
all-smooth-branch collision at the sharp marking. This shrinks the stated
marked surviving class beyond PR #38's whole-curve singularity alone.
The numerical triples (M,a,e) themselves are unchanged. No restriction
at an unmarked point, or acceptance/promotion by independent review, is
claimed. Source shears x->x+F(y) preserve the pole M in this mixed frame;
y->y+G(x) with nonconstant G destroys its positive valuation. No rational
torus change in this proof is presented as a lawful polynomial source
automorphism or as a pole-reducing coordinate change.

**HYPOTHESIS / first unproved implication left.** The exact SAME global
polynomial identity J(P,Q)=kappa forces a further constraint inconsistent
with the remaining singular selected branches and their positive local
correction. The chart and archived adapters do not prove this. A finite
jet cannot supply it: the cusp hosts satisfy every prescribed finite
Keller order, and even the local analytic exact-J problem is compatible.
There is no proof here of ell=e, b=0, an upper bound on branch multiplicity
depending only on d, a restriction f|C for every Keller source, exclusion
of every sharp numerical layer, or JC2.

**VERIFIED recommended next step.** Independently reconstruct Sections 2
and 4.1 at the frozen actual-source hypotheses. If accepted, bank precisely
the singular-selected-branch/A_(d-1) marking and (4), credit (7) to the
archive, and continue only with a proposed global use of J=kappa that the
explicit positive-correction cusp hosts fail. Increasing their finite jet
depth is not such an input.

## 6. Execution and diagnostics

**VERIFIED.** check.py uses exact SymPy rational arithmetic and independent
positive, negative and deliberately mutated controls. It checks the cusp
wedges, source polynomialization, target normal orders, local fibre lengths,
the ordinary-node distinction, the hostile normal double cover, a genuine
composed-shear automorphism and all four inverse identities. checks.json
records all 82 passing outcomes; freeze.json pins scripts, inputs and outputs.
The universal arguments are the proofs above, not extrapolation from the
finite checks. No model, subagent, cluster, Git mutation, or write outside
the owned directory was used.

**VERIFIED diagnostics.** The initial ls of the not-yet-created owned path
failed because that path did not exist (shell line naming this directory);
mkdir created it. An overbroad initial read was output-truncated, so the
required packets were reread in bounded selections. Neither event was
interpreted as mathematical evidence. No checker assertion failed.
