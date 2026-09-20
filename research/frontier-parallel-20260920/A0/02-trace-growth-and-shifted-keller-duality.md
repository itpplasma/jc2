# A0-02 — Exact trace growth and the valid Keller differential adapter

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**

Dependency: A0-01 at commit `72c138c322007c263042350196efa5e2219c4039`,
blob `327f9c10240cecbfe494075a2a5c886077ccc93b`. Initial pre-write main refresh
returned that commit. The proof-clarification update was based on live main
`9bb084063710bc6f58dba2f2850232ec18a80c4b` and a freshly read file SHA.
This is not an independent review of A0-01.

## 1. Quantified trace/codifferent theorem

Use the notation and hypotheses of A0-01: an actual algebraically independent
polynomial pair P,Q; its finite normalization C contained in B=C[x,y]; a target
DVR R=A_(h); its finite semilocal normalization S; the actual source lattices
F_d; I=S+Sx+Sy; the global degree constant c; and

    e_i=v_i(h), f_i=[kappa(q_i):kappa(h)],
    a_i=max(0,-v_i(x),-v_i(y)), charge_h=sum_i f_i*a_i.

For a full finite R-lattice M in L define its field-trace dual by

    M^vee = {z in L : Tr_(L/K)(zM) subset R}.

The codifferent is S^vee. Write v_i(S^vee)=-delta_i and let Delta_h denote the
valuation of the discriminant of the finite free R-algebra S.

**Theorem 2.** For every d>=c,

    I^(-d) S^vee subset F_d^vee subset I^(-(d-c)) S^vee,              (2.1)
    length_R(S^vee/F_d^vee) = length_R(F_d/S),                      (2.2)
    ord_h disc(F_d) = Delta_h - 2 length_R(F_d/S).                  (2.3)

Here disc(F_d) means the determinant of the field-trace pairing on any
R-basis of F_d. It is a fractional discriminant, well defined up to the square
of an R-unit. F_d is NOT assumed to be an algebra.

For the order O_h, linear polynomial ell and defect epsilon_h constructed in
A0-01, the eventual equalities are

    F_d^vee = ell^(-d) O_h^vee,
    ord_h disc(F_d) = Delta_h + 2 epsilon_h - 2d*charge_h
                   = ord_h disc(O_h) - 2d*charge_h.                (2.4)

Thus the trace determinant of the original-source degree lattice has an exact
affine growth law, not merely an upper bound or a new version of M1.

There is also a quantitative bound on the actual trace image. Define rho_d by

    Tr(F_d)=h^(-rho_d) R.

It is a nonzero fractional ideal, and rho_d>=0 because Tr(1)=mu is a unit.
In the present characteristic-zero setting,

    max_i floor((d-c)*a_i/e_i) <= rho_d
                              <= max_i floor(d*a_i/e_i).          (2.5)

In particular,

    lim_(d->infinity) rho_d/d = max_i a_i/e_i.                      (2.6)

This is the image of the entire source-degree lattice, not the trace of one
chosen monomial. No cancellation of individual coordinate moments has been
silently excluded.

## 2. Proof of trace duality and determinant growth

The field trace is nondegenerate because L/K is finite separable. It identifies
the trace dual of any full finite R-lattice with its R-linear module dual.
Every fractional S-ideal is invertible. For such an ideal J,

    J^vee = J^(-1) S^vee.

Indeed, assume Tr(zJ) subset R. For j in J and s in S, js belongs to J,
so Tr((zj)s) lies in R. Thus zj belongs to S^vee for every j in J.
Conversely zJ subset S^vee implies Tr(zJ) subset R by testing against 1.
The resulting equality follows by invertibility of J. The only ideal-stability
statement used is Js subset J for s in S; equality is not required and is
false for general nonunit s. Dualizing I^(d-c) subset F_d subset I^d proves
(2.1).

For completeness, choose an R-basis m_1,...,m_mu of F_d and use Smith normal
form for the inclusion S subset F_d. Up to unimodular basis changes a basis
of S is h^(n_1)m_1,...,h^(n_mu)m_mu with n_j>=0. Therefore

    length_R(F_d/S)=sum_j n_j,
    disc(S)=h^(2 sum_j n_j) disc(F_d) times a unit.

The dual bases show that length_R(S^vee/F_d^vee)=sum_j n_j as well. This proves
(2.2) and (2.3), without treating F_d as a finite algebra.

Once F_d=ell^d O_h, the definition of trace dual gives its asserted scaling.
Since O_h subset S has colength epsilon_h, the same determinant calculation
gives ord_h disc(O_h)=Delta_h+2epsilon_h. A0-01 gives the eventual formula
length_R(F_d/S)=d*charge_h-epsilon_h, proving (2.4). Equivalently,
ord_h Norm_(L/K)(ell)=-sum_i f_i a_i=-charge_h gives the scaling directly.

## 3. Exact trace-ideal bound before passing to the source lattice

For a fractional S-ideal J, let Tr(J)=h^k R. For any integer n,

    Tr(J) subset h^n R
       iff J subset h^n S^vee.

The reverse implication follows by testing the trace against 1. For the
forward implication, test every element of J against each s in S, noting
Js subset J. For J=I^d the valuation inequalities give the exact answer

    ord_h Tr(I^d) = min_i floor((delta_i-d*a_i)/e_i).               (3.1)

This proof includes all primes together; it does not assume absence of
cross-branch trace cancellation or that a coordinate is a primitive element.

At a target DVR in characteristic zero all residue extensions are separable
and ramification is tame. The different exponent is delta_i=e_i-1. One can
check this computation after completion and a faithfully flat unramified
coefficient extension: write h=t^(e_i), with coefficient fields of
characteristic zero. In the basis 1,t,...,t^(e_i-1), the trace of t^j is zero
unless e_i divides j, when it is e_i*h^(j/e_i). The trace-dual integral lattice
is t^(1-e_i) times the valuation ring. The residue-field trace pairing is
nondegenerate, so an unramified coefficient extension contributes no different
exponent. Descent preserves the stated valuation. Thus delta_i=e_i-1 and
Delta_h=sum_i f_i(e_i-1).

The elementary identity

    floor((e-1-d*a)/e)=-floor(d*a/e)

turns (3.1) into ord_h Tr(I^d)=-max_i floor(d*a_i/e_i).
Applying trace to I^(d-c) subset F_d subset I^d proves (2.5) and (2.6).
The finite degree gap c can delay a pole; it cannot alter the asymptotic slope.

## 4. The Keller source supplies a shifted adapter, not a contraction

Now impose J(P,Q)=1. Put

    D_U=Q_y partial_x-Q_x partial_y,
    D_V=-P_y partial_x+P_x partial_y,
    r_U=max(0,deg(Q)-2), r_V=max(0,deg(P)-2).

**Theorem 3.** For every d>=0,

    D_U(F_d) subset F_(d+r_U),
    D_V(F_d) subset F_(d+r_V).                                    (4.1)

For d>=c, the dual consequence is

    D_U(F_(d+r_U)^vee) subset F_d^vee,
    D_V(F_(d+r_V)^vee) subset F_d^vee.                             (4.2)

All modules in this display come from the same original source. The formulas
make no claim that either derivation preserves S, S^vee, or O_h.

**Proof.** The Jacobian identities give D_U(P)=1,D_U(Q)=0 and
D_V(P)=0,D_V(Q)=1. Consequently their restrictions to A are partial_U and
partial_V. These preserve R=A_(h): differentiating a denominator outside (h)
only raises its power and keeps it invertible in R. On a source monomial,
D_U increases ordinary degree by at most deg(Q)-2, unless the result is zero;
the clamped r_U also covers degree-one Q and constants. The Leibniz rule for
R-coefficients proves (4.1); the other derivation is identical in form.

Trace commutes with these derivations. For z in F_(d+r_U)^vee and b in F_d,

    Tr((D_U z)b)=partial_U Tr(zb)-Tr(z D_U b).

Both terms on the right lie in R: Tr(zb) lies in R, R is derivative-stable,
and D_U b belongs to F_(d+r_U). This proves (4.2).

The loss r_U or r_V is essential to this proof. Equation (4.2) is not
D_U(F_d^vee) subset h*F_d^vee, and iterating it does not yield a contradiction.

## 5. A universal necessary inequality on every polar branch

The shifted adapter also gives a scalar check retaining every valuation class.

**Corollary 4.** Let q_i be any missing branch, so a_i>0. If h_U is nonzero
modulo h, then

    e_i <= r_U*a_i.                                               (5.1)

If h_V is nonzero modulo h, then e_i<=r_V*a_i instead. These are separate
statements; a direction tangent to h must not be used as a normal direction.

**Proof.** Assume h_U is a unit in R and set xi=h_U^(-1)D_U. Then xi(h)=1,
xi(V)=0, and xi(F_d) subset F_(d+r_U). Choose the affine linear ell of A0-01,
so v_i(ell)=-a_i<0. At the generic point of h, the map with coordinates (h,V)
is etale. Its completed coefficient field is algebraic separable over C(V).
The lifted derivation xi kills that coefficient field. After an unramified
coefficient extension and Puiseux parameterization h=t^(e_i), ell has a
nonzero leading term b*h^(-a_i/e_i), with xi(b)=0. Repeated differentiation
therefore gives

    v_i(xi^n ell)=-a_i-n*e_i,                                    (5.2)

because every falling-factorial coefficient of the negative rational exponent
-a_i/e_i is nonzero. Higher terms cannot cancel this leading term. This is a
calculation of the actual divisorial valuation, not a Gauss-weight comparison.

On the other hand xi^n ell lies in F_(1+n*r_U). Every element of this lattice
has valuation at least -(1+n*r_U)*a_i, since its R-coefficients have
nonnegative valuation. Comparing with (5.2), for n>=1, proves (5.1).
The proof using (U,h) is the same for h_V.

This corollary is a necessary pole/degree bound, not a proper-power or
both-polar exclusion. For r_U>0 it allows arbitrarily large a_i. If r_U=0,
it excludes only divisors transverse to that direction; it does not allow
one to forget h_U=0. No historical novelty claim is made for this elementary
derivational consequence.

## 6. First failed closer: preserving the finite normalization

In the local algebra u=t^2 over a characteristic-zero coefficient field,

    partial_u(t)=1/(2t),
    S^vee=t^(-1) S,
    partial_u(t^(-1))=-1/(2t^3).

Thus the normal derivative need not preserve either S or its codifferent.
This is the exact failure of the normalization-contraction shortcut. A0-01
repairs the inclusion C subset B; it does not repair this failed derivative
assertion. This is a local algebra control, not a polynomial Keller example.

## 7. Materially changed closer: exponential source acyclicity

A different possible mechanism uses a genuine original-plane fact. Complete
an affine linear coordinate ell to affine coordinates (ell,z). For any
lambda in C*, the operator partial_ell+lambda is a bijection on C[ell,z],
with terminating inverse

    (partial_ell+lambda)^(-1)b
       = sum_(n=0)^(deg_ell b) (-1)^n lambda^(-n-1) partial_ell^n b.

Since it commutes with partial_z, the associated twisted polynomial de Rham
Koszul complex is contractible. This supplies real source-global vanishing.
It is not a local Laurent-top-form argument.

However, the inverse is not R-linear and cannot be transported to F_d, O_h,
or B tensor_A R merely by using A0-01. The failure already occurs for the
identity Keller map P=x,Q=y, with h=x. The ring R=C[x,y]_(x) contains

    g=1/(1-x),

but there is no rational f in C(x,y) satisfying

    (partial_x+lambda)f=g.

To prove this, regard f as rational in x over C(y). A pole of f of order m>=1
at x=1 gives a pole of partial_x f of order m+1. The term lambda*f has smaller
pole order and cannot cancel it, whereas g has order one. If f has no pole
there, the left side is regular there, again impossible. Thus polynomial
acyclicity before localization does not imply acyclicity after target
localization, even on an automorphism.

The second mechanism therefore fails at a precise source-to-local-complex
step. Neither the actual source vanishing nor the actual polar lattice
calculation is false; they have not been made evaluations of the same object.
A proposed repair must identify a complex and morphism for which both the
polynomial contraction and the polar class survive. No such repair is assumed.

## 8. Controls with exact scopes

### 8.1 All m in F_m=(x,xy^m+y), m>=2

Write (u,v)=(x,xy^m+y). At h=u the escaping branch is parametrized by z=1/y:

    u=v*z^m-z^(m-1)=z^(m-1)(v*z-1).

It has e=m-1,f=1,v(y)=-1,v(x)=m-1 and a_i=1. The retained branch has y=v at
u=0 and a_i=0. Hence charge_u=1 and Delta_u=m-2. The theorem predicts an
eventual discriminant slope -2 and a trace-image pole slope 1/(m-1).
The characteristic polynomial of y is

    T^m+(1/u)T-v/u.

Newton identities give Tr(y^j)=0 for 1<=j<=m-2 and
Tr(y^(m-1))=-(m-1)/u. The potentially late first coordinate trace pole is
compatible with the all-degree slope. For m=2, A0-01 gives exactly
ord_u disc(F_d)=-2d for d>=1, with epsilon_u=Delta_u=0.

The Jacobian 1+m*x*y^(m-1) is nonconstant. The numbers satisfy the equality
e=(deg Q-2)*a_i, but this is not a claim of sharpness among Keller maps, and
the Keller differential adapter is not being applied to this non-Keller pair.

### 8.2 Localized exact Jacobian-one control

On B_*=C[x,x^(-1),(x-2)^(-1),y], take

    U=(1-x)/x^2,  V=x^3*y/(x-2).

Direct differentiation gives U_x=(x-2)/x^3 and V_y=x^3/(x-2), so J=1.
Also U*x^2+x-1=0 and Tr(x)=-1/U. Over U=0 there is a retained x=1 branch
and an escaping branch with v(x)=-1,v(y)=2,e=f=1. Local Jacobian-one
identities therefore do not forbid this pole.

At U=-1/4 the pullback is

    U+1/4=(x-2)^2/(4x^2),

which is a unit in B_*. There is no retained source branch over that divisor.
Although x and y are regular at the omitted x=2 branch, the additional source
generator (x-2)^(-1) is polar. Thus x,y are not a complete source generating
set for this control. One must not apply the polynomial-plane detector or
A0-01's T=R[x,y] adapter to B_*. A full-generating-set analogue must include
the inverse generators and measures a different filtration.

### 8.3 P=x+x^2y and intrinsic torsion

The gradient (1+2xy,x^2) has no common zero. Its zero fibre is the disjoint
union x=0 and 1+xy=0. This is the P-only submersion used in the reviewed
dilation/torsion note. It exhibits the intrinsic relative de Rham torsion
phenomenon at that note's scope; it is not a specified polynomial Keller pair.
We do not apply our finite two-coordinate trace theorem without a second
algebraically independent component, and do not identify intrinsic torsion
with reduction modulo P. In particular, no finite generation of its full
relative module has been assumed here.

### 8.4 Automorphisms

For P=x,Q=y+x^2 the normalization is the source itself and every charge is
zero. Then F_d=S for d>=c, all discriminant slopes vanish, and there is no
lower-coordinate M1 range when mu=1. The exponential-localization failure in
Section 7 is stronger as a negative test: it uses the identity Keller map.

All displayed controls are paper derivations, not newly executed CAS receipts.

## 9. Exact remaining gap and finite review obligations

A0-01 and Theorem 2 replace an unspecified source/codifferent comparison by an
actual source-derived finite order and exact all-degree asymptotics. Theorem 3
supplies the valid Keller derivation adapter. They do not prove charge_h=0.
The conductor defect epsilon_h is bounded, while the source lattice and trace
determinant still grow with d. Consequently conductor finiteness does not give
the independent annihilation or sublinear-growth statement the closer needs.

The red parent R30_POSITIVE_BRANCH_TRACE_KELLER_GAP remains OPEN. No C0, E,
source-global de Rham boundedness or proper compactified lift is imported.
Neither reviewed M1 nor the existence of an unbounded torsion tower is being
presented as the missing contradiction.

Finite Luna obligations:

1. Rebuild trace duality and Smith normal form for lattices which are not rings;
   verify the signs and the factors f_i and 2 in (2.1)–(2.4).
2. Check (3.1) by testing an entire S-ideal, not one coordinate; verify the tame
   different computation and the two floor bounds (2.5).
3. Recompute (4.1)–(4.2), including differentiated R-coefficients and the loss
   r_U/r_V; reject any promotion to S-stability or strict contraction.
4. Check the completed (h,V) and (U,h) coefficient-field adapters and every
   derivative in (5.2); retain tangent directions, all pole signs and ramification.
5. Replay the all-m Newton control, the exact m=2 lattices, both divisors of the
   localized control and the rational pole proof in the identity-map example.
6. Verify the dependency boundary: no independent Keller theorem forces the
   computed slopes to vanish. A review of these formulas is not an A0 PASS.

## 10. Primary literature applicability and execution

The classical finite-algebra trace pairing is recorded in Stacks, Section 49.3,
tag 0BVH, https://stacks.math.columbia.edu/tag/0BVH . We use the determinant
on S and O_h, which are proved finite free over the DVR. Its extension to F_d
is explicitly proved as lattice linear algebra rather than cited as an algebra
statement. The different/codifferent comparison is in Section 49.9, tag 0BTC,
https://stacks.math.columbia.edu/tag/0BTC ; the needed valuation calculation is
also given directly above. Tameness in residue characteristic zero is the
scope of Definition 15.113.7, tag 09E9. None of these references supplies a
Keller pole-vanishing theorem. No historical novelty is asserted for their
standard ingredients or for the elementary degree inequality.

No CAS, repository gate, Lean or fresh independent review was executed. The
connector write records author mathematics only. Full execution limitations
and the synchronization ledger belong in the integration note.
