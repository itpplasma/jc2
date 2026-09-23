# An integral leading root need not supply a finite-target place

23 September 2026. AUTHOR-PROOF, pending fresh independent review.
Owner: astra_row8c_global_bridge. Reader: the row-8c controller and an
independent reviewer of the proposed bridge to the complete marked cover.

The reviewed first leading-integral theorem forces additional roots of
integral multiplicity in a visible first-free face. A proposed producer
would turn such a root into a missing prime and then use the complete
cover to exclude it. This note isolates the first unsupported step:
even on the original polynomial plane, such a root can have **no
finite-target divisorial place above it after any further blowups**.

The construction below passes both reviewed leading-integral tests for
both outputs, retains the same nonadmissible E/M carrier and nodal
restriction, and preserves arbitrarily many E/M Laurent coefficients.
Its Jacobian is one on the whole source line y=0 but is not constant
globally. Thus it refutes the inference from those weaker premises. The
producer that uses the FULL Keller equation remains OPEN.

## The original polynomial family

Work throughout in the original ring C[x,y]. Put

    B=x^3 y^2, t=xy, d=1/4,
    S=x(1-B)(1-4B)^2,
    T_N=x^(3N+3)y^(2N+1)(B-1)^(3N+1),  N>=1.

For lambda in C define

    P_(lambda,N)=S^2+lambda T_N-y,
    Q_(lambda,N)=S^3+(3/2)lambda S T_N+S-(3/2)xy.       (1)

These are actual polynomials, with no rational replacement of the source.
Use the same first-free charts as the reviewed GI1/GI2 packets:

    x=B/t^2, y=t^3/B,
    E: B=1+ts,       M: s=tw.

The toric predecessor D0 has t-order one and B transcendental. It is a
boundary divisor of a completion of the original plane. Extracting E
and then M uses two ordinary free blowups, with respective volume
orders one and two. M is a (-1) leaf. The full source boundary is an SNC
blowup tree of P2 and has the usual unimodular lattice and S3 boundary.
These source properties do not depend on (1).

The reviewed coordinate-pole lemma applies to v_E(x)=-2, v_E(y)=3:
every polar polynomial coordinate has even pole order. In particular
this same E has no global polynomial coordinate of pole one. No new
classification of arbitrary row-8c valuations is claimed.

**Theorem.** The family (1) has the following properties.

1. For every N>=1 and every lambda, P and Q have exact E poles (2,3),
   are regular at M, and have the same immersed nodal M restriction
   `(81w^2,-729w^3-9w)`. For any prescribed Laurent cutoff at E and M,
   increasing N makes (1) and its lambda=0 member agree through that
   cutoff.
2. Both outputs satisfy the first and second inverse-coefficient
   primitive tests GI1 and GI2. Their common fractional leading root
   is `u=(-16 B(B-1)(B-d)^2)^(1/2)`. The D0-leading P face is visible
   on y=0, has pole r=4, and has multiplicities 2,2,4 at 0,1,d.
   Thus d is precisely a nonzero integral-multiplicity root of the
   kind forced by the reviewed visible-face theorem.
3. At lambda=0 the first free exceptional divisor above
   `p=(t=0,B=d)` maps nonconstantly to the affine target. At every
   lambda!=0, there is **no** valuation v centered at p, with
   v(t)>0 and v(B-d)>0, for which v(P)>=0 and v(Q)>=0. In particular
   no divisorial place above p, on any further resolution, maps to
   the affine target.
4. The Jacobian of (1) satisfies
   `J(P,Q)|_(y=0)=1` and `J(P,Q)|_(x=0)=1-3y/2`.
   The family is dominant and is not Keller for any N or lambda.

The result retires only the root-to-finite-place inference based on the
listed source geometry, GI1/GI2, line Jacobian, and marked local data.
It does not give a Keller counterexample or a row-8c finite covering.

## Marked data on the same source

In the D0 chart write

    A(B)=-16 B(B-1)(B-d)^2,
    b_N(B)=B^(N+2)(B-1)^(3N+1).

Then the exact identities are

    S=t^-2 A(B),       T_N=t^-3 b_N(B).                  (2)

At E, the leading part of S is `-9s/t`. At M it is `-9w`.
The valuations of the perturbations are

    v_E(T_N)=3N-2,         v_M(T_N)=6N-1,
    v_E(S T_N)=3N-3,       v_M(S T_N)=6N-1.             (3)

All these orders are nonnegative, and the M orders are positive.
Consequently (1) has the asserted poles and restriction. Increasing N
makes all four orders arbitrarily large. This proves agreement through
every chosen finite Laurent cutoff at the named E/M charts; it says
nothing about jets at D0 or at p.

Writing z=-9w turns the restriction into `(z^2,z^3+z)`.
Its derivative `(2z,3z^2+1)` never vanishes. The only distinct-point
identification is z=i and z=-i, and the tangent vectors at those two
points are independent. Hence its image has the asserted ordinary node.

On y=0, one has S=x and S_y=0. The polynomial T_N vanishes to y-order
at least three, so its first derivatives vanish there. Directly,

    P=x^2, Q=x^3+x, P_y=-1, Q_y=-3x/2,

which gives the first Jacobian restriction. On x=0, S=0, S_x=1, and
the perturbation and its first derivatives vanish. Thus P_x=0,
P_y=-1, and Q_x=1-3y/2, proving the second restriction. These identities
also prove dominance and failure of the global Keller hypothesis.

## Both leading-integral tests

The first two D0 layers are

    P=t^-4 A^2 + lambda t^-3 b_N + later layers,
    Q=t^-6 A^3 +(3/2)lambda t^-5 A b_N + later layers.

Take a square root alpha of -16 and put

    v^2=B(B-1),     u=alpha(B-d)v,     K=C(B,v).

Then u^2=A, so u is simultaneously a fourth root of the leading
coefficient of P and a sixth root of that of Q. Their GI1 differential
is the same. The exact primitive is

    u dB/B = d[ (alpha/2)(B-1)v ].                      (4)

For both outputs, the reviewed inverse-series formula gives the same
second coefficient

    v_2=lambda b_N/(4A).

Its differential is rational already over C(B):

    v_2 dB/B
      =-(lambda/64) B^N(B-1)^(3N)/(B-d)^2 dB.           (5)

Put H_N=B^N(B-1)^(3N). The only finite possible pole of (5) is d,
and its residue is a scalar multiple of H_N'(d). But

    H_N'=N B^(N-1)(B-1)^(3N-1)(4B-1),

so H_N'(d)=0. More explicitly,

    H_N(B)=H_N(d)+(B-d)^2 L_N(B),   L_N in C[B].

Consequently a rational primitive of (5) is

    -(lambda/64) [ integral L_N(B)dB - H_N(d)/(B-d) ].   (6)

The integral here is simply a polynomial antiderivative over C. This
proves GI2 for every N and lambda, without a coefficient cutoff.

The leading face of P is

    a(B)=A(B)^2=256 B^2(B-1)^2(B-d)^4.

Its B^2 coefficient is nonzero, so the corresponding monomial is x^2
and the face is visible on y=0. With m=2 and r=4, the roots 0 and 1
have nonintegral multiplicity ratio 1/2, while the distinct root d
has integral ratio one. This is a literal instance of the extra root
in the reviewed visible-face theorem, including its original support.

## Every further blowup above the extra root

At lambda=0, blow up p with B=d+tz. From (2),

    S|_(t=0)=3z^2,    y|_(t=0)=t|_(t=0)=0.

The exceptional divisor therefore has finite, nonconstant restriction

    (P,Q)=(9z^4,27z^6+3z^2).                            (7)

Now let lambda!=0 and let v be any valuation of C(t,B) centered at p,
with a=v(t)>0 and b=v(B-d)>0. This includes every prime exceptional
divisor above p on every sequence of point blowups. Since B and B-1
are units at p,

    v(S)=2b-2a,   v(T_N)=-3a,   v(y)=3a.                (8)

If v(P)>=0, the two negative candidates S^2 and lambda T_N must
have equal value: otherwise their unique smaller value is negative.
Thus 4b-4a=-3a, so b=a/4 and v(S)=-3a/2. Moreover

    v(S^2+lambda T_N)=v(P+y)>=0.

Use the exact factorization of the first two Q terms:

    S^3+(3/2)lambda S T_N
       =S[(S^2+lambda T_N)+(lambda/2)T_N].              (9)

The bracket in (9) has value -3a because its second summand has that
value and its first has nonnegative value. Therefore (9) has value
-9a/2. The remaining terms S and -(3/2)t have values -3a/2 and a.
They cannot cancel (9), and v(Q)=-9a/2<0. This proves assertion 3.

This argument ranges over all valuations centered at p. It neither
assumes that the first blowup resolves the map nor truncates the set
of subsequent infinitely near points. A divisor mapping generically
into A2_target would make both target coordinates nonnegative, so it
is excluded. A valuation whose center is elsewhere is outside the
statement.

## The remaining full-J producer

The proposed bridge fails at the inference

    integral-multiplicity root of the actual leading face
      + GI1/GI2 + original support + the marked E/M data
    ==> a finite-target missing-prime valuation above that root.

The family provides no control satisfying J=kappa globally. The
unrestricted producer must use that hypothesis to prevent the loss
of the finite-target place. A precise continuation is the following
local-to-global statement, still OPEN here:

> For an actual original polynomial Keller pair on the first-free
> carrier, determine whether an integral-multiplicity root forced by
> GI1 must admit some valuation above it on which BOTH outputs are
> regular. If not, identify its allowable simultaneous-pole Newton
> configuration and the additional actual covering marking needed
> to exclude that configuration.

The test must retain all later output layers: they can change the
first nonzero terms over the root without changing the marked E/M
data. The current construction identifies an exact configuration to
test, not a proof that every full-J configuration has that form.

Dimension two enters through the original two-variable residue chart,
the surface blowups and their one-dimensional residue fields. No
inversion criterion is asserted in any dimension. The three-variable
normalization control therefore remains untouched. The formal
nonstub control, c3, the etale C* x A1 control and the earlier unbounded
tails all remain compatible: none supplies the omitted global Keller
hypothesis on this original-plane family.

## Evidence and dependencies

`check.py` verifies the original coordinate identities and line
Jacobians for N=1,2,3, with symbolic lambda. It also uses the rational
normalization B=1/(1-z^2) to check (4), and a separate Newton-leading
resultant to test the impossibility of simultaneous cancellation at p.
The all-N and all-valuation conclusions are proved above; finite checks
are calibration. The packet is frozen by the exact base commit and
patch digest in `freeze.json`; no authoritative files are edited.

The reviewed coordinate-pole obstruction is in
`row8c-stub-producer-low/proof.md` and its Luna review. The first-free
chart also appears in the author-level `row8c-nonmonomial-poleone-low/`
packet; its transformations are proved again here. GI1 is reviewed in
`row8c-nonmonomial-poleone-max/`, GI2 in
`row8c-second-leading-integral-low/`, and the exact support formulas
in `row8c-multichart-support-low/`. Their existing reviews are preserved.
The GI computations and the new family are proved directly here.
