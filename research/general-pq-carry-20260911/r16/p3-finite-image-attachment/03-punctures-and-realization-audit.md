# P1/U2 puncture dictionary and exact realization audit

2026-09-16. AUTHOR-PROOF / local-model audit, independent review pending.
Notation is that of note 01; the open source is the cylinder V, not A2.
This distinction is retained in every module below.

## 1. The exact generic P-fibre and all its punctures

Put K=C(p), A(w)=p+1-(w^3-3w). On the generic P-fibre of V,

    x=u=A(w), y=A(w)^(-1)+A(w)*w,
    q=(p+1)w-w^4/4+3w^2/2,
    dq=A(w)dw.                                        (1)

The source ring and finite normalization in the SAME field K(w) are

    S=K[w,A(w)^(-1)], N=K[w].                          (2)

N is the normalization of K[q]: w satisfies the monic quartic of note 01,
and N is normal. The three geometric roots alpha_i of A are distinct for
generic p. Each is a separate missing point, and

    q-q_i=(3/2)(1-alpha_i^2)t^2-alpha_i*t^3-t^4/4,
    t=w-alpha_i.                                      (3)

Thus each finite puncture has ramification 2, matching a_E=2 and
h_E=deg(P|E)=3. The differential dq has zero residue and NO principal part
at each of them, although y has a pole. No trace or sum over the three
places is used to reach this conclusion.

The fourth projective puncture is w=infinity. There q has pole order four.
In original coordinates x~-w^3, y~-w^4. Using coordinates p,t=1/w gives

    dx wedge dy=A(w) dp wedge dw ~ t^-5 dp wedge dt,

so its canonical puncture label is -4. This is the generic-fibre pole
valuation, not the G-horizontal B_inf of note 01. Resolving its separate
source-infinity cluster does not change the selected E attachment data.

All ramification is accounted for:

    3*(2-1)+(4-1)=6=2*4-2.

Neither a missing local degree nor an inconsistent Riemann-Hurwitz count
is available as a contradiction in this model.

## 2. Componentwise principal parts pass exactly

After a geometric extension k/K, partial fractions give

    S_k/N_k = direct-sum_(i=1)^3 PP(w-alpha_i).

For each separate summand,

    d(t^-j)=-j*t^(-j-1)dt, j>=1,
    coker(d:PP->PP_Omega)=k*Res.

The Hamiltonian derivation on the fibre is delta=A(w)^(-1)partial_w and
delta(q)=1. Consequently pp((delta f)dq)=pp(df), just as in P1's LC
calculation. The source differential in (1) is regular at every finite
missing place. A higher coefficient of x or y cannot be substituted for a
principal part of dq. The checker also retains e=1 local controls; this
particular model has three e=2 finite points, not e=1 finite points.

## 3. Even the transverse residue homotopy has a localized realization

Let R_V=C[x,x^-1,y]=C[u,u^-1,w]. Its functions P,Q and the induced
Hamiltonian derivations D_P,D_Q are regular on V. The y-derivative on R_V
is surjective: a Laurent polynomial in x with polynomial y-dependence has
a primitive with respect to y in the same ring. For such a primitive H,

    f=D_P(P_y H)+D_Q(Q_y H).                         (4)

This is the y-version of P1's x-homotopy. It follows from
P_y D_P+Q_y D_Q=partial_y and differentiation of J_(x,y)(P,Q)=1.
It is not a claim that these derivations preserve the smaller C[x,y].

Explicitly, in the u,w chart,

    P_y=H0'(w)/u, Q_y=(u+w H0'(w))/u, H0=w^3-3w,
    D_P=((u+w H0')partial_u-w partial_w)/u,
    D_Q=(-H0' partial_u+partial_w)/u.

For f=u^i w^j, i any integer and j>=0, the primitive
u^(i+1)w^(j+1)/(j+1) verifies (4). The proof is all-index; the checker
independently differentiates twenty Laurent monomials as regression tests.

The residue field of the closed missing point before geometric splitting
is E_res=C(w), with p=w^3-3w-1. Its normalization over C[p] is C[w], and
q_E=3w^4/4-3w^2/2 is polynomial in the SAME w. P1's abstract differential-
image lemma applies to the residue image of R_V as well: full generic span
follows from (2), derivative stability from the Hamiltonians, and derivative
surjectivity from (4). It gives the derivative saturation Gamma^p, not a
finite C[p]-lattice. The finite different has total degree two, so the
successive lattice quotients have dimension 2r at derivative depth r.
There is no finite-p pole of q_E to which P1's boundary-pole contradiction
could apply.

The full higher-moment identities are unchanged. In a local parameter
q=q_E+s^e, put M_l(f)=Res((q-q_E)^l f dq). Then

    M_l(D_Q f)=-l M_(l-1)(f),
    M_l(D_P f)=D M_l(f)+l(D q_E)M_(l-1)(f),
    M_l(Q f)=q_E M_l(f)+M_(l+1)(f).

Thus omitting transgression or imposing an arbitrary finite jet cap would
reject this exact model for an invalid reason. Equation (4) is included
to show why even a native-looking homotopy alone does not certify the
full polynomial-plane source. The original ring remains a required input.

## 4. U2's escaping-branch test fails at an explicit premise, not a residue

For each finite w0, the path u->0 with w=w0 gives actual ORIGINAL-coordinate
escape: x->0, y->infinity, while (P,Q) tends to the point (4) of note 01.
Because Y->A2 is finite and V=Y\E, the nonproper-value set of V->A2 is
EXACTLY d=0: the map is proper off that image, and every point of E is
approached by points of V.

This curve is not an affine-line component. Its normalization is A1, but
the node already prevents the curve itself from being isomorphic to A1.
U2's no-affine-line-component consumer requires the latter, not merely a
polynomial parametrization or one place at infinity.

There is no polynomial graph q=q0(p). At p=-1, the three values w=0 and
w=+/-sqrt(3) give q=0 and q=9/4. In field terms,

    [C(w):C(p_E)]=3, C(p_E,q_E)=C(w).

Thus q_E is not in C(p_E). The initial root of the generic-fibre branch
already depends algebraically on p through w^3-3w=p+1. U2's constant-unit,
p-independent root recursion producing coefficients in C[p] has NOT been
produced here. Replacing those algebraic branches by a single polynomial
q0(p) would be precisely the missing descent, not a consequence of dq
having a polynomial primitive on the normalized fibre.

Likewise q is single-valued and exact on the source curve even though a
loop around q_i permutes its local square-root inverse sheets. This
monodromy is compatible with the primitive (1); it is not by itself a
contradiction to a polynomial primitive.

## 5. Pass/fail matrix: do not relabel a local control as a Keller pair

PASS on the stated local/normalized source:

- exact rational original-coordinate J=1, with no critical point on V;
- genuine nonconstant finite image E, reduced actual image equation d;
- a_E=m_E=2, c_E=2 and separate same-image affine attachments;
- both finite and infinity contracted positive exits;
- all selected fibre, index, joint pole and canonical divisor equations;
- an actual connected original-plane blowup tree and exact intersections;
- all finite/pole generic-fibre labels and local degree accounting;
- componentwise principal parts and the localized transverse homotopy;
- polynomial boundary values with their full ramified C[p]-module image.

FAIL, explicitly, for the ACTUAL polynomial-plane contract:

- P,Q are not in C[x,y]: they have affine x=0 poles of orders 6 and 8;
- V has the nonconstant unit x=u and is not an affine plane;
- the missing divisor in the finite normalization is principal, violating
  note 02's missing-divisor basis condition for a full original source.

NOT ESTABLISHED:

- a polynomial Keller pair realizing this or every survivor configuration;
- impossibility of all contracted attachments for an actual Keller map;
- coverage of every hypothetical nonautomorphism by a component with c_E>=2;
- degree one or any unrestricted four-inverse construction.

The controller's note 08 explicitly retains the c_E>=2 coverage issue.
The target prompt's proposed implication from eliminating this class to
eliminating ALL finite-image configurations is therefore an additional
unsupplied implication, not an imported theorem.

## 6. Dependencies and evidence scope

Read completely as mathematical inputs: P2 notes 01-05 and STATUS; P1 notes
00-05 and STATUS; U2 continuation notes 00-06; R15-C0 boundary/residue review
02, positive-controls review 07 and late-return review 08. Pins are recorded
in 00-provenance-and-contract.md. No claim is made to have rerun every source
packet's checker or performed a repository-wide gate.

Our check_attachment.py independently verifies the implicit equation by a
quartic discriminant, full substitutions and Jacobians, the literal blowup
charts, every selected fibre equation and the whole source canonical lattice,
individual generic-fibre expansions, native localized homotopies, sharp
finite-cluster matrix controls, and four separate inverse identities on a
nontrivial polynomial AUTOMORPHISM CONTROL. It does not assign those inverse
identities to the degree-four local model.
