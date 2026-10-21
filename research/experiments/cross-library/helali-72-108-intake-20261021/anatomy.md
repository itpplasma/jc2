# Method anatomy at c530fe44e5f53b17840110931803e7c7c5a24cde

VERIFIED — This is a source/code reading plus local exact replay, not an
independent proof of the imported GGHV reduction. Line references below are
relative to the extracted `runtime/exact_replay/` unless otherwise stated.
The paper read is the local six-page v1.0.1 PDF, especially pp.3–5; primary
LaTeX is `paper/jc2_72_108_exact_exclusion.tex` in the pinned external clone.
`adjudication.md` records the independently authored external audit that was
read; its substantive algebraic checks used below were replayed here.

## From the original plane source to coefficients

VERIFIED — Keep the original P,Q in S=C[x,y], J(P,Q)=kappa in C*, and the
actual full normalization A throughout the source statement. Write P0,Q0 for
the **different**, transformed pair. GGHV Proposition 4.3 (arXiv v1 pp.10–12,
local extracted text lines 492–628) concludes that a source in its exceptional
(8,28) corner yields P0,Q0 in C[x,x^-1,y] with J(P0,Q0)=x² and one of four
listed polygon supports. Its last map is x↦x^-1, y↦x⁴y; its Jacobian is -x²
(text lines 597–599). This map is not a polynomial source automorphism.
The final listed supports happen to have nonnegative exponents. Neither the
original full normalization nor its prime markings can be silently assigned
to these polynomials. Here the GGHV theorem is imported, not reconstructed.

VERIFIED — Helali's two exact polygon pairs, with convex hull understood:

| case | P0 | Q0 |
|---|---|---|
| 1 | (0,0),(1,0),(8,14),(8,16),(0,8) | (0,0),(2,1),(12,21),(12,24),(0,12) |
| 2 | (0,0),(1,0),(8,14),(8,16) | (0,0),(2,1),(12,21),(12,24) |

VERIFIED — These yield respectively 61+125 and 25+47 lattice coefficient
slots. There are no separate coefficient equations for “standard pair” added
by the implementation: the standard-pair/Newton theory supplies these supports,
nonzero vertices, and the transformed bracket. Missing slots are zero. Every
subsequent compatibility equation is from that bracket after substitution.
This finite support producer is precisely the degree-specific geometric input.

VERIFIED — Under P0↦rho P0(lambda x,mu y), Q0↦sigma Q0(lambda x,mu y),
the multiplier on x² in the bracket is rho sigma lambda³ mu. Set sigma to
its required nonzero value. Three nonzero P0 vertex coefficients, at (1,0),
(8,14),(8,16), can all be normalized to 1: their exponent matrix in
(rho,lambda,mu) has determinant 14. A torus monomial map of nonzero determinant
is surjective over C (solve its integer Smith normal form by root extraction).
No genericity assumption is needed. These are a1=a8=c8=1, where c8 is the
t^8 coefficient of C below. Constant terms of P0,Q0 are discarded since they
do not enter the bracket. Other vertex nonvanishings are **relaxed**; exclusion
of the resulting larger system is sufficient. Counts after these choices:
181 variables in Case 1; 67 in Case 2, before elimination.

VERIFIED — Put t=xy² and z=y^-1. Then [t,z]=-1, x²=t²z⁴, and
x^i y^j=t^i z^(2i-j). If P0=sum P_i(t)z^i, Q0=sum Q_j(t)z^j, the exact
layer equation is

    sum_(i+j-1=k) (i P_i Q_j' - j P_i' Q_j) = delta_(k,4) t².       (Lk)

VERIFIED — Upper bands are P2=A, P1=B, P0=C; Q3=D,Q2=E,Q1=F,Q0=G.
The polygon dictates the following t-degree intervals (inclusive):
A,B:1..8; C:0..8; D,E:2..12; F:1..12; G:0..12.
Case 1 adds P_-l:0..8-l (1<=l<=8) and Q_-l:0..12-l (1<=l<=12).
These bounds are checked directly by exact lattice enumeration. The bracket,
not a Newton assumption, gives L4=2AD'-3A'D=t² and all lower equations.

VERIFIED — The displayed J1,J0 on paper p.3 / LaTeX lines 138–139 are the
complete formulas only in Case 2. In Case 1 the missing terms are

    J1_extra = -P_-1 D' - 3 P_-1' D;
    J0_extra = 2 A Q_-1' + A' Q_-1 - P_-1 E' - 2 P_-1' E
               - 2 P_-2 D' - 3 P_-2' D.

VERIFIED — `case1_descent_checkpoint.py:36–68` uses all band pairs in (Lk),
including these terms. The stock replay's symbolic five-equation check alone
would not establish this. `check.py` exhibits the nonzero omitted term -5t²
for P_-1=t,D=t². This is a display limitation, not a failure of the replay.

## First block and the number fields

VERIFIED — `exact_core.py:9–38` starts with
A=t+a2 t²+...+a7 t⁷+t⁸, D=d2 t²+...+d12 t¹².
Ascending powers in L4 solve the eleven d's with integer pivots 1,3,...,21.
Six residual polynomials in a2,...,a7 remain, with no variable division.
`build_firstblock_exact.py:6–32` constructs their primitive Q-ideal.
The local Singular exact modular standard-basis/FGLM replay gives dimension
0, vector-space dimension 35 and exactly the archived six lex polynomials.
The stock verifier checks irreducibility and that these points satisfy the
original residuals; the separate local ideal computation closes the converse
coverage gap. `rederive.py` additionally checks input and checkpoint provenance.

VERIFIED — The lex polynomial is H(u), u=a7, of degree 35 with only exponents
0,7,14,21,28,35; the other five relations determine a2,...,a6 linearly.
Write K35=Q[u]/(H), to avoid confusing this field with Frac(C[P,Q]).
Its 35 embeddings account for every complex first-block point; later free
parameters remain arbitrary complex scalars. H(0)!=0, so u is invertible.
`exact_core.py:158–202` evaluates A,D in K35 and solves L3 and L2 over this
field: B,E have two free parameters r,s; C,F add h, for three parameters.
The normalized c8=1 enters the inhomogeneous L2 at lines194–199.

VERIFIED — In the h≠0 branch, `build_degree5.py:5–23` substitutes old
(h,u1,u2)=(u^5 h,u^6 u1,u^5 u2), divides the six equations by respective
nonzero powers u^(6,5,1,0,6,5), and checks that all coefficient powers of u
are multiples of7. Thus only v=u^7 remains. It gives an explicit polynomial
v=PHI(w), checking G(PHI(w))=0 modulo
F(w)=w⁵-w⁴+3w³+3w²+26, where H(u)=G(u^7).
The irreducible degree-five fields Q[v]/G and L5=Q[w]/F are isomorphic:
the checked homomorphism between degree-five fields is injective and hence
surjective. This is field descent, not selection of one real/conjugate root.
The residual seventh-root scaling explains why a degree-five coefficient
field can suffice; it is verified by coefficient covariance, not assumed for
other polygons. All three pre-division unit identities stay over K35.

## What actually kills the cases

VERIFIED — Case 2: after L3,L2, `case2_exact_generate.py:7–35` solves G1..G12
using L1, producing seven compatibilities, then takes the nonzero t coefficients
of L0 (18). There are 25 distinct residuals in K35[r,s,h]. Code indices
(0,1,7,9), **zero-based**, alone have a unit certificate. The first two come
from L1 compatibility; the other two are coefficients of t² and t⁴ in L0, as recorded in
`rederive.json`. Their degrees are3,3,4,4. A degree 8 multiplier bound creates
165 rows and182 columns over K35 (`reconstruct_case2_certificate.py:55–74`).
Exact field elimination gives 1=sum T_i R_i. The nonzero multiplier term
counts are23,20,14,11. This is the killing mechanism: lower-band compatibility
cannot be satisfied on the finite first-block points. L4 alone is consistent.

VERIFIED — Case 1: `case1_descent_checkpoint.py:36–103` introduces two new
bands at each layer1,0,-1,-2,-3 and solves exact field-linear systems. Their
compatibility counts are0,2,2,4,5; there are six free parameters
(r,s,h,u1,u2,u3) and13 residuals q0,...,q12. Layers below -3, and their remaining
coefficients, are never imposed: dropping necessary conditions enlarges the
set and is sound for exclusion. The checkpoint was regenerated locally and
matched the pinned hash, not merely read back.

VERIFIED — The first residual is exactly nonzero_scalar*(s²-c²)², with
c in K35 nonzero. Both signs occur. On each branch q6-lambda q2=S Lambda²,
where S in K35* and Lambda=r+alpha h+beta u2+gamma. Exact reconstruction
checks this identity and S!=0, so Lambda=0 over C. Four residuals then vanish
and two are redundant. An invertible affine shift of h makes the u3 coefficient
of q2 exactly b*h, with b in K35*. These facts were checked separately in
`check.py`; the current cascade script computes this square-based elimination
but does not itself explicitly assert the entire square identity.

VERIFIED — Retained pre-division equations are original residual indices
[2,4,5,8,9,10,11] in variables(h,u1,u2,u3). The h=0 unit certificates use
nonzero multipliers only on the **first six**, hence original indices
[2,4,5,8,9,10]; the seventh multiplier is0. Each branch identity is exactly1.
They were constructed by Singular `lift` and independently multiplied in
`reconstruct_h0_certificates.py`; the replay rechecks saved source hashes,
regenerated generators and products. Their term counts are11,6,6,6,6,6,0.

VERIFIED — For h≠0, q2 gives u3=N/h (`derive_hne0.py:41–47`). Homogenize
substitution, then remove common powers of h **only on this stratum**.
Six equations remain, from original indices [4,5,8,9,10,11], of degrees
7,7,8,8,8,7 and term counts30,30,40,40,40,30 after field descent. The hard
identity uses only the first four, thus original indices [4,5,8,9]:

    h = T1 E1 + T2 E2 + T3 E3 + T4 E4.

VERIFIED — Its multiplier supports have100,99,93,93 monomials. The support
was found modulo71; expanding the385 L5 coefficient unknowns gives1925
rational unknowns and402 L5 rows, hence2010 scalar rows. A selected1925-row
minor has determinant10 modulo71. This proves nonsingularity over Q after
checking denominators; it does not prove the polynomial identity. FLINT
rebuilds the Q-system, solves it exactly, and checks every scalar row before
serialization (`hard/reconstruct_h_certificate.py`). The replay reads the
89,105,967-byte text and checks every row using gmpy2:13,410 field products,
335,250 scalar products, zero residual. The exact coefficient identity, not
the modular support search or its determinant, is the proof.

VERIFIED — h≠0 is therefore contradictory. h=0 was excluded before any
variable division, so the entire branch is empty. The second branch is
transported by(h,u1,u2)↦(h,-u1,-u2), with equation signs(1,1,-1,-1,-1,-1).
The replay checks this polynomial system identity and the branch1 membership;
branch2's membership follows by this ring automorphism. It does not perform a
second independent huge direct multiplication. The core statements above
mean “used by the supplied certificates,” not inclusion-minimal unsatisfiable
subsystems. No short conceptual replacement for these finite identities was
found or claimed.

VERIFIED — Characteristic zero enters the original reduction, root/derivative
and field arguments, divisions by rational integers, separability, and the
distinct sign split. The identities use Q-number fields; they apply to every
complex embedding. Mod71 is a construction tool only; no modular emptiness
is promoted to characteristic-zero emptiness. Bad characteristics and primes
in coefficient denominators are not covered by this packet.
