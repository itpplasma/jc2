# Independent reviews of the chris-wave author proofs — 13 September 2026

Controller integration record, subordinate to `PLAN.md`; not a dashboard.
Both candidates were produced by bounded Codex one-shots (gpt-6-astra, max
reasoning) from packets recorded in `chris-wave-handoff-20260913.md`, frozen
by SHA256, and reviewed by a different model lane with a freshly written
SymPy oracle. Full review texts and oracles are kept in the session scratch
directory; the verdicts, hashes and required repairs are recorded here.

## local-boundary-cusp-lemma.md

    candidate 54a44d98b4ba7c518daccebbf14db5fb96bdbaebad496026047579c8a8bd0bb6
    checker   3a47ae642b4286484dceef3901ee35c8720433d104bec7144a23b02389a32f3f
    reviewer  gpt-6-astra, max reasoning; 541 independent checks, 0 failures

Verdict: PASS for the finite-order cusp theorem and its degree-bounded
global consequences; FAIL only for the opening determinant-only wording,
which omitted the contracted-boundary alternative (f' and g' both
identically zero). Repair applied in the note: the standing hypothesis that
the boundary germ is nonconstant (finite h), automatic for monic f,g of
degrees p,q>=2. The reviewer also records that the strict bound
deg L<=deg d-1 needs the positive-row bound from depression of the full
r-polynomial, that the gcd divisibility holds with full multiplicities
(control: d=r^2, U=1, V=r, L=1+r, kappa=1 fails divisibility by r^2 with
remainder -2r), that the Puiseux pair concerns the branch from one source
point, and that local degree h+2 supplies no global properness.

Reviewer's summary table, verbatim:

| Candidate claim | Verdict | Exact domain and finding |
| --- | --- | --- |
| (1), first-row jet identity | PASS | For finite common derivative order \(h\), \(W+\kappa=2t^h(Cv-uD)\), including the full order-\(h\) condition. |
| (2), evaluated second Jacobian row | PASS | Correct signs; no second-row value is assumed nonzero or zero. |
| (3), evaluated third Jacobian row | PASS | Correct signs; fourth rows disappear upon evaluation at the common derivative zero. |
| (4), consecutive boundary orders | PASS | For finite \(h\), suitable independent linear coordinates have orders \(h+1,h+2\). |
| (5), derivative in local source coordinates | PASS | The coordinate Jacobian and the factor relating \(w\) to \(u-\phi(t)\) are units. |
| (6), integral description and local degree | PASS | For finite \(h\), this gives a finite germ of degree \(h+2\); global finiteness is unnecessary. |
| (7), polynomial multiplier | PASS | With the nonzero monic gcd \(d\) and coprime reduced derivatives, Bezout gives a polynomial \(L\). |
| (8), polynomial row-1 identity | PASS | The sign, factor 2, full multiplicities, and gcd consequences are correct. |
| (9), multiplier degree bound | PASS | Requires \(D_0\ge1\) and the displayed bound \(\deg F_1\le p-2\). For \(D_0=0\), the conclusion is \(L=0\). Monicity alone is insufficient. |
| (10), sharp polynomial family | PASS | For centered monic \(d\), \(D_0\ge1\), \(p=D_0+1\), \(q=D_0+2\), and \(\lambda\ne0\), the full determinant and stated degree bounds hold. |

The unnumbered finite-order restrictions, Puiseux pair, tangent intersection, higher-row jets, cusp-order count, and noncomposition obstruction also **PASS** under their stated nonconstant-boundary and degree assumptions. The assertion that the determinant alone makes every common derivative zero a finite-degree cusp **FAILS** unless finite \(h\), or equivalently a nonconstant boundary germ, is made explicit.

**First invalid bridge and repair.** The unrestricted passage from “\(f'(a)=g'(a)=0\)” to a factorization

\[
f'=t^h u,\qquad g'=t^h v,\qquad h<\infty,\qquad
\min(\operatorname{ord}u,\operatorname{ord}v)=0
\]

is not automatic. Take

\[
F=w,\qquad G=7rw.
\]

Then \(J_{r,w}(F,G)=-7w\), while \(f=g=0\). Every boundary point is a common derivative zero, both derivative orders are infinite, and the local fiber ideal is

\[
(w,7rw)=(w).
\]

The local algebra is infinite dimensional. There is no image curve branch, Puiseux pair, or finite local degree. Also, \(\gcd(0,0)=0\) cannot be normalized to a monic divisor.

A complete replacement under the original determinant hyp

## squarefree-cubic-leading-data-d4.md

    candidate b7b289244c59d79d515b49b8736e0994b1c4cc6337ad2bc094d74a58886aff7b
    reviewer  gpt-5.6-sol, medium reasoning; fresh oracle deriving every row
              from the multiplicities

Verdict, verbatim:

## Overall verdict

**VERDICT: PASS.** At the expressly bounded scope of squarefree cubic leading
data with \(d=4\) and the reviewed necessary conditions, the classification is
exhaustive and exact: three minimal-\(h=2\) strata and ten minimal-\(h=4\)
strata survive. All normal forms and discriminants are correct. The valid
conditional suffix is only that these 13 strata remain candidates for the
unresolved cusp/global compatibility problem; no unrestricted JC2 conclusion
follows.

## descent-versus-boundary-cusp.md

    candidate d476f3f6bb3e0b057995f1441931fbee46fccbc36ad506b2ff8d6593cae6a542
    reviewer  gpt-5.6-sol, medium reasoning; fresh oracle, all checks pass;
              supplied checker 307 checks, 0 failures

Verdict: REPAIR, then PASS. Claims (1)-(6) (diagonal descent equations,
second-row solution, thin-family critical point, (4,6) boundary-family
exclusion, the W_N control, the local ring equality) pass at their literal
triple-root-chart scope. Claim (7), the statement of the unsupported
implication, was corrected: the diagonal system (D) and its degree budget
belong to the triple-root chart ring and are not transported to the
squarefree leading stratum, which needs its own descent and
coefficient-cover conditions. Repair applied in the note. Reviewer's
section, verbatim:

### 7. T3 and the nonclaims: FAIL AS WRITTEN; exact scope repair available

For the literal triple-root chart, the first unsupported implication is
correctly identified as

    full diagonal descent (D)
      + every Jacobian row
      + the fixed finite r/w-degree and leading budget
      ==> d=gcd(f',g') is constant

or, equivalently at the first-row stage, that there is no nonconstant `d`
compatible with

    d | kappa+L^2(U'V-UV')

and all remaining equations. The second-row parameter `T`, every higher row,
and every zero stratum must remain. The finite-jet controls prove why failure
of the bare term `lambda*w` to descend cannot supply this implication.

The wording becomes invalid at the parenthetical “(and for the squarefree
leading data).” System (D) is the descent system of the triple-root chart
ring

    A=C[r,rw,w(c+rw),w^2(c+rw)].

The candidate itself correctly notes earlier that squarefree cubic leading
data have nonconstant leading coefficients and a different
coefficient-cover/descent problem. Therefore (D), and the literal degree
budget derived from this `A`, cannot simply be transported to that stratum.
This is a scope mismatch, not a discovered contradiction in the triple-root
argument.

**Exact repair:** replace the opening of T3 by

> For arbitrary residual `p,q` in the literal triple-root chart, the first
> unsupported implication is (D) + all Jacobian rows + the prescribed finite
> degree/leading budget `=> d` is constant.

Then add separately, if desired:

> The squarefree leading stratum has an analogous open immersion problem,
> but its correct chart-specific descent and coefficient-cover conditions
> have not been formulated or solved here.

After that edit, all listed nonclaims are accurate: no T2 pair is produced;
no complete Keller lifting is obtained from a finite jet; no general
squarefree, arbitrary-cusp-divisor, fixed-degree-pair, or residual-sector
theorem is proved; and neither the chart controls nor local-ring equality
give an original plane Keller counterexample.

## Nonclaims

Neither review promotes any node beyond its stated scope. The cusp lemma
excludes no cusp; the classification excludes no stratum. The missing input
for every cuspidal stratum remains a GLOBAL argument through the complete
polynomials: descent adds no local condition at the cusp and finite jets
cannot decide it (descent-versus-boundary-cusp.md). JC2 is OPEN.

## gcd16-corner-normalization-and-controls.md

Lane R7, gpt-5.6-sol (medium), adversarial mode, fresh oracle
`review_oracle.py` (36 independent exact checks, SymPy 1.14), frozen inputs
candidate `46cc980f484238dc198cc15a9ddd02e2dfc1354f7b17ff1703573d45326078b5`,
dictionary `7a528b6fb1e4f0a1cf520f7174ceb862bbbc05f662745dda28c2a07aab7bb732`,
checker `f8e21116e172b38f0f99833e8bac9c520c2c781a23aa0706bcb4e01fc1b0c475`.

**Verdict: PASS at the candidate's explicitly conditional and nonterminal
scope.** Per claim: (1) degree dictionary A0=(4,12), (N,M)=(16m,16n),
gcd 16, and the minimality distinction (GGV minimize the degree gcd, the
repository the ordinary degree sum) PASS; the available quotation of
Corollary 7.13 lacks its quantified introduction, complete hypotheses and
normalization, and membership in L^(1) is Laurent polynomiality, not
original-plane polynomiality; the GGHV torus substitution X=u^(-1), Y=u^4 v
has Jacobian -u^2 and does not repair this. (2) Literal faces force
[x^p]P=y^(3p) and, at the finite-cubic scope, C=y^3: PASS, conditional.
(3) Opposite restrictions theta=4, res(xy^4)=lambda0, v(R)=-v(y), the
trace-forced place over the cluster, ell<=(p-3)b, and the norm budget
sum_B b_B d_B k_B<=2 with Q-polar points correctly excluded from the finite
norm numerator: PASS, conditional. (4) Composition control (H^2+1,H^3+1):
both polygons, both face powers, terminal residues (T^2+1,T^3+1), Jacobian
zero: PASS. (5) The (32,48) control: degrees, faces, two-chart descent,
integrality over C[x,r] via z^3+z^2-xr^2=0 and (xy)^2=x(z+1), gcd(f',g')=r,
C(f,g)=C(r), no proper right factor (checked at r=1), L=1, full row-one
congruence with kappa=-108, first determinant failure at w^2 with
coefficient -1683/8 recomputed independently, and nonconstant original
Jacobian (values at (0,0) and (1,0) differ): PASS. (6) Bridge and
nonclaims: PASS.

**First unsupported implication (outside the asserted claims):** gcd(deg P,
deg Q)=16, or a literal cubic d=4 model, does not yet imply that both quoted
GGV faces hold in the same literal cubic coordinates. Repair requires a
theorem with (i) the full hypotheses and quantifiers of Corollary 7.13,
(ii) applicability to every gcd-minimal B=16 Keller pair including the
standardness conditions, (iii) transformations preserving polynomiality,
constant Jacobian and ordinary degrees, (iv) an explicit identification of
the transformed standard coordinates with the literal cubic chart including
both boundary divisors and the cubic/effective-root data, (v) coverage of
the active-gcd and zero-coefficient strata. Even then the
full-determinant/global cusp bridge remains open. Caveats: literature
claims were audited against the frozen calibration note, not against newly
fetched papers; the norm budget uses the finite-target-prime interpretation.

## two-ended-dictionary-and-global-budget.md

Lane R6, gpt-5.6-sol (medium), adversarial mode, fresh oracle
`review_oracle.py` (independent ramification-two germ family for 0<=H<=8,
both Type I chart calculations, all five mu/Hurwitz rows, residue-degree
factorizations, the opposite-boundary count and the retained
extra-ramification witness; SymPy 1.14), frozen inputs dictionary
`bee4c899c8d52e26b158d1ec6bc93640e229f5a05cc1712541073ea6304e33e9`,
assembled identities
`9c6b1659588a705bf467611c11b855ed8e1a7d6dbf8235e928676d4a51c210f6`,
checker `7011a28ba2ec4f1c5f88b97a5b32d9889296a96ef0d164b424c43b735189749e`.
The seven requested source notes were byte-identical between the author's
base b48be23 and the reviewed checkout cb041d4.

**Verdict: PASS at the candidate's stated bounded scope; first bad bridge in
the candidate: none.** Per claim: (1) source-place/boundary dictionary
rho=e+ord_t(partial_s y)>=e-h+1>=2 (the leading polar coefficient is
constant because P(0,y) is nonconstant; the rational control P=xy^2,
Q=-1/y shows the hypothesis is needed) and the Nguyen adapter
delta_i=(p/g)m_i, f_E m_i=ell_E, M_i=(d/g)m_i with cover degrees retained:
PASS. (2) Stratum-wise lower bounds on mu for the triple-root cubic and
both g=2, Delta=2 types including zero strata: PASS. (3) N_int=0 and
N_opp<=alpha*d-1 at the pure-leading-x-edge scope with q>p, p not dividing
q (a cubic without the pure edge must retain N_int): PASS. (4) The
H=deg gcd(f',g') correction via the primitive-residue lemma and the open
embedding of the smooth chart line into the actual finite normalization X,
with no use of N=X: PASS. (5) Assembled budget, Hurwitz and Picard
identities mu=1+W0+Wplus+B, mu+T+2G=2+R0+Rplus, rank Pic^0=N+ninf-nu-1>=0,
sum_b q_b D_b=mu, with T (geometric polar points) and ninf (closed points
over C(P)) kept distinct: PASS, conditional on the AUTHOR PROOF inputs.

**The two failed contradiction bridges are exactly the candidate's:**
f*M=(d/g)*ell is a product identity, and ell=1 gives f=1, m=1, M=d/g; the
cubic Hurwitz identity mu=p+2+Rplus-T-2G gives mu<=p+2 only after
Rplus<=T+2G, and the integer witness (p,mu,T,G,Rplus)=(12,17,3,8,22) shows
the identities alone allow mu>p+2 (arithmetic consistency, not geometric
realizability). Reopening condition: an independent restriction forcing
f>=2, or a proof of Rplus<=T+2G (in particular Rplus=0) from actual
opposite-boundary geometry. Unnecessary dependency: finiteness of the
auxiliary two-chart surface N. Caveats: the normalization budget and
generic-fibre Picard identities remain AUTHOR PROOF inputs composed at the
interfaces, not re-proved; Nguyen's theorem was not re-fetched; the cubic
row is the triple-root pure-edge model; point corrections on
ramification-three and ramification-five lines, opposite first-dependent
coefficients, opposite cover indices and nu_P are not determined.

## type-one-pole-exclusion-moving-chart.md

Lane R5, gpt-6-astra (max), adversarial mode, fresh oracle
`review_oracle.py` (90 independent exact checks, SymPy 1.14: residue
reconstruction [T^-3]Z=-(1/3)[z^-1]calP^(3/p) verified by truncated
composition, (p,q)=(8,12),(12,20), arbitrary later moving coefficients, both
Jacobian normalizations, all named controls), frozen inputs candidate
`0432218d97a8d59ca5877caf367170ae61f99e21766fcb3e122e82a14ba20266`,
checker `dc6abc330f3717908fd3f4afe610c80e3bc72f3c39ca579784eb5ce318056d36`;
both banked source notes byte-identical to their versions at b48be23.

**Verdict: PASS at the stated Type I scope, relative to the two banked
source theorems; first invalid bridge: none; exact repair: none required.**
Per claim: (1) polynomial chart, monicity, initial forms and valuation
normalization PASS: for fixed z_0 the path x=t^4(c+z_0 t), y=t^-2 is an
algebraic Puiseux source path, the finite Laurent substitution gives
calP in C[t,z] with calP(0,z)=(z^2+a)^N by a polynomial-identity argument
(no uniform convergence needed), the generic chart induces a valuation of
C(x,y) with v(x)=4, v(y)=-2, v(r)=-1 and residue field C(z^2), monicity
comes from the unconditional pure edges [x^p]P=y^(3p), [x^q]Q=y^(3q), and
the zero-t Jacobian row gives calQ_0=(z^2+a)^M without squarefreeness.
(2) Weighted Jacobian t*J-p*calP*calQ_z+q*calP_z*calQ=2kappa t^(p+q+3)
PASS. (3) Monic inverse over C[t] and complete-tail resonance PASS: the
coefficient of t^L T^(q-L) is annihilated, only the constant t-coefficient
of Z_T contributes, no stratum removed. (4) Z_T(0,T)=1+a/(2T^2)+3a^2/(8T^4)
+..., resonant equation 0=-3kappa a^2/(4p), hence a=0: PASS. (5)
Laurent-derivative reconstruction in the original chart, factor two from
w=t^2, depressed formula rho_3=(p-3)u^2/(2p^2)-s_4/p: PASS. (6) Type II
resonance neutral (Z(0,T)=T+cT^-1+0T^-2+0T^-3, [z^-1]sqrt(H_II)=0): PASS for
this resonance only. (7) Composition, automorphism, rational, regular-cusp,
r->r+e/w and low-row S=r^2+a/w controls survive at their scopes: PASS.
Distinctions to preserve: constant algebraic paths versus the generic
function-field valuation; unconditional pure edges for monicity.
Nonclaims: the result excludes only the Type I nonzero pole; immersion and
a Keller reduction on the cuspidal a=0 stratum are not proved; Type II and
JC2 remain OPEN.

## escaping-divisor-kummer-specialization-obstruction.md

Lane R8, gpt-5.6-sol (medium), adversarial mode, fresh oracle
`review_oracle.py` (reconstructs (T1), the detector pole, the (T4) support
inequalities, J(P0,Q0)=1, (C2)-(C6), regularity over s=0, [U_box]_+=r^6,
all four inverse compositions for representative B1 and A40 bases), frozen
inputs candidate
`f49c8737ca1cc9de7c26ff680ef46594b00fd5ad78cd7e054b2a01486fd4de30`,
checker `35e5421580a0040840f11ad93026a085cf5483e7323337201b54521a0151c70a`.

**Verdict: PASS at the candidate's stated obstruction-and-scope level;
first bad bridge in the candidate: none.** Per claim: (1) geometric generic
fibre lemma PASS, with the scope that "no boundary-budget contribution"
means none created directly by the affine Kummer pole, not a theorem about
every future global correspondence; (2) translation transport PASS
(b_q=a_q; b_(-p)=a_(-p) because binom(n,n+1)=0; the detector's top
contribution a_q prod_(j<K)(p+q-jp)/p^K Y_a^(p+q-Kp) is nonzero with negative
exponent; the added monomial -a x^(p Delta) sits exactly on the marked
threshold and vanishes at x=0; C[P-a,Q]=C[P,Q]); (3) local model (T3) PASS
conditionally: it follows from the Nguyen adapter (E finite over the
P-line, since C[z] is finite over C[s]) and would be an unsupported premise
without it; (4) no-map theorem PASS (t-torsion versus t-torsion-free, also
for H_E/Y^N H_E; zero generic stalk at F for boundary-supported classes;
equivariant maps of mu_p-invariant data give no forbidden character; the
list of what is not excluded is accurate, and multiplication by tau_F is
tautological); (5) automatic nonvanishing PASS (deck character q mod p);
(6) rational control PASS (J(P0,Q0)=K'(r)/K'(r)=1 structurally; (C5), (C2),
(C3), (C6) recomputed; Q0 not polynomial since its numerator is -1 mod y;
[U_box]_+=r^6); (7) (GAP) and nonclaims PASS; B1 and A40 are not falsely
excluded. First unsupported programme bridge: (GAP), a global comparison
from horizontal marked boundary data to the nonzero affine Kummer character
with original-plane descent and a new vanishing, boundary or degree
consequence; a repair must define the correspondence, its module category
and equivariance, prove compatibility with the complete polynomial Q and the
source primitive, and derive a consequence failing on A40 and B1 for the
hypotheses they lack. Valid downstream suffix: generic-fibre base change
creates no infinity place, ordinary local specialization cannot move a
boundary principal part to the generic affine Kummer divisor, invariant
inputs give no forbidden character through equivariant local operations.

## ggv-literal-chart-corner-theorem.md

Lane R-A, gpt-6-astra (max), adversarial mode with the GGV v3 TeX and
text (hashes b4908fd5..., verified), fresh oracle `review_oracle.py`
written before opening the supplied checker (386 exact assertions:
exposed edges by half-plane enumeration, successor computation, formal
p-th roots, translations, all thirteen strata, explicit controls), frozen
inputs candidate
`31fe95b9bac5bc28aa5feba8de594fc8d93b74aad9d7e57d6c014c776d428d9e`,
checker `39d133c6d75a6463abc8cb1c2bc4c77beb1784720d9f212020236cbbed7c444b`.

**Verdict: PASS at the bounded literal-chart bridge.** Per claim: the
literal pair is an (m,n)-pair in L (v_(1,-1)(en_(1,0)P)=-2p<0, ratios m/n,
n>m>1 from p not dividing q) PASS; Proposition 5.20 standardizes this very
pair by one constant y-translation (its proof: phi=id if already
standard, else phi(x)=x, phi(y)=y+lambda) PASS; B-minimality holds
(gcd 16 and Corollary 6.6's B>=16) but is unnecessary PASS; Proposition
6.1(9) bounds the starting corner by 16 PASS; Theorem 7.11 applies with no
minimality, successor or Corollary 5.21 hypothesis and without algebraic
closure PASS; the corner (4,12), gamma=3 and Propositions 2.1(2), 6.4 and
5.16 force ell_(4,-1)(P)=x^m(xy^4-lambda_0)^(3m) PASS; the support
inequality 4i-j<=4m at i=p forces A_p(y+tau)=y^(3p) PASS; the literal
coefficient condition [x^p y^(3p-1)]P=0 forces tau=0 PASS (established in
the front-end sections 5-6: the y-translation removes b in
[y^(3p-1)]P=ax^(p-1)+bx^p, and the audited residue theorem gives the
whole-row identity; only the coefficient is needed); the weak signed strip
alone does not give the strict successor condition FAIL (correctly not
used), the unique monomial endpoint from the root-trace note section 4.2
equation (13) does PASS; both input corrections are right PASS; the GGV
normalization of Proposition 4.7 is affine with diagonal linear part at
the claimed scope PASS (optional second route); the thirteen squarefree
strata are excluded PASS; the conclusion requires an unaudited AUTHOR
PROOF premise: NO (the front-end's needed sections are recorded as
independently reviewed at hash 3ee6313e..., the root-trace note at
71c3556e...). The supplementary upper-face reconstruction (Corollary
7.2, Proposition 7.1, eta=(-2,1), the exponent 4m in (7.25) with GGV's
stray smaller powers being typographical) also PASS. Terminology
restriction recorded: the C of the thirteen strata is the horizontal
cubic (A_p^(1/p))_+ and must not be identified with the g=2 effective
root (P^(2/p))_+ of y-degree six. Nonclaims: the triple-root models, B!=16
and JC2 are not touched; a non-Keller control is never an (m,n)-pair.

## chart-system-two-three-certificate.md

Lane R-E, gpt-6-astra (max), adversarial mode, independent code (no
import of the supplied reproducer), frozen inputs candidate
`a4b6a08b621a2956c35a57784976277734529217a16668dcf12bdffe78fe1c62`,
reproducer `5a9c883696acb179991e2ca4384b47823770f9fbff85e72e84c76f9ca22861fc`.

**Verdict: PASS. First invalid step: none. Required repair: none.** The
frozen candidate proves that the finite literal-chart system at
(m,n)=(2,3) has no solution over C with kappa!=0. Per claim: (1) the
normalization c=lambda_0=1 by x=ab^3 X, y=Y/b with a^2=c lambda_0 is
legitimate (leading forms, triangular bounds, w-depths, descent
rw+c=ab(RW+1) and the determinant's form all preserved,
kappa_new=kappa a^(1-p-q)b^2!=0, no stratum lost); (2) the encoding is
exactly the chart system (index sets 42 and 85, seven and ten coefficients
fixed by the leading forms, deg_r F_j<=p-j literal and NOT the depressed
bound, which would wrongly exclude [r^7 w]F=-6; descent re-derived
independently from source-pole cancellation, ranks 9 and 18, free
dimensions 26 and 57; forced slices F6=r^2, [r]F5=2, F4(0)=1, G9=-r^3,
[r^2]G8=-3, [r]G7=-3, G6(0)=-1; all 180 matrix slots checked against fresh
differentiation); (3) the decomposition F=A^2+B is exhaustive including
at r=0; (4)-(6) the top-down conclusion, the identity
J(F,G)=(3/8)(J(B,C)-2J(A,Sigma)), the chain rows 4,3 -> R2=R1=0, rows 2,1
-> W=z constant nonzero, row 2 -> 3TT'=z impossible, and the
Nullstellensatz identity all re-derived; only nonzero constants and z
(after z!=0) are divided; (7) the reproducer runs and agrees; (8) the
higher-pair formulas P5, P7, Q3, Q4, Q5 confirmed by fresh polynomial
division and differentiation on symbolic cases with zero, constant and
nonconstant W. Terminology: "w-adic square root" means the polynomial part
of the square-root Laurent expansion at w=infinity with leading term
-rw^3. Scope: the fixed system and the stated higher-pair
parametrizations; not a re-audit of the corner theorem and no
unrestricted claim.

## chart-system-two-five-seven-certificates.md

Lane R-G, gpt-6-astra (max), adversarial mode, independent oracle built
from the recurrence j r^2 c_j = sum_i ((n+2)i/2 - j) f_i c_(j-i) for the
fractional power (no import of the supplied scripts), frozen inputs
candidate `468288a5652f25d16616368ef1dbfaa97b6f2941571199894e9a77bcb42c32fe`,
reproducer `d22f3c83b835a76669023d38a23f815d9625e2aa47fdca450a3a066b18627080`.

**Verdict: PASS. First invalid bridge: none. Required repair: none.**
Per claim: frozen residual formulas agree with independently reconstructed
polynomial parts and Jacobians; target translations and polynomial shifts
retain every parameter stratum (for n=5, F -> F+2lambda_3/5 leaves
lambda_1-3lambda_3^2/10; for n=7 the two lower constants transform by the
displayed cubic formulas) and the shift w -> w+r preserves the descent ring
itself; the rational Euler reduction including the shifted row-0 equation;
(2,5): constant W, polynomial alignment, degree-one product and quadratic
contradiction; (2,7): every coefficient elimination and separate zero
branch, both leading-form square arguments including nonvanishing of the
leading G, the quadratic completion with exhaustive even and odd
recurrences, the fact that a rational primitive of 1/M^2 for a cubic M
forces a triple root, and all three final pole-order comparisons; the
144-record replay (102 s) matches the independent evidence; all ten
numerators used for n=5,7 have only nonzero integer denominators. Scope:
the fixed systems at (2,5) and (2,7) under the literal-chart hypotheses;
nothing unrestricted.

## bridge-lemma-b-greater-than-20.md and uniform-chart-reduction-and-n5-witness.md

Opus review (controller-launched, 14 September), fresh oracle
`controller-uniform/review_oracle_bridge_opus.py` (75 checks, 0 failures);
full text in `controller-uniform/review-bridge-and-uniform-reduction-opus.md`.
All GGV citations verified against the v3 TeX (numbering offset noted).

**(A) bridge lemma: CONDITIONAL PASS.** Core sound: universal emptiness of
the d=4 chart systems gives B!=16 hence B>20 through a GGV
degree-gcd-minimal representative; the GGV B=16 polygon supplies every
chart input (rectangle, monomial (1,1) top form, unique strip endpoint,
[x^p]P=y^(3p), kappa_0=0 without the residue theorem, both faces,
ord_x y_i>-1); both descent routes are free of degree-sum minimality (the
integrality theorem forces P,Q in C[r,w] because C[r,w] is integrally
closed and the chart is birational). Three defects, repaired on 14
September: (A.10, material) the active-gcd sector g in {1,2} and the
exclusion of Type II were assumed without statement; now stated with the
Makar-Limanov exclusion as a quoted input; (A.3) the normalization is
re-attributed to Corollary 5.21 with Theorem 7.11 and Corollary 7.13;
(A.5) the y-translation clause is removed (it would destroy the (4,-1)
face). Evidence class after repair: PROVED HERE (conditional) relative to
GGV, Makar-Limanov, the audited g=1 integrality theorem and the
audited-AUTHOR-PROOF Type I pole exclusion.

**(B) uniform reduction: PASS.** The root-projection lemma is proved for
arbitrary m (the exchange of expansions is settled by
deg_t q_k<=3j-k/2); the high-row solution space is exactly
P_n+sum lambda_j P_j, confirmed by brute-force rank modulo 2^31-1 on the
full coefficient space for (2,3),(2,5),(2,7),(3,4),(3,5); the residual
rows are exactly w^0..w^(3m-2) with the closed formula; resonances at
3,6,..,3m-3, the index-6 kernel realized by a descended control; the n=5
witness verifies in every detail including both GGV faces and
J(F,G)=5r^2/8. Four presentational repairs recorded in the note header.

## alpha-greater-than-one-cover-chart-test.md and ggv-corner-tables-beyond-table-two.md

Opus review (controller-launched, 14 September), fresh oracle
`controller-uniform/review_oracle_wall_opus.py` (164 checks, 0 failures;
the GGV sieve validated by reproducing Tables 1 and 2 row for row);
full text in `controller-uniform/review-wall-test-and-corner-tables-opus.md`.

**Headline.** The two lanes disagreed on the (3,5) d-range; the corner
tables are right. The literal (3,5) chart is excluded at d=3, 4 and 5 and
the first surviving degree is d=6, A_0=(18,30), A_0'=(3,0),
R=x^3(xy^2-lambda)^15. The deciding step is neither the active-gcd
parity condition (the tables' own sentence blamed it, wrongly) nor any
minimality: it is whether GGV's corner package is applied only in the
literal coordinates (wall test) or also to the image under GGV's own
weight-(2,-1) map (x,y)=(X^2 Y, X^(-1)) from the proof of Proposition 6.9
(tables). At d=4 the Proposition 7.8(2) power test is silent (cover power
gcd(4,e_i)>=2 for every admissible partition), which is exactly why d=4
was the only disputed value; the transfer then forces the image's
(1,0)-face to be the monomial corner (4,12), impossible for
X^(4m)(Y^(r0)p(Y))^m with two root loci. Corroboration only: GGV's
unproved list of Remark 7.14 contains (5,20), (6,15), (6,30), (18,30)
and neither (9,15) nor (12,20) nor (15,25).

**Wall test.** Items 1, 2, 5 PASS and are independent of d (ord_w F=-3p/2
re-derived from the Type II support half-plane, with the compulsory
-4c^3 w^(-3) in the effective root); item 3's d=4 corner and item 4's
(2,3) Laurent systems are correct as conditionals but VACUOUS; the
summary's "chain divisibility excludes (9,15)" is a mislabel (the
Proposition 7.8(2) test excludes it). Two conditional inputs audited for
use only: r=x t^5 and ord_w G=-3q/2. Status: AUTHOR PROOF,
controller-reviewed, scope corrected; the blacklisted inference is
recorded in the note header.

**Corner tables.** PASS: every corner, direction, A_0', en(F), q_0, L,
face-root equation and chart weight re-derived, including both (1,5)
lower rows, the (3,5) d=6 face and its [F,R]=R certificate, the cubic
cover non-descent and the chart Jacobian -kappa w^(beta-2); the source
corrections (lambda_Q in (R existe), Theorem 7.6(8) in Corollary 7.10)
confirmed. Two write-up defects repaired: the reconciliation sentence,
and the unstated corner-chain reachability inequality
h_0(V-v)-rho_0(U-u)>0 plus the exclusion of the transformed corner
(4,12) at d=6, now stated in the note's addenda. The transfer is
Keller-preserving only for direction (2,-1), so the (1,4), (1,5) tables
rest on the plain sieve; the (1,5) rows (3,1,1), (2,2,1) were not
re-derived. Status: PROVED HERE with QUOTED-CHECKED input at the stated
scope. Naming warning: the repository's "d=4 corner" (the (1,3) chart,
A_0=(4,12), direction (4,-1)) is untouched; it was run as a hostile
control and survives exactly as GGV's Theorem 7.11 exception.

**Consequences applied.** PLAN section 3 H5 now starts at the d=6 corner;
section 4 T2's reconciliation item is closed; the one-problem note's
Laurent section carries the scope correction; both graph nodes updated.

## uniform-two-n-emptiness-author-proof.md (H1)

Opus review (controller-launched, 14 September), fresh oracle
`controller-uniform/review_oracle_uniform_two_n_opus.py` (397 checks, 0
failures, imports nothing from the lane); full text in
`controller-uniform/review-uniform-two-n-opus.md`. **PASS at the stated
scope; no invalid step found.** Re-derived: the normalization and the
shift w_old=w+r (a bijection on the 26 parameters, whose count is
confirmed independently as the exact solution space of the chart
conditions); Lemma S including the cubic-square consequence and all
twelve rows of the weight table in their load-bearing order; Lemma T by
direct differentiation for a general cubic and quadratic (formula (T)
confirmed) and the gcd step for k=2..6; the "three weights" coverage,
which holds because at each weight the support pins the leading cubic to
a one-parameter family with only the squarefree and triple-root strata;
the completion, the even/odd exhaustion and (O); residues forcing the
triple root in all three root strata; the exact pole orders
(n+1)(3-b_0)+1 versus 9-b_0 with every lower constant retained, equality
only at (n,b_0)=(5,2); the n=5, b_0=2 endgame strengthened to a Groebner
basis [1] over all six t-coefficients; n=9 confirmed by two independent
routes (one without (Q) or (O)); seven hostile controls fail exactly the
hypotheses they should, and the n=5 witness survives for the right
reason. Repairs required before promotion, all applied in the note
header: G1 (deg_F E<=(n-1)/2, load-bearing), G2, G3, the normal-form
correction E_1=rY (the proof gives W constant, not E_1=0), the checker
digest (post-freeze commits bce202a, a6b0cd9), the independent oracle
(the review's), and the uniform pole step beyond the n=7 specialization.
Status: PROVED HERE, scoped, independently audited. With the bridge lemma
this is half of B>20; H2 (general m) remains open. Final state of the
review (the agent was stopped by Chris after its last update, 01:36): the
exhaustiveness of the 26-parameter family is proved in both directions,
the w-adic square root of the general solution of the chart conditions
has exactly the supplied shape A=-rw^3+A_2w^2+A_1w+A_0 with B=F-A^2 of
w-degree at most 2 (14 checks, `review-uniform-two-n-logs/exhaust.log`);
the oracle logs are kept under `controller-uniform/review-uniform-two-n-logs/`.

## Technical package T5 (formal-ready extraction)

Opus, 14 September: `formal/identities/` (README, three identity files,
independent verifier, generators). Both reproducers replayed with
matching digests; 218 identities verified by expansion; the oracle steps
of the notes (Nullstellensatz cofactors, the (2,7) W3 Groebner step, the
25 elimination steps, the square completion) made explicit; 26 side
conditions listed as not expressible by expansion. No status promoted.

## finite-moment-coordinates-all-m.md and m3-weighted-collapse-and-pole-endgame.md (H2 at m=3)

Opus adversarial review (controller-launched, 14 September, 04:30), fresh
oracle importing nothing from the lane, 2544 exact checks in eleven parts
(`controller-uniform/review-m3-opus/`), full text
`controller-uniform/review-m3-collapse-endgame-opus.md`; both supplied
checkers replayed (275 identities; 130 checks; scalar input pass).
**No invalid step in either note.** Note 1: the product-rule identity, the
unit-triangular moment pairing with vanishing super-diagonal (m=2..12), the
triangular relation to the tails (m=3..9), the r-adic moments and the all-m
triple root (m=2..8), and the load-bearing m=2 exception; status PROVED
HERE at its scope. Note 2: the two-digit expansions and the whole weight
lattice; the "divide by the complete A" cascade (correct, and the warning
is exactly right); the operator multiplier -(2D+q_0)M'; the tied-case
identities; all 21 faces of the section 3 table rebuilt from the full form
in order, with L<2D, K<3D, L>=7/4/5 and the discriminants; A=rM+N and
deg_r F=5; the first-exposed-edge argument over all 255 subsets of the
r>=4 support; the n=5 lemma with the q>-D window (5a_w>6b_w); the
completion, the no-gap Wronskian lemma (43 (d,n) pairs), the pole cases for
all n<6000, every endgame identity and the Bezout certificate; end to end,
on concrete (A,B,C) at weight (3,2) the actual J(F,G) carries exactly the
predicted weight-25 (n=4) and weight-34 (n=5) obstruction and loses it on
the e=0 degeneration, so the lemmas are not vacuous. Hostile controls
respected (gcd(3,n)=1 is load-bearing: F=A^3+r^9 has a non-cube face at
(3,2) while J(F,F^2)=0; the m=2 n=5 witness is touched by no step; F in
C[A] survives every cut). Independent emptiness: the reviewer's own
Groebner basis of the collapsed (3,4) endgame (14 equations, 12 unknowns)
is the unit ideal, a third confirmation with note 2 section 5 and the
controller's msolve [-1]. Findings: (F1) the no-gap lemma replaces the
controller's numerical g_(n+1), g_(n+2)!=0 check (n<400) by a proof for
every n; (F2) section 1's "evaluated at r=0" is a misstatement (N_1=r^2
t_1), corrected in R7. Ten repairs R1..R10 recorded in the note header;
inherited inputs D1..D4 named. Status of note 2: PROVED HERE at the stated
scope, independently audited, conditional on D1..D4: the (3,4) and (3,5)
chart systems are empty with kappa!=0; the uniform endgame holds for every
n>3 coprime to 3 under r-collapse; r-collapse for n>=7 and m>=4 is open.
The full (3,4) msolve run was stopped by the controller after 3.3 hours at
59 GB without a result; it is not needed.


## Technical package T9 and the T1 msolve replays

Controller lane `chris`, 14 September 2026 (Opus agent, worktree branch
`chris`). Mechanical package: a converter, a howto, the T1 msolve replays and
bounded Nullstellensatz certificate attempts. No new mathematics, no status
promoted, nothing in PLAN section 2 touched. Everything here is
EXACT-COMPUTATION-SELF-AUDIT evidence: a finite computation on a fixed system
is a proof of that fixed system and of nothing else.

### 1. The converter

`controller-uniform/cas-pipeline/to_msolve.py` is the single entry point from
the saved coefficient systems `formal/m3/*.json` and from the collapsed
endgame family to msolve input files with INTEGER coefficients (denominators
cleared per polynomial, content divided out). `--verify` re-reads the written
file with `parse_ms_file`, a scanner that knows only the msolve grammar and
shares no data structure with the writer, and checks per polynomial:
integrality, content 1, support equality with the source, exact equality
`parsed = lambda * source` with `lambda` recomputed from the parsed data and
matched against the recorded multiplier, and agreement at random integer
points. The howto is `controller-uniform/cas-pipeline/cas-pipeline-howto.md`;
the expansion checker for certificates is
`controller-uniform/cas-pipeline/verify_cofactors.py` (SymPy ring arithmetic;
positive and negative control tested).

The collapsed family is rebuilt inside the converter from the definitions of
`s-coordinate-reduction.md` section 4, with the tails taken from the exact
multinomial expansion instead of a series call, independently of
`controller-uniform/collapsed_endgame_m3.py`. `--cross-check` compares the two
implementations generator by generator up to nonzero rational factors:
**n=4: 69 of 69 agree; n=5: 81 of 81 agree.** That is an
independent-implementation confirmation of the collapsed systems themselves,
not a re-run of the same code.

All six targets converted and verified (one core):

| target | gens | vars | bytes | convert + verify | SHA256 (char 0) |
|---|---|---|---|---|---|
| collapsed_m3n4 | 69 | 19 | 132125 | 0.5 s + 0.6 s | `3cdf1713..c634ce` |
| collapsed_m3n5 | 81 | 20 | 498237 | 1.7 s + 2.2 s | `778e8701..80fff4` |
| reduced_m3n4 | 91 | 35 | 123410 | 8.3 s + 1.0 s | `eb891cd9..6fb93e` |
| final_reduced_m3n4 | 84 | 32 | 123509 | 27.7 s + 4.6 s | `a8f2807f..72a2cd` |
| full_m3n4 | 168 | 62 | 1095141 | 325.5 s + 20.1 s | `4fe04d98..55c23d` |
| reduced_m3n5_formulas | 9 | 17 | 9992 | 0.4 s + 0.0 s | `80f4164e..9d29a5` |

`reduced_m3n5_formulas` is the row level of that file: the eight residual rows
in the abstract variables, with the coefficient budgets NOT imposed. The
budget-substituted target `reduced_m3n5` exists in the converter and was not
run here.

### 2. T1 msolve replay of the collapsed (3,4) and (3,5) systems

Fresh files from the converter, msolve 0.10.1, 8 threads, on the 32-core
94 GB machine while a second heavy msolve run of the lane used the rest.
Command lines, with `$CAS = research/general-pq-carry-20260911/controller-uniform/cas-pipeline`
and `$W = ~/data/jc2-scratch/m3/t9`:

    python3 $CAS/to_msolve.py collapsed_m3n4 --char 0     --out $W/collapsed_m3n4_Q.ms     --verify --cross-check
    python3 $CAS/to_msolve.py collapsed_m3n4 --char 32003 --out $W/collapsed_m3n4_32003.ms --verify --cross-check
    python3 $CAS/to_msolve.py collapsed_m3n5 --char 0     --out $W/collapsed_m3n5_Q.ms     --verify --cross-check
    python3 $CAS/to_msolve.py collapsed_m3n5 --char 32003 --out $W/collapsed_m3n5_32003.ms --verify --cross-check
    msolve -f $W/<file>.ms -t 8      -o <file>.solve.out      # solving mode
    msolve -f $W/<file>.ms -t 8 -g 2 -o <file>.out            # reduced basis

| system | char | bytes | mode | wall | output |
|---|---|---|---|---|---|
| collapsed (3,4), 69 gens, 19 vars | 0 | 132125 | solving | 6.45 s | `[-1]` |
| collapsed (3,4) | 0 | | `-g 2` | 6.70 s | basis of length 1, element `1` |
| collapsed (3,4) | 32003 | 132129 | solving | 5.77 s | `[-1]` |
| collapsed (3,4) | 32003 | | `-g 2` | 6.63 s | basis of length 1, element `1` |
| collapsed (3,5), 81 gens, 20 vars | 0 | 498237 | solving | 660.66 s | `[-1]` |
| collapsed (3,5) | 0 | | `-g 2` | 618.34 s | basis of length 1, element `1` |
| collapsed (3,5) | 32003 | 498241 | solving | 651.55 s | `[-1]` |
| collapsed (3,5) | 32003 | | `-g 2` | 603.13 s | basis of length 1, element `1` |

SHA256 of the inputs:

    3cdf17136b6aadfb1edee9685ced070f26852aa0d8dbeacdee4bc47d77c634ce  collapsed_m3n4_Q.ms
    41880188e8c2c92243170232987d5e6e4996bb790df9df596c833e6d44b012ad  collapsed_m3n4_32003.ms
    778e87018103ae6cb86aae0eab172b324c907d2ec7b4805ba67e67d31380fff4  collapsed_m3n5_Q.ms
    b28fbd09bf296fefe45357daba5c4e11cedf266ef3033cbd90be71daab70ca82  collapsed_m3n5_32003.ms

Both systems are the unit ideal in both characteristics and in both msolve
modes, on files rebuilt from the definition by a second implementation. One
correction to the controller's earlier timing remark: only (3,4) is a
seconds-long run; (3,5) takes about ten minutes at 8 threads, in either mode
and either characteristic.

What this is and is not. `[-1]`, equivalently the reduced basis `1`, says that
the fixed system in that file has no solution over the algebraic closure of
the field of that file. The 32003 runs are a necessary condition only and are
never quoted alone; the char-0 runs are the ones that speak about C. msolve
emits no cofactors, so a replay is a replay and not a certificate object.

### 3. Nullstellensatz cofactor certificates over Q

Target: cofactors `c_i` over Q with `sum c_i f_i = 1` for the collapsed (3,4)
system (69 generators, 19 variables) and the collapsed (3,5) system (81
generators, 20 variables). Each attempt was bounded to 45 minutes wall time
and at most 16 threads of this machine; every log is under
`~/data/jc2-scratch/m3/t9/`.

**Delivered.** A verified certificate exists for the reviewer's small
formulation of the same (3,4) endgame: the 14 equations in the 12 unknowns
`u0,u1,u2,v0..v3,H,alpha,t,kappa,lambda2` plus the two integration constants
that the independent review built from scratch
(`controller-uniform/review-m3-opus/oracle_part5b_n4_system.py`), with the
saturation `kappa*eta-1` appended: 15 generators, 15 variables, 541 bytes.
`controller-uniform/cas-pipeline/review_endgame_to_msolve.py` executes that
oracle up to the line finishing the system and writes its `eqs` list as msolve
input; msolve returns `[-1]`; Singular 4.4.1 `liftstd` over Q returns the unit
ideal as the constant `11222954799754635000` in 0.82 s wall, and its first
change-matrix column, divided by that constant, is the cofactor vector (15
cofactors, 12 of them nonzero, 34209 bytes). Verified in a different engine by
`controller-uniform/cas-pipeline/verify_cofactors.py` (SymPy 1.14.0 sparse ring
arithmetic over Q, exact expansion, no numerical evaluation):
`sum c_i f_i == 1`, 0.8 s. Both files are committed in
`formal/m3/certificates/` with their SHA256 and a README that states the
scope; the certificate covers that formulation, NOT the 69-generator system.

**Not delivered: the 69-generator and 81-generator collapsed systems.** Every
bounded attempt is below. None produced cofactors.

| attempt | system | method | bound | outcome |
|---|---|---|---|---|
| (a1) | collapsed (3,4), 69 gens | Singular `liftstd`, char 32003, `dp`, `option(redSB)` | 45 min | killed at 45 min, no output, RSS peak about 12.4 GB |
| (a2) | collapsed (3,4) | Singular `modStd` over Q, `system("--cpus",4)` | 45 min | killed at 2700.01 s, no output, four worker processes at about 5 GB each |
| (a3) | collapsed (3,4) | Singular `liftstd` over Q | 45 min | killed at 2700.00 s, no output, RSS about 6 GB |
| (a4) | collapsed (3,5), 81 gens | Singular `liftstd` over Q | 45 min | killed at 2700.00 s, no output, RSS about 5 GB |
| (b1) | collapsed (3,4) | Macaulay2 `gb(I, ChangeMatrix => true)` over QQ, `ulimit -v` 24 GB | 45 min | died at 232.97 s, "out of memory trying to allocate 96 bytes" |
| (b2) | collapsed (3,4) | the same with `ulimit -v` 32 GB | 45 min | died at 632.12 s, same message, RSS 26.5 GB |
| (b3) | collapsed (3,4) | Macaulay2 plain `gb` over QQ, no virtual-memory cap | 45 min | confirmation run only (no cofactors possible); stopped by hand at 1701.61 s with RSS 39.8 GB and growing, no output |
| (c1) | collapsed (3,4) | Macaulay matrix mod 2147483647, shifts of degree <= t, t = 0,1,2,3 | 45 min | complete: no unit at any t <= 3; 126.22 s total |
| (c2) | collapsed (3,4) | the same at t = 4, with cofactor tracking | 45 min | killed at 2700.00 s inside the degree-4 block at shift 4800 of 8855, rank 308680, no unit, about 15 GB |

Details of (c). Streaming sparse Gaussian elimination over F_p on the rows
`{m f_i : deg m <= t}`, pivoting by the largest monomial; `1` is in the row
space exactly when a row reduces to a constant. Sizes and ranks:

    t = 0:      69 rows,      5976 columns, rank     69, no unit,   0.0 s
    t = 1:    1380 rows,     64869 columns, rank   1354, no unit,   0.4 s
    t = 2:   14490 rows,    406082 columns, rank  13938, no unit,   6.2 s
    t = 3:  106260 rows,   1903210 columns, rank 100129, no unit, 117.3 s
    t = 4:  610995 rows (8855 shift monomials), killed at 2700 s at shift 4800 of 8855, rank 308680 (2615.8 s), no unit

The generator degrees are 2 (the saturation), 4 (one), 5 (thirty) and 6
(thirty-seven), so `t = 3` bounds `deg(c_i f_i)` by 9; msolve's F4 trace on
this system selects pairs at degrees 6, 7, 8 and above, which is consistent
with the certificate degree lying beyond the reach of a full Macaulay matrix
in 19 variables.

Two measured facts worth keeping.

* In Macaulay2 the change matrix, not the basis, is the obstruction. On the
  15-generator endgame system, plain `gb(I)` over QQ returns the basis `1` in
  0.19 s of CPU while `gb(I, ChangeMatrix => true)` on the same input did not
  finish in 600 s; Singular `liftstd` does the whole job there in 0.82 s.
  Macaulay2 also dies under `ulimit -v` far below its real footprint (the
  15-generator system died that way under a 12 GB cap), so the (b1), (b2)
  memory ceilings are a property of the harness, not a measurement of the
  system.
* Over Q, Singular's `liftstd` returns the unit ideal as a nonzero constant,
  not as `1`; the cofactor column must be divided by `leadcoef(J[1])`.

The second-machine attempt on the FULL (3,4) system (168 polynomials, 62
variables, `full_m3n4_Q.ms`, converted and verified here) was stopped by the
controller after 57 minutes at F4 degree 7 and 30 GB without a result; it is
not needed for the (3,4) exclusion.

Next route, decided by Chris and not attempted here: the certificates for the
69-generator and 81-generator systems are to be produced by triangular cascade
elimination in pole order, the structure the hand proof uses, not by a
Groebner basis over Q. Recorded as the open item of the howto, section 7. No
further whole-system `std`, `liftstd`, `modStd` or `ChangeMatrix` run on these
two systems.

### 4. Nonclaims

* Nothing here changes a status in PLAN section 2 or in an existing graph
  node. The (3,4) and (3,5) exclusions keep the status and the conditions
  recorded for `m3-weighted-collapse-and-pole-endgame.md`.
* The converter proves nothing about the systems; it proves that the msolve
  files are the stored systems.
* The verified certificate is a proof of the emptiness of one fixed
  15-generator system with `kappa != 0`, in characteristic 0. It is not a
  certificate for the 69-generator collapsed (3,4) system, and there is no
  certificate for the 81-generator (3,5) system.
* The collapsed systems are the endgame under r-collapse. Their emptiness is
  the endgame half of H2 at m=3 for n=4 and n=5 and says nothing about
  r-collapse itself, about n>=7, or about m>=4.
* A modular run (32003) is never quoted alone.
* New graph node: `t9-m3-cas-pipeline-and-endgame-certificate`, status
  EXACT-COMPUTATION-SELF-AUDIT. The proof map rebuilds with 0 errors and
  0 undefined references.

## ggv-family-literal-chart-opus-20260914.md (GGV family restriction on the literal chart)

14 September 2026. Author: Opus worker (packet ggv-family-literal-chart,
escalation of the Sonnet translation note, which failed review: log
`controller-uniform/reviews/ggv-sonnet.md`). Reviewer: GPT Luna, max
effort, log `controller-uniform/reviews/ggv-family-opus.md`, prompt
alongside. Verdict CONDITIONAL-PASS: no gap inside the scope; the
condition is that the terminal claim carries q>p, p not dividing q, K=C
and the audited corner and upper-face hypotheses (et1)-(et4) explicitly,
which the integration wrote into the terminal claim and before S5. The
reviewer's own oracle: the C4 control (m,n)=(2,3) has J(P,Q) nonconstant
(26 terms) and dies at the first Keller-dependent step; the Diophantine
step factors to 2n-3m+1 and gives (m,n)=(2j+1,3j+1) for all j; the
Abhyankar control refutes only unqualified perfect-power steps, none of
which occur (every such step is inside a cited theorem with [P,Q] in K^x
and gcd visible). Checker 51/51, 0.2 s. Result promoted to PROVED HERE at
the literal-chart scope (graph node direct-ggv-family-literal-chart); it
claims no existence or nonexistence of a family member.

## h2ii-general-m-endgame-opus-20260914.md (general-m leading-order endgame under r-collapse)

14 September 2026. Author: Opus worker (packet h2ii-general-m-endgame,
escalation of the Sonnet note, which failed review for its terminal claim
while its Lemma 1 (exact depression identity) and Lemma 2 (tied
coefficients nonzero for every m, n) were accepted as proved in full: log
`controller-uniform/reviews/h2ii-sonnet.md`). Reviewer: GPT Luna, max
effort, log `controller-uniform/reviews/h2ii-opus.md`. Verdict
CONDITIONAL-PASS under r-collapse, the audited root-projection, high-row
and finite-moment inputs, and the claim restricted to coprime m<n outside
the residual set R; one requested repair, the tied-weight integrality
bridge before (4.1) (a monomial of weighted degree W in the tied delta_i
has v-exponent lambda W, so a non-integer lambda W forces the local
homogeneous polynomial to vanish), inserted at integration. The
reviewer's own oracle: the right-hand-side pairing [u^1] of
(a/u+b) u^j (1+sum d_j u^(m-j))^(-j/m) equals b, a, 0 for j=1, 2, >=3 at
m=4,5,6; checker 79/79, 16 s. Result promoted to PROVED HERE at that
scope (graph node direct-h2ii-general-m-endgame-leading-order); the
equality-order endgame on R, which contains the gcd=16 family, stays
OPEN.

## ggv-b16-ode-opus-20260914.md (GGV (3.8), degree cascade and residue identity)

14 September 2026. Author: Opus worker (packet ggv-b16-ode). Reviewer: GPT
Luna, max effort, log `controller-uniform/reviews/ggv-ode-opus.md`. Verdict
CONDITIONAL-PASS as a result about the GGV-normalized subsystem (q1(0)=mu3,
q1'(0)=0, q1 monic, d>=2), d<=4 and the d=5, q4=0 charts as fixed exact
computations; accepted in full: the factorised form (E1), the corrected third
initial condition mu3 A''(0) = -6 mu1 (the reviewer's own residue
computation), the residue identity mu0 = mu2 A''(0)/6 and mu3 mu0 = -mu1 mu2
(E4), the all-d resonance argument (E5); the source's Section 3.1 example has
mu0 = 2 (source error confirmed). Scope repair (normalized subsystem, monicity
scaling, d=0,1 edge cases) applied at integration. Status stays OPEN: d=5 with
q4 != 0 (mod-p probe only), d=6, general d. Graph node
direct-ggv-b16-ode-cascade (status OPEN, checker gated as EXACT for the fixed
cases).

## delta-three-maximal-face-classification.md (Delta=3 face classification, audit)

14 September 2026. Author: MC-7 lane (Astra one-shot, 13 September).
Reviewer: GPT Luna, max effort, log
`controller-uniform/reviews/delta-three-audit.md`. Verdict CONDITIONAL-PASS
at face scope: the mixed-sign rational companion, the exact ODE, the
resonance exhaustion, the level relations, the corner equations and
multiplicity tables, the strict-slope application, the extension degree
[C(x,y):C(D,y)]=alpha and the birationality iff alpha=1 are proved in full;
the reviewer solved the mixed-face ODE identity from the definitions at
u=x^2 y^3, p=2 (A=-1/6, B=(7+I)/12, C=-1, J(F,tau)/F=1). First gap as the
note states it: polynomial descent of the transformed pair is not inferred
(and must not be). Checker 214/214, 4.4 s. Status promoted to PROVED HERE at
face scope (graph node direct-delta-three-face-classification); this
audits the polynomial-root premise of H4.

## h3-uniform-corner-residual-opus-20260914.md (R5(i)-(iii) for an alpha=1 corner with top form r w^b)

14 September 2026. Author: Opus worker (packet h3-uniform-corner-residual,
escalation of the Sonnet note, which failed review for its terminal claim
while its single-root theorem for 1/M^2, its chain-rule lemmas and the row
count max(m-1,b-1) were accepted: log `controller-uniform/reviews/h3-sonnet.md`).
Reviewer: GPT Luna, max effort, log `controller-uniform/reviews/h3-opus.md`.
Verdict CONDITIONAL-PASS for R5(i)-(iii) under H1 (descent), H2
(r-collapse), H3 (b <= m+n), a=1, b>=3, gcd(m,n)=1, kappa != 0: Lemma 1,
the Tschirnhausen/Jacobian formulas, the moment identity and Theorem A
(A_j' = -kappa M^{-j} sum binom(b-2,i) w^{b-2-i} u_{i+1-j}, hence A_j' = 0
for j >= b and A_{b-1}' = -kappa/M^{b-1}), Theorem B (two row regimes),
Theorem C restricted to q deg M >= 2, Corollary D (M = c (w-alpha)^b for
every b >= 3) proved in full; three textual repairs applied at integration
(the q deg M = 1 case of Theorem C split off, section 6's ceil corrected to
floor, the Sonnet review log now in the repository). The reviewer's own
oracle: the moment identity from the definitions at m=2, b=4, and the top
source -kappa/M^3 at b=4 extracted without the note's formula. Checker
105/105, 10.6 s. Status promoted to PROVED HERE at that scope (graph node
direct-h3-corner-residual-uniform); emptiness and the per-corner cascade
stay OPEN; the a > 1 section is descriptive only.

## h4-uniform-descent-support-opus-20260914.md (the descent ring of the adapted chart)

14 September 2026. Author: Opus worker (packet h4-uniform-descent-support,
escalation of the Sonnet note, review FAIL: log
`controller-uniform/reviews/h4-sonnet.md`), repaired in REPAIR mode after
the first review. Reviewer: GPT Luna, max effort, logs
`controller-uniform/reviews/h4-opus.md` (FAIL on citation scope: the
delta-three premise was unaudited, since audited at face scope; the g=1
stratum misread) and `h4-opus-repaired.md` (FAIL on two sentences of
wording/scope in sections 7 and 8, corrected at integration). Step ledger
of the re-review: Theorem 1 (C[x,y] ∩ C[r,w,w^-1] = C[x C_0(y), y], the
w-adic valuation, the divisor conditions), Theorem 2 (a Keller pair
descends only if C(y) = y^beta, C_0 | kappa), Theorem 3 (A = C[g_0..g_mu],
g_k = r w^k - [w^k B(1/w)]_{>=0}, by X-degree induction, every monic C and
polynomial B), Proposition 4 (Taylor criterion) and Lemma 6 (Kummer degree
h = 1 forces C = y^beta from the horizontal-corner ODE) PROVED IN FULL;
every citation OK at its scope. Reviewer's own oracle: J = C_0 J_{X,y} on
an explicit pair (remainder 0), the generator/denominator mechanism for
C = y^3 + y, B = -2y, the Abhyankar control. Checker 40/40, 4 s. Status:
PROVED HERE at scope for the ring theorems (graph node
direct-h4-descent-ring-adapted-chart); the H4 blocker stays CONDITIONAL on
excluding the alpha=1, g=1 strata with Kummer degree 1 < h < p,
h | gcd(p,q) (corner theory, R2/H6); the h = p family of the
horizontal-corner note shows the ODE alone cannot do it.

## h2ii-family-cascade-certificates-sonnet-20260914.md and h2i-rcollapse-m5n7-sonnet-20260914.md

14 September 2026. (a) Family cascade supersystem stalls (Sonnet,
computational): GPT Luna CONDITIONAL-PASS as an exact cascade on the
relaxed finite supersystem under r-collapse (log
`controller-uniform/reviews/h2ii-family-certs-sonnet.md`); scope
corrections applied at integration ("EXACT" = exact for the supersystem;
the stall is evidence only). Graph node t9-family-cascade-supersystem-stalls;
no status promoted. (b) r-collapse at (5,7) (Sonnet): FAIL (log
`controller-uniform/reviews/h2i-m5n7-sonnet.md`): the shifted root form is
cited without stating the shear and its transport of the remainder slice
space; the weighted face of G is extracted from A^n + (n/m) A^{n-m} E
without proving that the projection commutes with weighted leading
extraction; Lemma A, Lemma B and the weighted Euler calculation accepted.
The note stays in the worktree (not integrated); its findings (the
coupled Euler relation m H K' - n H' K = 0, the 148-coefficient
principal-pole issue) and the review were forwarded to the Opus worker on
the uniform family r-collapse, which is the escalation.

## h2ii-family-equality-endgame-opus-20260914.md (equality-order endgame on the family)

14 September 2026. Author: Opus worker (packet h2ii-family-equality-endgame).
Reviewer: GPT Luna, max effort, log
`controller-uniform/reviews/h2ii-equality-opus.md`. Verdict CONDITIONAL-PASS
under r-collapse, the audited root-projection, high-row and finite-moment
inputs, and the two all-j properties (Piv_j), (Res_j); two repairs applied
at integration (a third exceptional source term -alpha kappa/2 at [v^-2] I_1,
removed from the homogeneous-pivot assertion and kept as a separate
constraint; (Res_j) defined over every surviving post-pivot constraint).
Proved: Lemma 2.1 (regularity at infinity) for all coprime m < n, the graded
structure, Theorem 4.3 (emptiness follows from (Piv_j) + (Res_j)), and the
(5,7), (7,10) exclusions at both roots x of c_4 by linear pivots, resultant
and gcd certificates and the source coefficient kappa/3 at [v^-3] I_1. The
reviewer's own oracle from the definitions: [v^-5] I_2 = 7 delta^5
(250 x^2 - 125 x + 16)/3125, [v^-4] I_4 = -7 delta^4 (5x-1)(5x-2)/125 at
(5,7). Checker 44/44, 10 s. Status: PROVED HERE at (5,7), (7,10) under
r-collapse (graph node direct-h2ii-family-equality-endgame); uniform in j
OPEN, reduced to (Piv_j) + (Res_j), escalated to the last rung.

## Frontier-worker and backup-lane notes of 14 September (H5, H6, G1) and the Fable A5 note

14 September 2026, reviews by GPT Luna at max effort with own oracles, logs
in `controller-uniform/reviews/`:

- `h5-laurent-d6-gpt-6-astra-pro-20260914.md` (external GPT-6 Astra Pro
  worker, packets/h5-laurent-d6.md): final verdict FAIL as literally
  stated (an intermediate draft read CONDITIONAL-PASS and was integrated
  first; corrected 16:50): the two all-n extrapolating sentences (rank
  (3n-1)^2 after the n=3 certificate; "uniform in m,n") are scoped to the
  fixed case at integration; the fixed-scope steps (complete Laurent
  system, negative-block elimination with the 64-pivot certificate, 18
  residual moments with complete pairing, first-moment primitive) are
  proved at the d=6 Type II scope (p = 4m -> 6m rescaling explicit); the
  (2,3) decision OPEN. Node direct-h5-laurent-d6-reduction.
- `h6-uniform-coverage-astra-20260914.md` (external GPT Astra worker,
  packets/h6-uniform-coverage.md): CONDITIONAL-PASS: the necessary corner
  envelope, the corner-normal marked Laurent atlas, the exact reconstruction
  and the union theorem PROVED HERE at scope; the narrow-chart adapter
  CD/ADAPT unsupported (as the note says). Node direct-h6-marked-laurent-atlas.
- `g1-character-derham-global-obstruction.md` (Chris, backup lane):
  CONDITIONAL-PASS at the Keller scopes: the affine nontrivial-character
  no-go is sound, the recorded gap stands; integrated as the obstruction
  record obstruction-g1-character-localization (outcome C).
- `h2ii-family-uniform-fable-20260914.md` (Fable): CONDITIONAL-PASS;
  (Piv_j) PROVED HERE for every j >= 2 by the norm identities and the
  positivity inequalities; (Res_j) for j >= 4 unsupported (smallest open
  (9,13), corrected from "j >= 5" at integration). Node
  direct-h2ii-family-pivots-uniform.

## T11: checker independence for the (2,n) theorem (maintenance, 14 September)

Sonnet package on the audited node direct-uniform-two-n-emptiness (status
unchanged): the gate entry now runs the note's checker and six Groebner-free
sections of the Opus review oracle (213 checks, no lane imports) with an
`expect` regex on both success strings (the oracle never sets an exit code);
review items B2 and B3 closed: `check_t11_two_n_independence.py` rebuilds
M, N, B1, B0, T, D, R_h from the note's section 5 definitions and proves the
pole-order comparison at n = 9, 11, 13 on all three b0 strata by exact
symbolic limits (91 checks); one provenance paragraph added to the note.
No independent review round (no new claim beyond the reviewer's own items).

## R22 zero-root signed-face exclusion

17 September 2026. Author: Sol worker on
`worker/r22-zero-root-sol-20260917`, commit `e40decb0`. Reviewer: controller,
with an independent reconstruction from the passed signed-face adapter.
Verdict: **INDEPENDENT-PASS** at the exact RNS signed-face scope.

The adapter supplies a support point attaining the positive minimum slope in
addition to the northeast point, so `f=H_E^r` is nonmonomial and `H_E` cannot
be a monomial. Since `H_E` is homogeneous for one signed weight `(A,-B)` with
`B>0`, projection of its exponent line to the `x` exponent is injective.
Specializing `y=1` therefore neither merges nor cancels distinct terms.
Factoring the least power of `X` from `H_E(X,1)` leaves a nonconstant
polynomial with nonzero constant term, hence a root in `C*`.

The review also reproduces the author's falsification of the inherited
checker: “at least two terms” did not permit an exactly-two-term perfect-power
lemma. The replacement SymPy regression (70 sparse families, 50 omitted
coefficient strata) and independent stdlib convolution oracle (117 families,
96 zero strata) both pass. This closes only `R20_ZERO_ROOT_FACE_GAP`;
split Puiseux clusters remain OPEN under `R20_HGEN_GAP`.

## R22 split-cluster branchwise finite-limit theorem

17 September 2026. Author: Sol worker on
`worker/r22-split-cluster-sol-20260917`, commit `c209b794`. Reviewer:
controller, with independent reconstruction from the chart definitions and
the contact product. Verdict: **INDEPENDENT-PASS** for branchwise finiteness;
the target-monodromy closure remains OPEN.

On each normalized subbranch `tau=sigma^e`, implicit differentiation of the
literal parameter term gives
`ord_sigma(dQ/dsigma)=e(q+A-B)-1`, where
`q=ord_tau(partial X/partial p)`. Comparing a generic `p` branch with the
`k=r*mu` generic `p'` roots makes the sum of contact orders equal `delta` and
each contact at most `q`, hence `q>=delta/k`. The exact RNS inequalities
`mu<=u<v` then give `delta/k=(Bv-Au)/mu>B-A`, so the derivative has
nonnegative order and every subbranch has a finite target limit.

The review separately checked that this does not produce a graph: the target
limit may be algebraic over `C(p)`, and Chau permits orbit degree `m r`.
The rational Kummer controls realize degree `r` and retain their explicit
poles. The 4,741-check primary regression and 79-check independent
contact-tree oracle both pass. `R20_HGEN_GAP` is therefore reduced, not
closed: simultaneous polynomial descent or an equivalent global input must
eliminate all target orbits of degree divisible by `r`.
