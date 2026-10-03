# Finite residual cover: discriminant persistence and the obstruction to descent

2026-10-03. AUTHOR ARGUMENT / COMPLETED COMPARISON ATTEMPT.
Independent mathematical reconstruction NOT RUN. Unrestricted JC2 remains OPEN.
Read base: `d697b931be574742f23a3859fc31cda8d452ae6f`.
Consumer: `B0_NEW_GLOBAL_INPUT`. This is a controller investigation explicitly
requested by the user, not a dispatched worker or an acceptance of the pending
failure-synthesis/ramification-dictionary review gates.

## 0. Quantified result and limit

For every actual complex polynomial plane Keller pair, form the finite
normalization and pull it back along the ORIGINAL source map. The diagonal
splits off globally, leaving a finite normal residual algebra of rank mu-1.
Its trace defect is exactly the pulled-back original trace defect and its
discriminant ideal is unchanged by removal of the diagonal sheet.

For mu>1 the residual algebra is necessarily ramified. On the complete cusp
normalizations, a two-sheet comparison instead AMPLIFIES the marked finite
ramification. These facts do not give the wanted nonpositive upper law.

The companion source fibre product need not be a plane. More precisely, if a
target divisor has r retained geometric sheets, its defining polynomial becomes
a nonconstant unit on every nonempty component of the ordered k-source
configuration for k>r. Thus the apparent rank decrease does not define a lawful
minimum-Keller-counterexample descent.

This packet gives the actual comparison maps, the all-index ramification
formula, an exact cubic control, and a source-scope obstruction. It does not
remove a universal JC2 quantifier. The algebraic ingredients are classical;
no literature-priority claim is made. See `pivot.md` for a different proposed
source-filtered construction, not another assumed symmetry/vanishing theorem.

## 1. Actual source and the finite, normal algebra

Keep R=C[P,Q] inside S=C[x,y], K=Frac(R), L=Frac(S), and mu=[L:K].
The Jacobian is kappa in C*. Let A be the integral closure of R in L,
Y=Spec(A), X=Spec(S), and j:X->Y the original open immersion. The finite
map pi:Y->Spec(R) restricts to the etale F:X->Spec(R).

A is finite locally free of rank mu over R. Locally this follows because a
normal surface is Cohen-Macaulay, the target is regular, finite maps have
zero-dimensional fibres, and miracle flatness applies. No global smoothness
of Y is assumed. The exact external hypothesis is Stacks tag 00R4.

Set

    E = A tensor_R S,      m:E -> S,  a tensor s |-> a*s.

E is finite locally free of rank mu over S. It is NORMAL: A->E is the base
change of the etale R->S, and normality is preserved by etale maps (025P,
or the smooth ascent lemma 033C). This is not true for arbitrary ramified
base change; Section 6 gives an explicit failure.

The section sigma:X->Spec(E) corresponding to m is closed, since Spec(E)->X
is finite and separated. It is also open. Indeed it lies in the open
X x_R X inside Y x_R X, and there it is the diagonal of the etale map F.
The diagonal is an open immersion. Consequently there is a unique integral
idempotent epsilon of E cutting out sigma(X), and a canonical decomposition

    E = S x C,        C=(1-epsilon)E,       rank_S C=mu-1.       (1)

C is a finite normal S-algebra, possibly a product of normal domains.
For mu=1 it is the zero algebra (the empty residual scheme). Nothing asserts
that any component has rational function field, a plane source open, or
constant units on its etale source open.

This differs from the earlier diagonal packet: that packet constructed the
Bezoutian idempotent in S tensor_R S, a generally NONFINITE S-algebra. Here E
is genuinely finite. On their common source open the two idempotents agree,
by their identical diagonal/off-diagonal values. This agreement is not a
claim that S tensor_R S is finite.

## 2. Exact trace-defect comparison, not a quotient derivation

For any finite locally free generically etale algebra H over a domain B,
let H^vee=Hom_B(H,B), embedded in its total generic algebra by the trace,
and Q_H=coker[H -> H^vee]. For A this is the existing A^vee/A.

Flat base change along R->S and finite projectivity give

    Q_E = Q_A tensor_R S.

The product decomposition (1) makes the trace pairing the ORTHOGONAL sum
of the rank-one pairing (1) on S and the trace pairing on C. Hence

    Q_C ~= (A^vee/A) tensor_R S,                              (2)
    disc(C/S) = disc(A/R)*S                                  (3)

as modules and discriminant IDEALS, respectively. This retains possible
point-level information in Q_A; it is not just equality of generic cycles.
It does not assert Q_C=IT or place derivations on any quotient.

Proof of (3): the trace pairing commutes with base change, and the determinant
of an orthogonal block (1) contributes the unit ideal. No monogenic basis or
Galois hypothesis is used. Since Pic(R)=Pic(S)=0 the ideals may be represented
by polynomials. With compatible trivializations,

    Delta_C = nonzero_constant * Delta_A(P,Q).                 (4)

An arbitrary choice of a LOCAL algebra basis can introduce square units;
Section 6 checks one explicitly. Equality of polynomials must not be claimed
without the corresponding determinant-line trivialization.

### Discriminant cannot disappear on the whole polynomial source

P,Q are algebraically independent. A nonconstant Delta_A in R therefore has
nonconstant pullback Delta_A(P,Q), and this is not a unit of C[x,y]. Thus

    C/S etale  <=>  A/R etale.                                (5)

The criterion is the finite locally free discriminant criterion (0BJF).
If A/R is etale, its connected complex finite cover of C^2 has degree one;
normality then gives R=A=S. Therefore for a hypothetical noninverse pair
mu>1, C is ramified despite having smaller rank mu-1.

As a check, mu=2 is impossible: a unital finite locally free rank-one algebra
over S is S itself, so C would be etale. This only recovers a familiar
low-degree consequence; it is not advertised as new JC2 progress.

### Retained and missing markings

Every irreducible target divisor D=(h=0) has a retained prime: h(P,Q) is
nonconstant and has a zero divisor in the original plane; etaleness forbids
contraction of a source curve to a point. Each such component dominates D
and is reduced. This is the existing retained-prime lemma, not a new claim.
Write r_D>=1 for the generic number of retained geometric points above D.
After splitting residue fields, list all indices e_1,...,e_N above D,
repeating the index of a prime E exactly f_E times. Retained entries are 1;
omitted entries equal to 1 are explicitly NOT relabelled retained. Then

    sum_i e_i=mu,  k_D=sum_i(e_i-1),
    k_D=sum_(omitted E over D)(e_E-1)f_E.

For each retained source prime over D, (3) has exponent k_D there, since
h(P,Q) vanishes simply on that prime. The full original branch defect is
present in the finite residual cover over retained source points.

## 3. Complete two-sheet ramification comparison

Choose ONE centre satisfying the existing minimum-RNS lower-bound and clean
contact hypotheses. No later change of centre is made. Let Cbar be the disjoint
union of complete source-cusp normalizations and z:Cbar->P1 their finite map,
of total degree mu. This uses the actual normalization of the full cusp
Q_c^r-beta^r P_c^s, not selected factors.

Let Cbar[2] be the normalization of Cbar x_P1 Cbar after removing the diagonal
GENERIC components. Let q:Cbar[2]->Cbar be first projection. It is finite of
rank mu-1 over every component of Cbar. Non-normal crossing models must be
normalized here, unlike the already normal source-etale base change in Section 1.

At ANY target value with geometric ramification indices e_1,...,e_N, put

    Phi(e) = sum_(i,j) (e_j-gcd(e_i,e_j))
           = N*mu - sum_(i,j) gcd(e_i,e_j).                   (6)

This is the total relative ramification of q above that value.

Local proof: after completion and splitting residues a pair of branches is
u^(e_i)=v^(e_j). Its normalization has g=gcd(e_i,e_j) branches. On each,
u=w^(e_j/g), so the first projection has ramification e_j/g. The total
contribution is g*(e_j/g-1)=e_j-g. When i=j, every such branch is unramified
for q; removing its diagonal component subtracts zero ramification. All
residue copies and all off-diagonal equal-index branches remain accounted for.

Independent permutation derivation: inertia on ordered unequal pairs has
sum_(i,j)gcd(e_i,e_j)-N cycles. Its defect minus (mu-1) times the original
cycle defect mu-N is exactly (6). This also handles disconnected covers.

Every summand in (6) is nonnegative. Each RETAINED first entry e_i=1
contributes sum_j(e_j-1)=k_D. Hence

    Phi(e_D) >= r_D*k_D >= k_D.                              (7)

At the same clean cusp contact, each D is met d_D times. Therefore

    R_[2],fin = sum_D d_D*Phi(e_D)
              >= sum_D d_D*r_D*k_D
              >= R_fin > 0                                 (8)

on the hypothetical minimum counterexample. This is a uniform comparison,
not the wanted opposite inequality. It shows why deleting a diagonal sheet
does NOT decrease the aggregate marked ramification.

The full infinity correction is not dropped. If G_j and k_j are the sums
of genera and numbers of components of Cbar and Cbar[2], respectively, then

    2G_2-2k_2 = (mu-1)*(2G_1-2k_1)
                + R_[2],fin + R_[2],infinity,                (9)

where R_[2],infinity is (6) on the complete infinity fibre. At the fully
retained cusp origin all e_i=1 and Phi=0. Formula (9) permits increasing
genus; no genus upper bound or sign follows from it.

## 4. Exact source-scope obstruction to iterating the rank decrease

Let U_k be the scheme of ordered k DISTINCT source points with the same F-image,
2<=k<=mu. It is a clopen part of the k-fold source fibre product, hence affine,
smooth, and etale over X by first projection. Every nonempty connected component
is dominant over X. For k=2, U_2 is the dense source open inside Spec(C).

Suppose an irreducible target divisor D has generic retained count r_D.
For every closed point c in D, #F^(-1)(c)<=r_D: disjoint local inverse
neighbourhoods at any retained points persist near c, and meet the generic
stratum of the irreducible D. This is a statement about retained points, not
about missing normalizer points or unlabelled inertia fixed points.

If k>r_D, U_k has no point over D. The regular function

    h(P(x_1,y_1),Q(x_1,y_1))

is therefore nowhere zero on U_k and is a unit of its coordinate ring.
It is nonconstant on each component, because first projection is dominant.
Thus NO component of U_k can be an affine plane, or even a variety with only
constant units. In particular, a singleton retained fibre r_D=1 obstructs
plane-source descent already at U_2.

If a noninverse Keller source exists, there is a nonproper divisorial component
and r_D<mu there. Some configuration stage k<=mu must therefore develop these
nonconstant units. The whole-plane assumption is not inherited through the
ordered-sheet tower. This is a conditional necessary restriction on ACTUAL
hypothetical Keller sources, not a fabricated counterexample.

Neither lower rank nor normality identifies C or U_2 with another polynomial
Keller source. The degree drop in (1) is not a counterexample-preserving move.
A valid minimum-counterexample descent would need a new source-realization
proof and must address this unit obstruction rather than ignore it.

## 5. Exact cubic control: the comparison survives and genus increases

Use the repository's full-J localized source, keeping it distinct from a plane:

    h(t)=t^3-3t, h'=3(t^2-1),
    S'=C[t,(t^2-1)^(-1),y], P=h(t), Q=y/h'(t), J=1.

Its normalizer is A'=C[t,Q]. It has retained sheets over EVERY target divisor.
The two branch divisors P=+/-2 each have one retained and one index-two missing
prime. Thus the retained-prime condition alone is insufficient for a plane.

After base change, split the cubic by its diagonal root t:

    h(v)-h(t)=(v-t)*(v^2+t*v+t^2-3),
    C'=S'[v]/(v^2+t*v+t^2-3).

The diagonal idempotent is (v^2+t*v+t^2-3)/h'(t), regular precisely on the
localized source. Direct computation gives

    disc_v(h(v)-h(t)) = h'(t)^2 * 3(4-t^2),
    disc(C'/S') = 3(4-t^2).

The factor h'(t)^2 is a square UNIT of S'. The residual is still ramified at
t=+/-2, where its two roots coalesce at the missing second-sheet values v=-/+1.
On the two-source open one also inverts v^2-1; its norm is

    Norm(v^2-1)=(t^2-4)*(t^2-1).

Thus t^2-4 becomes a nonconstant unit on that open, exactly as Section 4 predicts.

The complete cusp pullback is E:z^2=t^3-3t, an elliptic curve mapping to P1_z
with degree 3, four finite index-two points and one index-three point at infinity.
The residual double cover of E has discriminant 3(4-t^2), hence four simple
branch points and no infinity ramification. It is connected because this
function has odd valuations at the four branch points. Riemann-Hurwitz gives
genus 3, not genus zero. For the ordered-pair degree-six map to P1_z, finite
ramification is 12 and infinity ramification is 4, yielding the same genus 3.

This tests all finite and infinity terms of (8)-(9) on one exact source.
It does NOT refute a theorem using full plane polynomiality: the localization
and its nonconstant units are explicit.

## 6. Two additional falsifiers

A. For the whole-plane but non-Keller map (t^2,y), the base-changed algebra
C[t,y,v]/(v^2-t^2) is not normal, and the diagonal meets the other sheet at t=0.
Its generic idempotent (v+t)/(2t) has a pole. Normalizing gives two copies of
C[t,y], whose discriminant is a unit, whereas the unnormalized discriminant
is 4t^2. One cannot normalize an arbitrary base change and then assert (3).
Absence of RETAINED ramification was used in proving normality and global splitting.

B. For the full-J Kummer source (t^n,y/(n*t^(n-1))) on D(t), every residual
sheet splits etale after source base change, and the target branch discriminant
P^(n-1) becomes a unit. This source omits the target divisor P=0 altogether.
It lacks both whole-plane polynomiality and the retained-prime property.
It pinpoints the unit/codimension-one condition needed for discriminant persistence.

Cubic control A' above shows that persistence plus a retained prime everywhere
STILL does not imply inversion. The controls are never combined into a synthetic
Keller source.

## 7. Disposition and pivot

Before: no explicit new comparison was supplied by the architecture synthesis.
After: a finite global residual algebra, exact trace-defect isomorphism, complete
ramification comparison, and source-configuration unit obstruction are written.
They show persistence/amplification, not disappearance, of the ramification.

The proposed rank-drop/discriminant mechanism STOPS here. It does not supply
the desired B0 comparison-to-upper-law implication and must not accept
B0_REVIEW_MAP_COUPLED_COMPARISON or unlock the sign consumer. The separate review
of this packet may accept only its stated comparison and obstruction scope.
No fresh independent mathematical review has run.

The pivot is to marked, degree-filtered source syzygies BEFORE saturation at
infinity, rather than to another trace total, symmetry selector or configuration
rank count. `pivot.md` gives an explicit homogeneous Jacobian presentation and
the precise marked conductor target. Its affine/saturated identities are starting
facts, not the missing estimate; no new proof edge is claimed until a bounded
lifting inequality is actually obtained.

`verify.py` uses exact QQ matrices, rational identities and independent ordered-pair
orbit enumeration. It checks classical local formulas and explicit controls, not
all complex Keller sources. No numerical/modular/cutoff inference proves a theorem.
