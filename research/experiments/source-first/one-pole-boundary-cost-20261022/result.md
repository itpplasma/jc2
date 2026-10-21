# One-pole infinity data and affine boundary cost

Read base revision: 787e51bff9103d47937c71783d19290714d5c21e.

**HYPOTHESIS (candidate, not an accepted restriction).** An unremovable
one-pole Abhyankar chart, after a ramified prefix, of one actual pair
P,Q in S=C[x,y], J(P,Q) in C*, forces affine boundary cost at least
mu=[C(x,y):C(P,Q)].

**HYPOTHESIS (first unproved implication).** The complete polynomial pair
and this infinity chart force finite-valued descendants whose actual full
normalizer has enough generic local multiplicity and finite-point excess
to cost at least mu. The coefficient map of the intermediate divisor does
not itself provide those descendants or excesses.

**VERIFIED (BEFORE/AFTER, pending the checks below).** The surviving
hypothetical noninvertible polynomial Keller class, mu>=5 with the existing
admitted restrictions, is unchanged. No realization of that class is claimed.

**VERIFIED (retrieval and loss audit).** Read the target, mathematical
contract, rules through the early-rejection gate, PLAN section 6, the mu5
and one-pole-repair results, and the mu-ladder context and idea search.
Searched restriction-library.md and both graphs (live and c63b7036) for
one-pole, dicritical, Orevkov, local degree, unibranch saturation and genus
drop before any restriction claim. Passing to leading coefficients loses
the remainder, actual affine missing-prime markings and global source units.
These data cannot be restored by assigning the rational controls' cusps.

This packet is an author reconstruction, with no independent review or
promotion. Only this owned directory is written; no agent/model is called.

## 1. Exact dictionary on the actual plane source

**VERIFIED (complete algebraic adapter; existing, not a new restriction).**
Let T=Spec C[r,q], R=C[P,Q], S=C[x,y], L=C(x,y), A the FULL integral
closure of R in L, and Y=Spec A. Integrality and normality give A subset S.
The lift j:X=Spec S -> Y is birational and quasi-finite: its fibres lie in
the finite fibres of the etale map (P,Q). Quasi-finite Zariski main over
normal Y makes j an open immersion. The finite map pi:Y->T has degree mu.
Resolve the original pair on a smooth projective surface V by blowups
outside X, and put V_aff=Fbar^-1(T). This is proper over T. Its Stein
factor has algebra B=Gamma(V_aff,O), finite over R, normal with field L.
Hence B=A: B subset A by integrality, and A subset B by normality of B.
Thus contracting the connected constant finite boundary chains gives this
same Y, not an auxiliary or partial normalizer.

**VERIFIED (boundary adapter, using Orevkov's regularization).** In
Orevkov's Lemma 2.1 each finite boundary chain has one nonconstant terminal
component l, meeting the infinite boundary once. The constant part contracts
to a point on its l, and distinct chains stay disjoint. Thus l minus its
infinite point parametrizes an actual missing E in Y; E is unibranch and
homeomorphic to A1, with normalization A1. The affine missing set is the
disjoint union of these curves. This is the actual-source dictionary in
c63b7036:research/autonomous-20260923/r4-orevkov-l52-adapter-low/proof.md,
sections "Same finite normalizer" and "Multiplicity dictionary". It is
equivalent here to library F2 / C_20260922_KELLER_GENUS_DROP_BUDGET and
ROW8C_M9_ACTUAL_MISSING_PRIME_SEPARATION, at their stated scopes. We use
the existing geometric input; we do not upgrade its review status.

**VERIFIED (e, f and point degree).** For Gamma=pi(E), write

    e_E = v_E(pi* g_Gamma),       f_E=[C(E):C(Gamma)],
    d_z = length_C O_(Y,z)/(r-r(pi z),q-q(pi z)).

Normal surface local rings are Cohen-Macaulay. The two target parameters
are a system of parameters, hence a regular sequence. The finite analytic
algebra is free over the smooth target germ, and its local summand at z
has rank d_z. Off the discriminant this is exactly the number of nearby
sheets converging to z. Therefore Orevkov's mu_z is d_z. At a generic
closed point of E the tangential map is unramified and mu_l=e_E, even
when f_E>1. At a generic target point on Gamma there are f_E such points,
so their TOTAL sheet count is e_E*f_E. Tangential branching, singular
boundary points and contractions must be included in d_z at special points;
one cannot replace d_z by a generic product e_E*f_E. For example
(u,z)->(u^2,z^3), over (0,1), has three points each of local degree two.

**VERIFIED (cost).** The exact affine cost is

    C_aff = sum_E [e_E + sum_(z in E)(d_z-e_E)],
    mu = 1 + C_aff.                                      (1)

Each inner sum is finite and nonnegative. Missing e_E=1 is allowed. No
assumption that every missing component ramifies is made. Equation (1)
is AUDIT-OREV87-L42, not the generic-line escape sum involving e*f*deg Gamma.
Library F1 says SOME missing prime ramifies; it supplies no label for the
one-pole infinity divisor.

## 2. What the one-pole chart actually labels

**VERIFIED (birational versus ramified coordinates).** For an actual
prefix x=t^-K, y=B(t)+u*t^l, t is generally not in L. Primitive rational
generators w_D,z_D of L come from its actual point-blowup sequence, with
w_D a uniformizer and z_D a residue coordinate (Zoladek Proposition 2.3,
text 260-283, p.433). Free blowups use (w,z)->(w,(z-a)/w), with inverse
z=a+w*z_new; corner charts also have rational inverses. The prefix's
coefficients and centres are needed to perform these operations. The
numbers K,h,s alone do not specify rational generators.

**VERIFIED (one-pole formulas, conditional on the stated chart).** Use
H for the preceding target denominator and rho for the paper's kappa;
the constant source Jacobian has first been normalized to one. At the
one-factor predecessor, with z=u-u0 and k_d=1,

    p=H*s/K, gamma=1-(s+h)/K, q_res=(h-(H-1)*s)/K,
    delta=q_res/p, phi=z^H, rho=H*(1+delta)=1+h/s,
    psi=C0*z^(H*delta)-K/(H*h)*z^(1-H),
    c=psi/phi^delta=C0-K/(H*h)*z^(-h/s).

These solve p*phi*psi'-q_res*phi'*psi=1. Rational psi requires s|h
when C0!=0. Then the added target denominator eta=1 and

    e_infinity=mu_D=s,    f_infinity=deg(c)=h/s.

For C0=0, put g=gcd(s,h); conditionally on the target chart's existence,
eta=s/g, e_infinity=g, f_infinity=deg(c^eta)=h/g. Both cases give
e_infinity*f_infinity=h. This is Zoladek Proposition 6.9, text
2527-2551, p.459, with total target denominator H*eta. The nonzero
C0 is the actual approximation coefficient of the SAME pair after
subtracting all larger constant fractional powers; it is not a free
antiderivative constant. In the zero case the old nonzero-coefficient
chart recurrence is not justified.

**VERIFIED (which divisor, and which not).** Here v_D(P)=-K*p=-H*s<0.
Consequently D has no centre on Y: a valuation centred on Spec A is
nonnegative on A, and P belongs to A. It is neither an affine missing E
nor a finite P-dicritical. After blowing up the target to expose the
quasi-Puiseux divisor B_infinity, normalize that target model in L.
D is a prime over B_infinity with the indices just computed. It is a W
over the ORIGINAL target infinity line only if B_infinity is that line.
If B_infinity is exceptional over a point of that line, D can instead
have point centre on the normalization of the original compactification.
Proposition 6.9 is about the modified target; it supplies no affine E.

**HYPOTHESIS (remaining adapter).** Resolving the complete pair past the
finite root of phi may produce finite-valued descendants. Their valuations,
the resulting E, their (e_E,f_E), their normalized image parametrizations,
and the lengths d_z must be derived from the SAME complete pair. No
formula for these from (C0,mu_D,rho,h,s) has been established. In particular
one pole of c means one pole of a map between infinity divisors, not one
missing affine curve, one affine cusp, or one fibre of length mu.

## 3. Exact controls: what transfers, and what does not

**VERIFIED (the original four controls, independently checked here).**
For h=2 use F=v^5+5tv, G=v^4+4t. For h=3 use
F=v^5+5tv^3+(15/2)t^2v, G=v^2+2t. Their Jacobians are 20t and
15t^2. For K=s+h+2 use the SAME birational source

    x=t^K+K*(v+t^s)*t^(h+1), y=1/t,
    t=1/y, v=(x*y^K-1-K*y)/(K*y^(s+1)).

The source Jacobian is -K*t^(h-1). Take Q=-K*G/(20 or 15), and
P=F+G except P=F+1 for (h,s)=(3,3). Each J_xy(P,Q)=1. The
actual C0 at unit target-shift parameter, checked by formal residues, is
respectively -897/78125, 10098/1953125, 4/25, 16/75. Setting P=F
gives the zero-limit controls with the same full Jacobian. Their full
normalization is A=C[v,t]=C[v,G], by the monic degree-five eliminations

    h=2: F=(5Gv-v^5)/4,
    h=3: F=(3v^5-10Gv^3+15G^2v)/8.

Thus the field degree is five. For the rational source domain U={y!=0},
its image in Y is exactly {t!=0}. The missing E={t=0} has f_E=1,
e_E=h, d_origin=5, and no other jumps. Its image is the transported
(v^5,v^4) or (v^5,v^2) cusp. Therefore cost=h+(5-h)=5.

| (h,s) | (e_infinity,f_infinity) | (e_E,f_E) | affine cost |
|---|---|---|---|
| (2,1) | (1,2) | (2,1) | 5 |
| (2,2) | (2,1) | (2,1) | 5 |
| (3,1) | (1,3) | (3,1) | 5 |
| (3,3) | (3,1) | (3,1) | 5 |

**VERIFIED (failed plane premise, traced on each same pair).** Along the
original y=0, P has pole order 5(s+1) and Q has pole order 4(s+1)
or 2(s+1). Hence R is not contained in C[x,y], and A is not contained
there either. There is no morphism of the full source plane to T extending
this rational pair. U is A1 times C*, has nonconstant units and chi(U)=0.
The identity cost=mu therefore follows from its source, without invoking
the one-pole condition. At its cusp the missing degree-five point also
exhausts the fibre, violating actual-source total-unibranch saturation
(library E3). That saturation is not a new restriction proved here.

**VERIFIED (same row, different finite-point excess).** A checked
perturbation is

    F=v^5+(5/2)v^2+5tv, G=v^4+4v+4t,
    x=t^5+5(v+t)t^3, y=1/t, P=F, Q=-G/4.

It again has J_xy=1, full A=C[v,t] and degree five. In the same ramified
prefix, v=z/w, t=1/w, its ACTUAL approximation is

    tau(P)=-(1/4)P^(4/5)-(1/2)P^(1/5),
    Q-tau(P)=w^2*((1/8)z^-2-(1/2)z^-4)+higher powers,
    c(z)=1/8-1/(2z^2).

This is the same (h,s,rho,mu_D,deg c)=(2,1,3,1,2) one-pole row.
At fixed G, F_v=(5/4)(G-v^4-4v). The only exceptional points of E
are v^3=-1; each has local degree three, because the first nonzero
term of F at fixed G there is cubic. Their G-values are 3v, hence
distinct. All other E-points have degree two. There is NO degree-five
point. Its cost is nevertheless 2+3*(3-2)=5. This exactly falsifies
the local/rational inference "this one-pole row forces a single
all-five-sheet cusp". It does not refute the polynomial Keller candidate,
or assert invariance under every global polynomial coordinate reduction.

**VERIFIED (why equality is uniform in this control family).** More
generally choose a monic polynomial p(v) of degree d>=1 and h>=2, put
G=p(v)+t and

    F(v,G)=integral_(0 to v) (G-p(a))^(h-1) da.

This is a polynomial over C. At fixed G, its v-degree is
mu=d(h-1)+1, with nonzero constant leading coefficient. Thus
A=C[v,G]=C[v,t] is the full normalizer, J_vt(F,G)=t^(h-1), and U={t!=0}
is etale. Rational source coordinates x=v*t^(h-1), y=t give J_xy=1
on U, without giving polynomial outputs on the full x,y plane. On E,
G has degree d and F has degree mu (its leading coefficient is the
nonzero integral of (1-a^d)^(h-1) from 0 to 1). Since gcd(d,mu)=1,
the residue degree is one. If v0 is a multiplicity-k root of p', then
at G=p(v0) the local degree is (k+1)(h-1)+1. Consequently

    cost = h + (h-1)*sum_(p'(v0)=0) mult_(v0)(p')
         = h+(h-1)(d-1) = mu.

The original two controls are scaled instances; p=v^4+4v gives the
perturbation. This explains their equality and its possible distribution.
It is an automatic control-family calculation, not a classification of
actual polynomial sources or a claim that every member has the requested
unremovable chart.

## 4. Precisely where the plane enters

**VERIFIED (general weighted Euler identity, proof).** For any finite
flat generically etale pi:Y->T of degree mu, let d_z be its local degree
and let U be an open subset on which pi is etale. At every target point,
sum_(z in pi^-1(q)) d_z=mu. Integrating this constructible function with
compactly supported Euler characteristic and using d=1 on U gives

    mu*chi_c(T) = chi_c(U) + integral_(Y minus U) d_z dchi_c.       (2)

This follows by finite stratification and additivity; it is not a new
Keller restriction. For complex algebraic varieties these Euler numbers
agree with ordinary Euler numbers. On an actual plane Keller source,
the disjoint unibranch A1 boundary adapter makes the integral exactly
C_aff, and chi(X)=chi(T)=1 gives (1). In Orevkov's original compact
proof, p.7, the same input appears as chi(X_source_contracted)=2+K
and chi_c(l_generic)=1-s(l). Replacing the plane by the controls' U
changes the former number to 1+K, accounting for the missing unit.

**VERIFIED (logical limit of the identity).** For an ACTUAL source,
C_aff=mu-1 already. Proving C_aff>=mu from its one-pole chart would
exclude that chart; the Euler identity alone provides the opposite
equality for every actual source, regardless of its chart. For a rational
control, chi(U)=0 proves C_aff=mu without using its one-pole chart at all.
Thus the equality observed in the controls is not evidence that this
chart forces that cost on another source. The algebraic distinction is
the failure of extension through y=0, precisely R subset S and the
resulting lift of the ENTIRE original source. No argument here turns that
distinction into the proposed source-forced boundary lower bound.

**VERIFIED (automorphism kill test).** For all m,n>=2,
P=x+y^m, Q=y+P^n has J=1 and inverse
(r-(q-r^n)^m,q-r^n). Substitution gives both inverse-on-source and
both inverse-on-target identities. Hence A=R=S, mu=1 and no affine
missing boundary exists. The candidate, with an unremovable
counterexample-chart premise, is vacuous on these examples. A claim that
every appearance of a one-factor leading form forces affine missing
boundary would need a separate test and is not used here.

## 5. The three-variable control: surface slices are not source planes

**VERIFIED (same original polynomial map, exact arithmetic).** For
H=1+xy, take the repository's control

    a=H^3*z+y^2*H*(4+3xy),
    b=y+3x*H^2*z+3xy^2*(4+3xy),
    c=2x-3x^2*y-x^3*z.

Its SAME three-variable Jacobian is -2. The exact common image of
(0,0,-1/4), (1,-3/2,13/2), (-1,3/2,13/2) is (-1/4,0,0).
This is the supplied dimension-three control, not a plane source.
We use the full smooth rank-three normalizer established in
docs/control-normalization.md, whose original-source integral relations
are independently checked here:

    W^2=2W+cV, WV=-bW+2ac, V^2=2aW-bV-4a.

On c!=0 it has coordinates (b,c,t), where t=y+1/x=W/c,

    a=(ct^3-2t^2+bt)/2, d=3ct^2-4t+b,
    x=2/d, y=t-d/2.

The original-source cubic relation and d=2/x are checked exactly.
Thus its missing boundary in this chart is d=0, parametrized by
(c,t) in C* times A1. Its generic local degree is two. It has local
degree three precisely on the curve

    t=2/(3c), b=4/(3c), a=4/(27c^2), c!=0.

This curve is C*, of Euler characteristic zero. The missing surface
over c!=0 also has Euler characteristic zero. For a fixed nonzero
c=c0, the normalizer slice is A2_(b,t), the missing curve is the graph
b=4t-3c0*t^2, and its complement is A1 times C*. The surface map has
degree three, generic missing index two and one excess of one, hence
cost three and chi(source slice)=0. This slice is NOT the source C^2
of the candidate.

**VERIFIED (remaining stratum and the full threefold balance).** At c=0
the rank-three normalizer splits into W=2,V=-b, a free, and
W=0,a=-(V^2+bV)/4. The W=2 plane is entirely retained, from
x=0,y=b,z=a-4b^2. On the W=0 plane its retained open has

    x=2/(b+2V), y=-(b+3V)/2, z=(2-3xy)/x^2.

Direct substitution into the SAME original map verifies this inverse.
The missing curve is b=-2V, an A1. Its local degree is two everywhere,
since the restricted quadratic map has nonzero second derivative.
Consequently the threefold weighted cost is

    integral_(missing surface) d_z dchi_c
       = 2*chi_c(E over C*) + chi_c(triple-root curve) + 2*chi_c(A1)
       = 0+0+2 = 2 = mu-1.

Equation (2) survives in dimension three. Orevkov's sum of positive
generic CURVE contributions and FINITELY MANY point excesses does not
transfer to a boundary surface: excess now occurs on a positive-dimensional
stratum, whose Euler characteristic can vanish. The supplied control is
therefore not excluded. This also identifies the surface/curve step that
a valid plane proof must retain, rather than using only etaleness and
chi(affine space)=1 in arbitrary dimension.

## 6. Verdict and first remaining obligation

**VERIFIED — verdict: OPEN.** There is no UNIFORM THEOREM here and no
REFUTED verdict for the stated actual polynomial Keller candidate. The
finite-valued boundary dictionary is exact, but the supplied intermediate
chart has no affine normalizer centre. No affine E, (e_E,f_E), or collection
of finite d_z is forced here by its numerical row. Claiming a particular
control's cusp as that descendant would discard the actual source.

**VERIFIED (what has been decisively tested).** The identification
(mu_D,deg c)=(e_E,f_E) is wrong on the supplied rational same-J carriers:
their infinity and affine pairs differ in the displayed table. The
stronger rational bridge that the (2,1) row forces a point of local degree
five is refuted by the explicit perturbation. The cost-five equality of
both rational families is explained by chi(U)=0, independently of their
one-pole charts. Neither scoped falsifier is a polynomial Keller
counterexample, nor is a numerical Euler profile a source construction.

**HYPOTHESIS (first unproved implication, precise target).** From the
complete SAME polynomial pair, its ramified prefix and the unremovability
assumption, produce its actual finite-valued descendants E_i and prove

    sum_i sum_(z in E_i)(d_z-e_i) >= mu - sum_i e_i.          (3)

The sums must cover all actual missing components in the same Y.
Equivalently, if only some components are produced, their own total cost
must already be at least mu; nonnegativity then handles the others.
The chart yields only the infinity block size h and its infinity map.
No theorem connects that block to the affine branch divisor/lengths in
(3). In particular the full polynomial expansion is required to decide
the descendant centres; negative residual powers alone can cancel against
the fractional-power approximation and cannot certify a pole of Q.

**VERIFIED (BEFORE/AFTER).** BEFORE: all admitted hypothetical noninvertible
plane Keller sources with mu>=5 and all the existing reviewed restrictions.
AFTER: unchanged, for every mu and every row under discussion. No new
unconditional restriction is claimed. The four nonzero rows and the
zero-limit family remain open on the actual source. No minimal realized
low-cost polynomial-source configuration is constructed: doing so would
be additional mathematics, not a refutation by the rational controls.

**HYPOTHESIS (recommended next input).** Require a concrete complete-pair
specialization lemma identifying the finite-valued descendant valuations
and the ramification divisor of their normalized affine image maps, with
the lower bound (3). Do not open a successor to recompute the Euler or
infinity-degree identities. Without such new input the uniform candidate
should stay OPEN at this exact source adapter.

## 7. Verification and provenance

**VERIFIED (checks and limits).** check.py uses exact rational functions
over Q. It checks 112 identities/rejections, including full same-source
Jacobians, birational inverses, normalizer eliminations, actual C0
coefficients, the perturbed approximation, finite-point cubic orders,
automorphism inverse identities, the threefold map and boundary charts.
Negative control: P=[x(y-1)]^5,Q=y has nonconstant Jacobian
5x^4(y-1)^5. Deliberately adding v to the rational mate breaks its full
Jacobian; doubling the residual coefficient makes the leading Jacobian
two. Adding x to an automorphism mate is also rejected. These checks
are not a finite search for all polynomial sources. The universal
control-family degree/cost calculation and Euler identity have the
complete arguments above; the candidate has no proof or refutation.

**VERIFIED (read depth and failure trace).** Zoladek's local primary text
was read at Proposition 2.3, (3.13)-(3.14), Definition 3.13, Lemma 5.5,
and Definition 6.3 / Propositions 6.5-6.9; source file hash is frozen.
Orevkov's archived primary PDF was read from Git in memory, pp.6-7
(Lemmas 4.1-4.2, Corollary 4.3 and the Euler computation), with its
Lemma 2.1 and source adapter read in the archived text/proof. PDF SHA256:
f80d4a7d7e04987ce7dece58f33cff20ea9210183ca3ffd4488f39a2147532db.
No third-party text or renders were written here. The initial path check
found the owned directory absent; apply_patch created it. The absent
working-tree Orevkov adapter was traced to its c63b7036 archived path,
listed in freeze.json, before using it. There were no failed checker
assertions or unexplained mathematical outputs in this run.

**VERIFIED (replay).** From the repository root run
`MPLBACKEND=Agg /Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/one-pole-boundary-cost-20261022/check.py`.
The checker writes only checks.json and freeze.json in this owned directory.
freeze.json hashes the script, result, handoff, checks, read inputs and
archived primary evidence. No shared state was edited, no Git mutation
was performed, and no independent reviewer was called.
