# Degree five: the one-pole chart-to-source obstruction

Read base: 7e1f0083297f1ebe4b9e3ca6ead774023ff82ca4.

**VERIFIED — verdict: GAP in all four nonzero-limit configurations and the
zero-limit family; no degree-five Keller exclusion proved.**

**VERIFIED — BEFORE/AFTER:** the hypothetical noninvertible plane Keller
class with mu=5 satisfying the repository's admitted restrictions is
**unchanged**. Rational controls below are auxiliary carriers, never Keller
counterexamples or realizations of the complete degree-five hypothesis.

**HYPOTHESIS — first hard implication:** joint polynomial membership of the
same P,Q in S=C[x,y], with their exact constant Jacobian, prevents the
exceptional one-pole coefficient data after a ramified prefix. Neither the
scalar differential equation nor an anonymous sheet action supplies this
implication. This packet tests the source adapter before any later recurrence.

**VERIFIED — evidence scope:** no delegation, commits, or shared-file edits.
The two supplied experiment results, primary local texts, restriction library,
live graph and archived graph at c63b7036 were searched/read at the cited
interfaces. Primary sources remain in literature/. Detailed calculations,
configuration gaps, source dictionary and exact checks are appended below.

## 1. Actual-source reconstruction and the limits of the row data

**VERIFIED (conditional necessary expansion).** Normalize the ORIGINAL
constant Jacobian to one by scaling Q. Assume an actual row occurs. Write
its ramified prefix as x=t^(-K), y=B(t)+u t^l, with the least denominator K,
gamma=l/K, and last characteristic denominator k_d=1. The alteration
coordinate t is generally NOT rational in C(x,y). Write H for the
accumulated target denominator (H=5 at the first predecessor considered
here), and use rho for the paper's one-variable exponent kappa, to avoid
confusing it with the original constant Jacobian. The printed relations give

    p=Hs/K,  1-gamma=(s+h)/K,
    q_res=(h-(H-1)s)/K,  delta=q_res/p,
    phi=(u-u0)^H,  rho=1+h/s.

The SAME pair must have, on one fixed algebraic branch,

    P=x^p phi+lower terms,
    Q=tau(P)+x^q_res psi+lower terms,
    tau(P)=sum b_j P^delta_j,  delta_j>delta,
    psi=C0 (u-u0)^(H*delta)-K/(H*h) (u-u0)^(1-H),
    c=psi/phi^delta=C0-K/(H*h) (u-u0)^(-h/s).

This follows by integrating p*phi*psi'-q_res*phi'*psi=1. The positive
number rho, not the constant source Jacobian, is 3,2,4,2 in the four rows.
Nonzero C0 requires s|h. With C0=0, rational psi imposes no such divisibility;
eta=s/gcd(s,h), mu_D=gcd(s,h), deg(c^eta)=h/gcd(s,h), conditionally on the
stated accumulated target chart. These are universal algebraic calculations,
not claims that the row chain is source-forced after the failure of 5.5.

**VERIFIED (the actual approximation constant is not free).** Once P,Q,
the prefix, and the chosen root of P are fixed, the b_j and C0 are determined
by their expansions. Specifically C0 is the limit at u=infinity of the
coefficient of P^delta in Q-tau(P), after all larger constant powers have
been removed. It is NOT a value fixed by J=1. Changing the antiderivative
without changing P,Q changes the problem. Numerical C0 for an unspecified
hypothetical pair cannot be recovered from (h,s,mu_D,deg c) alone. Section 2
computes actual constants and full approximations for explicit same-pair
controls, rather than choosing the antiderivative independently.

**VERIFIED (birational generators).** To obtain rational generators for an
ACTUAL prefix, use its finite point-blowup sequence. At a free blowup replace
(w,z) by (w,(z-a)/w), with inverse z=a+w*z_new. At a corner use the relevant
ratio chart; every step has a rational inverse. This is the constructive
content of Zoladek Proposition 2.3, p.433 (text 263–283); it produces
C(x,y)=C(w_D,z_D), w_D a uniformizer, z_D a residue generator. It requires
the prefix coefficients and centres, absent from the numerical row. Using
the K-to-one alteration as these generators would be an incorrect adapter.

For a concrete genuinely ramified prefix realizing all the local rows,
take K=s+h+2 and define

    w=y,  z=(x*y^K-1)/(K*y)-1,
    x=(1+K*(z+1)*w)/w^K,  y=w.

These are birational, v_D(w)=1, v_D(z)=0, and
dx wedge dy=K*w^(-s-h-1) dz wedge dw. If t=x^(-1/K), then
y=t+(z+1)t^2+O(t^3). Hence the N–P prefix is y=t+u*t^2,
u|D=z+1, gamma=2/K, with characteristic denominators (K,1), and phi=(u-1)^5.
No polynomial source automorphism is asserted here: the displayed chart
has real denominators. The source translation needed to remove its u=1
term would involve a fractional power of x, not a polynomial shear.

**VERIFIED (dictionary; carriers must not be identified).**

| Object | Meaning on an actual Keller source | Status of this one-pole D |
|---|---|---|
| A,Y | Full normalization of R=C[P,Q] in L=C(x,y), Y=Spec A | A subset S only under the actual polynomial hypothesis |
| E | Height-one affine missing prime in Y minus Spec S | D is not such an E: v_D(P)=-Hs<0 |
| e_E,f_E | Transverse affine ramification, residue field degree over the target image | mu_D and deg c agree only with transverse/residue indices over the blown-up target boundary, not with these affine indices |
| M,a | In a lawful polynomial mixed frame, v_E(X)=-M, v_E(Y)=a>0 | The displayed D has v_D(x)=-K,v_D(y)=1 and volume order -s-h-1; these are infinity data, not an affine missing-prime profile |
| W | Prime over the original target line at infinity, as in library A2; weighted-degree W is a separate use | D maps over a later exceptional boundary divisor; it need not dominate the original infinity line |
| P-dicritical | P has finite nonconstant residue | D has P=infinity and is not a P-dicritical; later descendants may be dicritical/missing, with new indices |

The target exceptional divisor denoted E in Zoladek 6.9 is a divisor in a
compactification of the TARGET, not repository E in Y. Some affine missing
prime must have e>1, but no row permits assigning that assertion to this D.

## 2. Rational exact-J controls of field degree FIVE, with full normalization

**VERIFIED (one carrier at a time).** In C(V,T), set b=1 and use

    h=2: F=V^5+5*T*V,                  G=V^4+4*T, J_VT=20*T;
    h=3: F=V^5+5*T*V^3+(15/2)*T^2*V, G=V^2+2*T, J_VT=15*T^2.

For every integer s>=1, K=s+h+2, define the SAME source generators

    x=T^K+K*(V+T^s)*T^(h+1),  y=1/T,
    T=1/y, V=(x*y^K-1-K*y)/(K*y^(s+1)).

Thus C(x,y)=C(V,T), with J_VT(x,y)=-K*T^(h-1). The SAME rational pair
P=F, Q=a_h*G, where a_2=-K/20, a_3=-K/15, satisfies J_xy(P,Q)=1
IDENTICALLY, not to a finite order. At D, V=z*w^(-s), T=w^(-1).
The actual first nonconstant residual has C0=0 and B=-K/(5h).
For h=2 the approximation starts a_2*P^(4/5); for h=3 it starts
a_3*P^(2/5). Expanding gives respectively

    G-F^(4/5)=2*T^2*V^(-4)+higher terms,
    G-F^(2/5)=T^3*V^(-4)+higher terms.

Higher terms have strictly larger w-order for every s>=1. This proves
rational realization of the entire zero-limit family, not just its sampled
values. The c^eta, mu_D and residue degrees are those in section 1.

**VERIFIED (field degree and FULL normalization).** Put R0=G. Eliminating T
gives

    h=2: F=(5*R0*V-V^5)/4;
    h=3: F=(3*V^5-10*R0*V^3+15*R0^2*V)/8.

Over C(R0), each is a polynomial of degree five in V, so
[C(V,T):C(F,G)]=5. This is the degree of a rational function of one
variable, not a finite coefficient search. The monic equations make V
integral; T=(R0-V^4)/4 or (R0-V^2)/2. Thus A=C[V,R0]=C[V,T] is finite
and normal, has the entire field L, and is exactly the integral closure.
Scaling G, replacing F by F+lambda*G, or translating F does not change R
or A. No uncomputed partial normalizer is used.

**VERIFIED (all four nonzero constants from actual approximations).** For
h=2 use P=F+lambda*G, Q=a_2*G. For (h,s)=(3,1) use
P=F+lambda*G, Q=a_3*G; for (3,3) use P=F+lambda, Q=a_3*G.
Take lambda nonzero. Each pair still has exact J_xy=1 and degree five.

| (h,s,rho,mu_D,deg c) | K | delta | Actual C0 | B |
|---|---:|---:|---|---:|
| (2,1,3,1,2) | 5 | -2/5 | -897*lambda^6/78125 | -1/2 |
| (2,2,2,2,1) | 6 | -3/5 | 10098*lambda^7/1953125 | -3/5 |
| (3,1,4,1,3) | 6 | -1/5 | 4*lambda/25 | -2/5 |
| (3,3,2,3,1) | 8 | -3/5 | 16*lambda/75 | -8/15 |

The actual approximation is explicit as follows (all its coefficients are
also in checks.json). On T=0 write P=V^5+lambda*V^d, G=V^r, where
(r,d)=(4,4),(2,2),(2,0) in the three cases above. The coefficient b_m of
P^(m/5) in G along this branch is zero unless j=(r-m)/(5-d) is a
nonnegative integer; otherwise it is

    b_m=lambda^j * [ binom(-m/5-1,j)+(d/5)*binom(-m/5-1,j-1) ].

The second binomial term is zero for j=0. This formula follows by taking
the coefficient of V^(-1) in G*P^(-m/5-1)*dP/5, i.e. formal residue
invariance under P=U^5. The approximation is

    tau(P)=a_h * sum_{r>=m>m0} b_m P^(m/5),  m0=h/s-4,
    C0=a_h*b_m0.

At fixed P, G has no T-linear change; for h=3 it also has no T-quadratic
change. The first changes remain 2*T^2*V^(-4) and T^3*V^(-4) to leading
order at V=infinity, so the same B occurs after each target change.
The script independently expands the fractional powers in w and verifies
every cancellation through the first nonconstant coefficient; it does
not merely substitute the coefficient formula back into its definition.

**VERIFIED (failed Keller premise).** Along the ORIGINAL affine line y=0,
V has pole order s+1, T has pole order one. The V^5 term dominates in P,
and V^r dominates in Q, even after the stated target changes. Both outputs
have genuine poles. Consequently R is NOT contained in S=C[x,y], A is
NOT contained in S, and the full source plane has no map to Spec R.
The domain U={y!=0} is isomorphic to {T!=0} in Spec A. Its nonconstant
units and Euler characteristic zero violate the whole-plane hypotheses.
These facts are checked on each SAME pair, never by combining controls.

## 3. Cheapest global restrictions and their exact applicability

**VERIFIED (retrieval and equivalents).** Before making any restriction
claim, searched docs/restriction-library.md, the live docs/proof-graph.yaml,
and git show c63b7036:docs/proof-graph.yaml for the named restrictions,
one-pole, Heitmann, dicritical and degree-five terms. Relevant equivalents:

| Library | Graph ID / cited interface | Consequence usable here |
|---|---|---|
| E2–E3 | R30_Y1_Y3_GALOIS_INTERMEDIATE_NILPOTENT_EXCLUSION; UNBLOCK_20260920_MONODROMY_BASIC_CONDITIONS (C63) | Transitive nonabelian degree-five group; affine meridians fix retained sheets; no Galois subextension inside L |
| F2; B2 | C_20260922_KELLER_GENUS_DROP_BUDGET (C63); AUDIT-OREV87-L42 in literature-statements.yaml | Actual affine boundary has sum e_E plus local excess =4, with the recorded normalizer adapter |
| F1 | W16_RAMIFICATION_FITTING_BOUNDARY_CLASS (live); R30_Y2_ZM_BOUNDARY_CLASS_GROUP (C63) | Some actual E has e>1; does not identify it with D |
| F2–F3; E1 | ROW8C_M9_ACTUAL_MISSING_PRIME_SEPARATION (live); C_20260923_G0_COMPLETE_DIVISOR_A1_NORMALIZED (C63) | Missing curves disjoint/unibranch/A1-normalized; their images rational; says nothing about the number of poles of this c |
| C5 | C_20260922_EVERY_COORDINATE_RAMIFICATION_BOUND (C63) | R_U>=5; needs complete image degrees and affine boundary data, absent from a row |
| C2,C4,Cc10 | R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION (C63); PR #38 and marked-singularity packet | e>a-M and sharp singularity/fibre-length tests require actual affine E in a polynomial frame |
| Ec5 | R30_Y4_INERTIA_SUPPORT_AFFINE_MONODROMY (C63) | Half-sheet support bound is CONDITIONAL on its boundary package; not a universal extra exclusion |

The archived no-Galois packet was retrieved using git show because its old
working-tree path is absent; this is an archive-location issue, not a theorem
failure. Primary Orevkov input here is used at its recorded imported scope;
the argument does not claim a fresh independent proof of that theorem.

**VERIFIED (complete finite group check).** Exhaustive subgroup generation
in S5 finds 20 transitive subgroups: orders 5,10,20,60,120 occur respectively
6,6,6,1,1 times (conjugate copies counted separately). The order-five groups
cannot be generated by elements having fixed points. The remaining types are
D5, C5 semidirect C4, A5, S5, and each is generated by fixed-point elements.
This finite calculation is complete for GROUPS on five letters, not for
polynomial sources. Prime degree already forbids a STRICT intermediate
field K<M<L by the tower formula; the cyclic Galois case is also excluded by
fixed retained sheets. Thus the no-Galois theorem does not remove A5 or S5.

In particular A5 is generated by 3-cycles with two fixed points and its
point stabilizer A4 by those fixing the marked point. S5 is generated by
transpositions with three fixed points and its stabilizer S4 by those fixing
the marked point. These facts satisfy the corresponding finite-action
necessary conditions. They do NOT construct the source-labelled peripheral
groups, integral homology or a covering of a specified complete S_F.

**VERIFIED (row-specific cheap test).** On the marked h-sheet block, the
boundary transverse permutation and residue loop may be completed in A5 as
follows; the complement is explicit, never silently discarded:

| Row | Transverse permutation | Residue-loop permutation |
|---|---|---|
| h=2,s=1 (or zero family g=1) | identity | (12)(34), marked block {1,2} |
| h=2,s=2 (or zero family g=2) | (12)(34), marked block {1,2} | identity |
| h=3,s=1 (or zero family g=1) | identity | (123), marked block {1,2,3} |
| h=3,s=3 (or zero family g=3) | (123), marked block {1,2,3} | identity |

All commute as required at a generic boundary tube. This is a consistency
test of the supplied local indices, not an existence proof for global
peripheral data. h=3 forces an element of order divisible by three if this
actual residue/transverse adapter is supplied, so only A5/S5 remain in that
group list. They survive. Even if the conditional half-support rule were
available, S5 generated by transpositions remains and can produce the
displayed infinity permutations as products. An INFINITY boundary meridian
is not a generic affine component meridian, so it need not itself have the
same support bound.

**VERIFIED (the rational controls meet this group test exactly).** The two
normalizer quintics have discriminants

    h=2: 800000*(F^4-G^5),
    h=3: 1036800000*(F^2-G^5)^2.

At a generic point of T=0 their transverse indices are respectively 2,3,
with residue degree one. The first quintic's transposition and transitivity
give S5 by the enumerated list; the second's square discriminant and 3-cycle
give A5. Generic affine meridians fix the remaining 3 or 2 retained sheets.
The boundary curve T=0 is a smooth A1, so even that geometry alone does not
exclude these localized sources. This is ONE full normalization per control.

**VERIFIED (where the controls fail the plane budget).** The branch images
are parametrized by (F,G)=(V^5,V^4) and (V^5,V^2), transported by the stated
target changes. At the origin, the sole fibre in Spec A has length five:
set G=0 in the eliminated quintic. Away from it the local degree on T=0
is h. There is no other jump (the image parametrization is immersive for
V!=0). Therefore their affine missing-boundary cost is

    h+(5-h)=5 > mu-1=4.

The original source plane would prohibit this via Orevkov; U instead has
chi(U)=0, and its generalized identity is mu=chi(U)+5=5. The origin has NO
retained U preimage, violating the actual-source unibranch saturation rule.
Thus the controls do not satisfy the conjunction of all Keller restrictions.
No claim is made that those restrictions are insufficient after a genuine
polynomial-source adapter. What is unproved is that an arbitrary actual row
forces THIS cusp, THIS missing E, or a boundary cost at least five. Copying
those global features from these controls would be an invalid transfer.

## 4. Per-configuration verdict and the first missing implication

**VERIFIED (scope of verdict labels).** REALIZED below means a rational
exact-J degree-five realization of the specified one-pole chart, NOT a
realized polynomial Keller source. For the requested polynomial theorem,
every row remains GAP; none is EXCLUDED.

| Configuration | Local verdict | Exact first gap for an actual polynomial Keller pair |
|---|---|---|
| (2,1,3,1,2) | REALIZED, section 2 target shear; actual theorem GAP | Prove that the forced joint polynomial expansions cannot have c=C0+B/(u-u0)^2. mu_D=1 is an infinity transverse index; the degree-two residue map is compatible with S5. No actual affine E or cost>=5 is supplied by this coefficient map. |
| (2,2,2,2,1) | REALIZED, section 2 target shear; actual theorem GAP | Prove that the degree-one residue map with transverse index 2 cannot occur after the ramified prefix. It is not an affine missing line and cannot be removed by treating u-u0 as a global source coordinate. The exact rational same-J example survives until polynomial membership. |
| (3,1,4,1,3) | REALIZED, section 2 target shear; actual theorem GAP | Exclude the degree-three residue map from the actual source; it gives permissible A5/S5, not a Galois intermediate extension of the degree-five field. No proof identifies its residue degree with f_E or forces the control's cusp fibre of length five. |
| (3,3,2,3,1) | REALIZED, section 2 target translation; actual theorem GAP | Exclude transverse index 3 over this boundary divisor using SAME-source polynomial input. An index-three affine missing prime is a different object. A5 and the exact rational full normalizer realize the local configuration. |
| C0=0, every s>=1, h=2 or 3 | REALIZED universally by the unmodified pairs; actual theorem GAP | Before continuing the old recurrence, prove from P,Q that this zero limit is absent, or reconstruct the adjacent target chart without the nonzero coefficient asserted in 5.5. eta=s/g and mu_D=g are only conditional divisor bookkeeping until that chart is established. |

**VERIFIED (precise literature boundary).** Zoladek 2008, pp.435–438,
Definitions 2.5 and 2.8, Lemmas 2.6,2.11–2.12 distinguish alterations from
birational charts. pp.440–441, (3.7)–(3.14), give the rational residual and
its actual approximation. p.451, Lemma 5.5 (text 1919–1926) first asserts
the nonzero limit without covering the one-factor case. Appendix (A.4),
p.467 (text 3430 onward), requires at least two actual finite factors.
The integer-rho dismissal on p.465, text 3208 and its use in Case 3,
therefore cannot discard the four rows. The supplied PDF p.465 was also
read via pdftotext stdout; no third-party extracts/renders were written here.

Heitmann 1990, pp.42–43, Proposition 1.10(4), text 746–773, expressly
retains the primitive |v(w)|=1 single-factor exception. It does not produce
the missing global polynomiality obstruction. A ramified PREFIX does not
remove the last characteristic denominator k_d=1 exception.

Remark 5.10's proposed delta>0 shortcut also needs the full adjacency and
no-intermediate-constant conclusion of 5.8, not merely the terminal
transitory leading coefficients. The rational controls above have precisely
computed additional constant approximations and negative delta, despite the
exact same Jacobian and terminal quasi-homogeneous models. They refute that
shortcut on the rational/local carrier; they do not refute a strengthened
polynomial-source theorem. No new acceptance of 5.8 or its application across
the ramified prefix is used to erase the first unsupported step.

## 5. Verification, limits and next step

**VERIFIED (checks).** check.py proves the four full rational Jacobian
identities twice (in V,T and independently in x,y), the residual ODEs,
actual approximation cancellations, birational generator identities,
normalizer eliminations and discriminants. It enumerates every subgroup of
S5. It samples 20 zero-family values in addition to the universal formulas.
Positive controls: polynomial shear automorphisms with four inverse
identities; the same proof works for arbitrary m,n>=2 for
(x+y^m,y+(x+y^m)^n), with inverse
(r-(u-r^n)^m,u-r^n), checked by substitution in both directions.
Negative polynomial control:
P=[x(y-1)]^5,Q=y has degree five but J=5*x^4*(y-1)^5.
Deliberately doubled residual coefficients give leading Jacobian 2;
adding V to each rational mate breaks the exact Jacobian. All are rejected.

**VERIFIED (failure trace).** The initial check.py assertion at line 131
predicted the h=3 fixed-P third derivative with an extra factor V^2 in the
denominator. Exact differentiation returned 30/[V*(5*V^3+2*lambda)]. The
assertion was corrected before continuation (now in the third-derivative
check of the final script); at lambda=0 it is
6/V^4, independently agreeing with the expansion T^3/V^4. This was a
checker expectation error, not a counterexample or a failed mathematical
result. The final frozen script passes; no theorem rests on the bad value.

**HYPOTHESIS (one next source obligation).** Derive, for the actual row and
its actual full normalization, an unavoidable affine boundary cost >=5
(or another contradiction) using global membership P,Q in C[x,y]. The
rational controls identify a concrete obstruction to extending through y=0,
but they do not show that every pair with the same leading data has it.
One cannot infer that from negative powers in psi: fractional powers in
tau(P) also contain poles and may cancel them in the original polynomial Q.
The complete polynomial expansion, not a new local group enumeration, is
the missing input. No theorem that mu=5 implies invertibility is asserted;
the new realizations and constants require independent reconstruction
before the controller uses them as evidence.
