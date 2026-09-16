# Individual transverse residue image and polynomial boundary values

2026-09-16. AUTHOR-PROOF; independent review pending.
This is an original polynomial-source theorem, not a universal degree-one theorem.
No novelty claim is made for polynomial parametrizability of a boundary curve.
The new usable output of this calculation is the EXACT individual residue image
and its complete native transverse action.

## 1. Objects: keep the two different sorts of places separate

Write R=C[x,y], p=P, q=Q, J(P,Q)=kappa!=0, K=C(p), L=Frac(R),
S=K tensor_{C[p]}R. Let N_q be the integral closure of K[q] in the ORIGINAL
field L and T=Spec(N_q) minus Spec(S). Fix ONE closed missing point v in T.
Its residue field E=kappa(v) is a finite extension of C(p). It is NOT L and
is not a terminal angular/source-root auxiliary field. Write q_v in E for
the finite value of q at this point.

The original-source individual residue map is

    rho_v:R -> E,        rho_v(f)=Res_v(f dq),
    I_v=rho_v(R) subset E.                                      (1)

It is C[p]-linear and kills D_Q R, where

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa.                     (2)

The original generic-source principal-parts surjectivity of reviewed R14-P2
implies that the localization rho_v:S->E is SURJECTIVE. In particular
C(p) I_v=E. This statement retains the full E-valued residue. A trace to K,
or a sum of distinct geometric places over the same q-value, is not used.

Let D be the unique derivation of E extending d/dp. Put

    N_p=integral closure of C[p] in E,
    Gamma^p_r=sum_{j=0}^r C[p] D^j N_p,
    Gamma^p=union_{r>=0} Gamma^p_r.                             (3)

A point w of Spec(N_p) is a place of the RESIDUE FIELD E over a finite
p-value. Its ramification r_w is unrelated to the ramification e_v of q
on the original generic P-fibre. They must not be identified.

## 2. The literal native equation giving transverse residue surjectivity

**Lemma TS.** The map rho_v intertwines D_P and D:

    rho_v(D_P f)=D rho_v(f).                                   (4)

Moreover D:I_v->I_v is SURJECTIVE, with an explicit polynomial-source
preimage for every residue class.

**Proof of (4).** This may be checked after the one geometric extension of
K. At the chosen original point, absorb a unit in the local parameter so
q=q_v+s^e. On the coefficient field D_P acts by the unique extension D,
and D_P q=0 gives

    D_Q=(e s^(e-1))^-1 partial_s,
    D_P=D-(D q_v)/(e s^(e-1)) partial_s.                       (5)

For f=sum a_j s^j, rho_v(f)=e a_{-e}. The second term of D_P could affect
this coefficient only through j=0, whose derivative is zero. Thus (4)
holds at each geometric point separately and descends to the E-valued
residue. Equivalently it is the compatibility of residues with Lie
derivatives, since the Lie derivative of dq under D_P is zero. The use
of geometric parameters does not assume an e-th root in E itself.

**Constructive surjectivity.** For any f in R take the polynomial

    H(x,y)=integral_0^x f(t,y) dt.

Direct native differentiation, using the WHOLE constant Jacobian, gives

    f = D_P(P_x H)+D_Q(Q_x H).                                (6)

Indeed P_x D_P+Q_x D_Q=partial_x, and

    D_P(P_x)+D_Q(Q_x)=partial_x(J(P,Q))/kappa=0.

Apply rho_v to (6). The second summand is the residue of d(Q_x H), hence
zero INDIVIDUALLY. Therefore

    rho_v(f)=D rho_v(P_x H),                                  (7)

and P_x H is an actual polynomial in R. This proves the lemma. There is
no finite-generation hypothesis, abstract source substitution or dropped
lower native term in this calculation. QED.

Equation (6), rather than an assumed coherent Brieskorn lattice, is the
specific native source equation used below. For a nonconstant Jacobian,
its extra term is (J_x/J)H and cannot be discarded.

## 3. A differential-image classification, including the finite-lattice step

**Lemma DI.** Let E/C(p) be any finite function-field extension and let
I subset E be a C[p]-submodule such that C(p)I=E, D(I) subset I, and
D:I->I is surjective. With (3), one has

    I=Gamma^p,      H^1_dR(Spec N_p)=0.                       (8)

Consequently there is z in E with

    N_p=C[z],       E=C(z),       p=p_v(z) in C[z].            (9)

**Proof of I subset Gamma^p.** At a finite p-place w, take p-c=u^r over C.
For i in I and j>=0, the element (p-c)^j i lies in I and has a rational
primitive under D. Its differential therefore has zero residue at w:

    0=Res_w((p-c)^j i dp)=r [u^(-r(j+1))]i.                 (10)

This kills ALL negative integral-character coefficients, individually
at every w, not only their trace or sum. The completed derivative lattice
is exactly

    (Gamma^p_l)^ = C[[p-c]]*1
          direct-sum_{a=1}^{r-1} C[[p-c]]*u^a*(p-c)^(-l). (11)

Thus (10) says that i belongs locally to the union of these lattices.
Each individual rational i has only finitely many poles and a finite
principal part at each. Choose ONE finite l large enough for those
principal parts. Membership in Gamma^p_l is detected by localization and
completion of finite C[p]-modules. This proves i in Gamma^p_l globally.
We have not completed an arbitrary infinite module I and inferred
membership from that completion.

**Proof of Gamma^p subset I.** Since N_p is finite over C[p] and I has
full generic span, a nonzero d(p) satisfies d N_p subset I. Derivative
stability gives

    sum_{j=0}^R C[p] D^j(d N_p) subset I                     (12)

for every finite R. Locally write d=(p-c)^m times a unit. For a basis
u^a, 0<=a<r, the j-th derivative of (p-c)^m u^a is

    product_{b=0}^{j-1}(m+a/r-b) * u^a*(p-c)^(m-j).        (13)

For a=0, the m-th derivative gives a nonzero constant. For a>0, the
coefficient is never zero and generates every required fractional pole
ladder. For each fixed Gamma^p_l, take R at least l plus every finite
multiplicity of d. Formula (13) then shows that the finite module on the
left of (12) contains Gamma^p_l after completion at every finite place.
Units and completed coefficient derivatives are handled by Leibniz;
localization/completion of these FINITELY generated derivative modules
commutes with their construction. Faithful membership detection gives
the global inclusion Gamma^p_l subset I. Taking the union proves (8)'s
first assertion.

**The de Rham step.** Put H=(dp)^-1 Omega^1_{N_p/C}. The inclusion of
complexes

    [N_p --D--> H] -> [Gamma^p --D--> Gamma^p]

has acyclic quotient. In the local nonintegral character a, 1<=a<r,
D maps u^a(p-c)^(-j) to (a/r-j)u^a(p-c)^(-j-1), with nonzero
coefficient; the target quotient starts one step later because H already
contains the first fractional pole. The integral character contributes
nothing to the quotient. This is precisely the finite-place complex
calculation in R14-P2, now applied to the SPECIFIED field E over C(p).
Hence Gamma^p/D Gamma^p=H^1_dR(Spec N_p). Surjectivity of D on I=Gamma^p
makes this zero.

The smooth connected affine complex curve Spec N_p has de Rham dimension
2g+b-1, where g is the genus of its smooth projective completion and b>=1
is its number of removed points. Zero dimension gives g=0,b=1, hence
Spec N_p is A1 and (9) follows. QED.

The formula (11) is consumed from R12-01 at its exact field-valued scope;
no coefficient scheme is replaced by its reduced locus or fraction field.
This lemma is not a stable-lattice bound for a marked source: it identifies
an often INFINITE derivative saturation exactly.

## 4. The actual individual residue image

**Theorem RI.** For every closed missing point v of the actual generic
P-fibre of a polynomial Keller pair,

    rho_v(C[x,y])=Gamma^p,
    N_p=C[z_v],  p=p_v(z_v) polynomial.                       (14)

**Proof.** The original-source map has full generic span by (1). Lemma TS
supplies derivative stability and surjectivity, with literal polynomial
preimages. Apply Lemma DI. QED.

The result is per original point v. Several points with the same q-value
are not combined, and no unramified q-puncture is omitted.

## 5. A genuine individual-place contradiction: finite-p poles of q_v

**Theorem BV.** In the same parameter z_v as in (14), the boundary value
q_v is also polynomial:

    q_v=q_v(z_v) in C[z_v].                                   (15)

**Proof.** Original-source principal-parts surjectivity supplies f_0 in S
such that f_0 dq has ONLY a simple pole at v with residue 1. Its principal
parts can be zero at the other finite-q missing places. This assertion is
made over the closed point's residue algebra; after geometric extension
it is the tuple of simple poles with residue 1 at its conjugates, not a
trace that would lose individual data. It descends by the affine
principal-parts sequence. Clear the finitely many p-denominators to get
f in R and nonzero g(p) in C[p] such that f dq has residue g(p) and no
higher pole at v.

For EVERY integer m>=0, Q^m f is an actual polynomial in R. Since q is
regular at v, the simple-pole condition gives the exact individual
identity

    rho_v(Q^m f)=g(p) q_v^m in I_v=Gamma^p.                   (16)

Suppose q_v had a pole of order b>0 at a finite p-place w of E. If
p-c=u^r and ord_w g=r h, choose m=r M with M b>h. Then

    ord_w(g q_v^m)=r(h-Mb)<0.                                (17)

Its nonzero LEADING coefficient has exponent divisible by r. Formula
(10)/(11) forbids precisely this coefficient in Gamma^p. Lower terms
cannot cancel a nonzero leading Laurent coefficient. This is a
placewise higher-coefficient contradiction, deduced from the native
polynomials Q^m f and the native primitive equation (6). Therefore no
finite-p pole of q_v exists, so q_v belongs to N_p=C[z_v]. QED.

This produces a contradiction for a specific proposed boundary behavior;
it does not prove that the entire missing set T is empty. In particular
we do NOT assume E=C(p,q_v). The polynomial parametrization may still
have a nontrivial degree onto its image.

## 6. Exact pole growth: why this does not prove Brieskorn finiteness

Let d_v=deg p_v(z_v). The total finite different for the polynomial map
p_v:A1_z->A1_p is d_v-1. R12-01's exact finite-place formula gives

    dim_C(Gamma^p_r/N_p)=r(d_v-1).                            (18)

If d_v>1, the ACTUAL residue image I_v is not a finite C[p]-module.
Since rho_v factors through the actual Brieskorn module R/D_Q R, that
module is then not finite either. If d_v=1 this individual quotient is
finite, but no control of its kernel or of the other places follows.

Thus a finite set of original punctures does not imply a pole-order
bound. The native equation (6) forces the residue image to contain the
complete allowed fractional ladders. The residue conditions kill the
integral ladders instead. These are different statements.

The R12-09 finite-generation-to-automorphy theorem is therefore not
applicable merely from (14)-(15). This calculation has supplied the
exact image and the exact unbounded growth, not assumed its finiteness.

## 7. Dependencies, controls and evidence

Pins: R14-P2 f6176582959f98af00eb45a2a3be2e765b3fa282 (note 02, individual
principal-parts surjectivity); C0 55515c490756ad1c0de3b97f4c98963570351c85
(reviewed interface); R12-01 39e33fe4faa96de370ff17f57253df5a8c3da988
(note 02, completed lattice and exact growth); R12-09
d5c1bf8dbff5f7b4ed824cc74564d5e2f52e595a (note 08, exact Brieskorn module
and conditional finite-generation theorem). No other archival results
are needed. Affine principal-parts attachment uses Stacks tag 01XB.

`python check_transverse.py > transverse-results.json` passes 6558 exact
assertions with Python 3.13.5 / SymPy 1.14.0. It compares falling-factorial
lattices with repeated symbolic differentiation, tests (6) on 72 complete
native monomials and rejects the nonconstant-Jacobian variant, verifies
all individual moment actions, and tests finite-p pole exclusion against
an independent residue oracle. Finite ranges calibrate the proofs, not
replace their unbounded quantifiers.

A two-infinity control p=z+1/z on E=C(z) has N_p=C[z,z^-1]. The element
z/(z^2-1) gives a dp=dz/z, so D is not surjective on Gamma^p. This rejects
any proof of (9) that forgets the residue/primitive condition. The
polynomial map p=z^d with d>1 retains all fractional pole ladders and
shows directly why (14) is not a finite-generation theorem. Neither
curve control is a polynomial plane Keller counterexample.
