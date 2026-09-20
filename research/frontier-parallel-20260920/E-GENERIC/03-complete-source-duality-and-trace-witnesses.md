# E-GENERIC 03: complete source duality and trace witnesses

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Dependencies: this lane's 01 at `f75267aac48e56b897dedabbc36a7f326c94c24a`; its 02 at `62c14f2b25fcfcd7a3f01ca06a46ee31ecf01e12` is a consumer, not a premise of the duality proof.
Last dependency read: `4c2c34bb715d7e035bb3122b1beec1a4ed099faf`.
Pre-write main: `cc46c7fbacfe8883fdf34857dca2f3637542cc21`; the comparison adds only the B0 and D0 integration notes and changes none of this note's dependencies.

## 0. Exact advance and remaining boundary

We give a complete residue dual for the distinguished obstruction, prove an exact field-trace image theorem for its dual space, and produce witnesses from the ORIGINAL source polynomial ring after clearing only P-denominators. This is not another guessed Riemann--Roch matrix.

The source witnesses do not automatically annihilate the obstruction. The final missing implication is stated explicitly in Section 7. An exact localized control shows why polynomial-frame commutation or even exactness of the relevant source two-form does not supply that implication.

The only executed computation here is the finite rational-identity replay in Section 9, at n=5,7,9 and for one additional control. The all-degree statements have written proofs. No Lean, repository gate, independent model review or universal-source computation is claimed.

## 1. Complete dual space, including its kernel

Use the FULL curve datum of note 01. Work first over a finite normal separable splitting field K of k=C(t), with the uniquely extended delta=d/dt. Every boundary point and every conjugate is retained. Let

    E = E_q, Z=sum_b e_b b, S=the full reduced boundary,
    div(dq)=Z-E-S,
    J_Z=direct_sum_b O_b/(z_b^e_b).

Let

    W = H^0(C, omega_C(Z-E)),
    W0= H^0(C, omega_C(-E)).

For v in J_Z and omega in W define

    <v,omega> = sum_b Res_b(v_b omega).                    (1.1)

Changing a representative by a multiple of z_b^e_b does not change the residue: omega has pole order at most e_b. If v=ev(h) for h in L(E), then h omega has no pole at a q-pole and is regular away from the finite boundary. The global residue theorem therefore gives <ev(h),omega>=0.

**Theorem RD.** Pairing (1.1) induces a perfect pairing

    coker(ev:L(E)->J_Z)  x  W/W0 -> K.                     (1.2)

Proof. A differential with a nonzero polar part of order at most e_b at b is detected by some jet in O_b/(z_b^e_b). Thus the kernel of W->J_Z^* consists precisely of forms without poles at the finite boundary, namely W0. Its image annihilates ev L(E), as proved above. Riemann--Roch gives

    dim W-dim W0 = deg Z - (l(E)-l(E-Z)),

which is the dimension of the annihilator of ev L(E). Hence the inclusion is equality. This dimension calculation proves completeness of the dual representation; it is NOT a dimension-based decision about the distinguished class. QED.

Write omega=f dq. The divisor identity gives exactly

    F  = L(2Z-2E-S),
    F0 = L(Z-2E-S),                                       (1.3)

with W=F dq and W0=F0 dq. For f in F, the full local bounds are

    v_b(f)>=1-2e_b at every finite omitted b,
    v_a(f)>=2m_a+1 at every pole a of q of order m_a,
    v_u(f)>=0 at every point of the actual affine fibre.   (1.4)

No zero of dq and no pole has been omitted in deriving these conditions. They include e_b=1 without modification.

The distinguished functional is therefore

    Lambda(f)=sum_b delta(alpha_b) Res_b(f dq), f in F.    (1.5)

The FULL class o_log vanishes if and only if Lambda vanishes on all of F.

Before splitting, each residue term is traced from the residue field of the CLOSED point. In the original boundary parameter record of note 01 this is

    Lambda(f)=sum_j Tr_(C(w_j)/k)
               [(q_j'(w_j)/p_j'(w_j))*Res_(b_j)(f dq)].   (1.6)

Here p_j(w_j)=t, and the residue field C(w_j) and all its k-embeddings are those of the actual omitted generic point. There is no extra arbitrary e_j multiplier: ramification is already present in Res(f dq). Formula (1.6) is Galois invariant and descends to k. A count of closed points without their residue degrees would be wrong.

## 2. Which residue vectors are actually attainable?

Theorem AE in note 01 proves, using the ENTIRE Riemann--Roch space, that

    ev^(-1)(direct_sum_b K)=K*1+K*q.

Consequently the injection

    (direct_sum_b K)/ev(K*1+K*q) -> coker(ev)

has, by finite-dimensional duality and (1.2), the following surjective dual:

    F -> { (r_b)_b : sum_b r_b=0, sum_b alpha_b r_b=0 },
    f |-> (Res_b(f dq))_b.                               (2.1)

This proves existence of a global differential for EVERY balanced residue vector, not merely necessary residue balances. Points sharing a value are separate coordinates in (2.1).

Conversely the two displayed balances follow directly from the global residue theorem applied to f dq and q f dq: the pole bounds (1.4) prevent either from acquiring a pole at infinity. This gives a direct check on the annihilator identified by duality.

## 3. An exact trace-image theorem

Let Delta in k[T] be the monic squarefree polynomial of DISTINCT finite omitted values, as in note 01, and d=deg Delta. On the high-genus branch d>=2. The trace below is the field trace for the ACTUAL finite extension k(C)/k(q), not a trace in an auxiliary curve.

**Theorem TI.**

    Tr_(k(C)/k(q))(F)
       = { N(q)/Delta(q) : N in k[T], deg N<=d-3 }.        (3.1)

For d=2 the right side is the zero space. Taking distinct values in this statement is licensed by (2.1); it does not change the divisor Z or the individual point constraints.

### Proof of containment

After a further harmless coefficient splitting, at a finite point over q=alpha write u=q-alpha=z^e. A Laurent term z^r has trace zero unless e divides r. The lower bound r>=1-2e therefore allows at worst the surviving term r=-e, giving a simple pole in u. Retained points contribute no pole because f is regular there. This includes unramified missing points e=1.

At infinity put u=1/q=z^m. The bound v(f)>=2m+1 implies that the first possibly surviving Laurent exponent is at least 3m. Thus the trace vanishes to order at least three at q=infinity. It has no other poles. Every rational function with these properties has the displayed form with deg N<=d-3.

In unsplit coordinates the same statements follow after faithfully flat separable coefficient extension. The usual residue/trace identity is

    Res_(q=alpha)(Tr(f) dq)
       = sum_(b above alpha) Res_b(f dq),                 (3.2)

with residue-field traces inserted before splitting. In the local model, both sides of the possible z^(-e) contribution are e times its coefficient. This checks ramification bookkeeping explicitly.

### Proof of surjectivity

For N/Delta with the stated degree, let R_alpha be its simple-pole residues. The order-three zero at infinity implies

    sum_alpha R_alpha=0, sum_alpha alpha R_alpha=0.

Choose a distribution of R_alpha among the omitted points above alpha. Equation (2.1) realizes that entire residue vector by some f in F. By (3.2), its trace has the same finite residues as N/Delta. The difference has no finite poles and tends to zero at infinity, so it vanishes. This proves surjectivity after splitting. The trace map is defined over k, and surjectivity of a finite-dimensional k-linear map descends through a field extension. Hence (3.1) holds over k. QED.

It would be WRONG simply to take the pullback f=N(q)/Delta(q): it may have poles at retained sheets. The proof constructs f in F first, where regularity at every retained point is part of the definition.

## 4. A finite scalar witness for every non-affine value motion

Let c(t,T) be the unique polynomial of degree less than d representing

    c = -Delta_t / Delta_T mod Delta.                     (4.1)

Separability makes Delta_T invertible modulo Delta. It follows by differentiating Delta(t,alpha)=0 that c(alpha)=delta(alpha), including every conjugate value.

If Tr(f)=N(q)/Delta(q), the pairing is

    Lambda(f)=sum_alpha c(alpha) N(alpha)/Delta_T(alpha)
             = [T^(d-1)](c N mod Delta).                  (4.2)

The last identity follows by Lagrange interpolation: the coefficient of T^(d-1) in the degree-<d interpolant of a function on the roots is the sum of its values divided by Delta_T at those roots.

If deg c=m>=2, choose N=T^(d-1-m). It satisfies deg N<=d-3. The product cN already has degree exactly d-1, so (4.2) is the nonzero leading coefficient of c. Theorem TI therefore produces a genuine global dual witness to o_log !=0.

If c is affine, every such N gives zero because deg(cN)<=d-2. This recovers affine exhaustion through a COMPLETE trace dual, not through a guessed interpolation space. In particular, nonzero trace poles by themselves do not imply nonzero o_log.

## 5. Original polynomial witnesses and the exact retained-ideal interface

Now assume the literal Keller source and legal reduction of notes 01--02. Use distinct names:

    R=C[P,Q], B=C[x,y], N=finite normalization of R,
    U=Spec B open in Y=Spec N, M=Y minus U.

The actual generic fibre ring is

    B_k=(C[P] minus {0})^(-1)B.

Every f in F is regular on this affine fibre by (1.4); therefore f belongs to B_k, not merely to an abstract isomorphic function field.

For 0<=ell<=d-3 choose f_ell in F with Tr(f_ell)=q^ell/Delta. There is ONE nonzero s(t) in C[t] clearing the finitely many P-denominators, giving original polynomials

    g_ell=s(P) f_ell in C[x,y],
    Tr(g_ell)=s(t) q^ell/Delta(t,q).                       (5.1)

This is a quantified existence theorem, not a claim to have computed coefficients for a hypothetical Keller counterexample. The zeros of s must be included in any subsequent specialization record. They are witness denominators, not automatically poles of the unique generic lift.

Put

    a_ell=Delta(P,Q)^2 g_ell.                             (5.2)

At the generic point of each missing component, Delta has valuation e_b: its reduced target curve is etale over t generically, and q-alpha is its local equation up to a unit. Thus (1.4) gives v(a_ell)>=1 there. At every retained prime, a_ell is regular because it is a source polynomial. All missing divisors are horizontal for the fixed finite projection D->A^1_t. Normality of N now gives

    a_ell in N intersect I_M intersect Delta^2 B,
    Tr(a_ell)=s(t) q^ell Delta(t,q).                      (5.3)

Here I_M is the reduced missing-boundary ideal. This is an actual source-derived element of a retained-divisibility intersection whose trace has only ONE copy of Delta. For ell=0 it has exactly one copy along every component of D, since s(t) has no horizontal factor.

Equation (5.3) must not be contradicted by assuming

    Tr(N intersect I_M intersect Delta^2 B) subset Delta^2 R.

That stronger trace-containment statement has not been proved. First-order vanishing on missing branches can contribute first-order trace terms, even when retained branches have second-order vanishing. The different/ramification exponents do not erase this possibility.

This boundary agrees with packet 176 and its scoped Luna review: its ordinary retained-product powers in one non-Keller example do not establish the symbolic-power or arbitrary-source assertion needed here. It also agrees with live A0-02, Sections 1--4 (blob `0a7fb1a475e4f9bb5b1be543574dcef7c5423855`): source trace images can grow poles, and the Keller differential adapter has a degree shift, not an unproved contraction into the integral trace lattice.

Thus we have connected the distinguished class to real source polynomials, but have not manufactured a false integral-trace theorem to annihilate it.

## 6. All-odd-degree control and its exact nonzero dual witness

For odd n>=5 take the localized, NON-KELLER family

    X=Spec C[q,y,y^(-1)], t=y^2-q^n-q,
    Delta=T^n+T+t.

Let f0=1/(2y^2). At each finite ramification point e=2 it has valuation -2>=-3; at infinity it has valuation 2n>=5. Thus f0 is in the FULL space F. Its quadratic field trace is

    Tr(f0)=1/Delta(q).

At a root alpha of Delta, its residue is 1/Delta_T(alpha), while delta(alpha)=-1/Delta_T(alpha). Hence

    Lambda(f0)=-sum_(Delta(alpha)=0) 1/Delta_T(alpha)^2
       = -n*(n-1)^(n-2)/(n^n*t^(n-1)+(n-1)^(n-1)).       (6.1)

Here is an all-degree proof of the rational identity. Put eta=-nt/(n-1). Modulo Delta,

    T Delta_T = -(n-1)(T-eta),
    c=-(Delta_T)^(-1)=T/((n-1)(T-eta)).

Set B_eta(T)=(Delta(T)-Delta(eta))/(T-eta). Then

    (T-eta)^(-1) = -B_eta(T)/Delta(eta) mod Delta.

The coefficient of T^(n-1) in T B_eta mod Delta is eta. Consequently (4.2), with N=1, gives -eta/((n-1)Delta(eta)). Since n is odd,

    Delta(eta)=-t*(n^n*t^(n-1)+(n-1)^(n-1))/(n-1)^n.

Cancellation gives (6.1). The apparent t factor cancels; t=0 is not a false pole of this witness. In particular the obstruction is genuinely nonzero over C(t) for EVERY odd n>=5.

For the other mandatory control t=y^2-q^n, the same f0 lies in F and has trace 1/(q^n+t), so its trace still has poles. But now c=T/(nt), and (4.2) vanishes for EVERY N of degree <=n-3. This is exactly generic success with h=q/(nt), and the genuine exceptional pole at t=0 remains. Trace-pole existence is therefore strictly weaker than nonzero distinguished obstruction.

## 7. A materially different source attempt, and the exact defect

Could exactness of source polynomial two-forms force (1.5) to vanish? It does not follow from exactness alone. In the first mandatory localized control,

    f0 dt wedge dq = -dq wedge dy/y = d(-q dy/y).          (7.1)

The primitive is globally regular on X because y is a unit. Nevertheless (6.1) is nonzero. Thus even an exact regular source two-form, on a source with the commuting etale frame, need not annihilate the distinguished velocity-weighted residue pairing.

The example is NOT an original polynomial-plane Keller source: the source is localized and the plane Jacobian is -2y. It is a falsifier of the proposed exactness-only implication, not of JC2.

On an actual Keller plane, each polynomial f dx wedge dy indeed has a polynomial primitive eta. Write eta=A dP+B dQ using the polynomial Keller coframe. Then

    f=D0(B)-Dq(A).

Since residues of relative exact differentials vanish and residues commute with the extended base derivation, the local consequence is

    Res_b(f dq)=delta(Res_b(B dq)),                       (7.2)

not zero. In particular it does NOT give

    sum_b delta(alpha_b) Res_b(f dq)=0.

The coefficients of a polynomial primitive need not remain in the sharply bounded dual space F. The missing implication is a filtered source constraint on those primitives or their boundary residues, not ordinary exactness. The global residue theorem supplies only the two balances in (2.1); it cannot replace the weight alpha_b by delta(alpha_b) without further input.

**First remaining gap.** For the actual polynomial Keller source, prove that (1.6) vanishes for every f in the source-derived space F, or prove another incompatibility of the nonzero coefficient witnesses (4.2) with that source. None of polynomiality, commuting affine fields, ordinary trace integrality, or unrestricted source two-form exactness has supplied that implication in this packet.

This is equivalent to the still-open common affine-motion equation (SV) in note 01. The source-global contradiction in note 02 and the concurrent E-SPECIAL generic-lift consumer apply AFTER this missing existence input; they do not provide it.

## 8. Finite independent review obligations

Luna should reconstruct (1.2) including its kernel W0 and every valuation in (1.4); verify the dual surjection (2.1), rather than assume that necessary residue balances are sufficient; replay the local trace exponents and residue-degree descent in (3.1)--(3.2); check the original B_k-to-polynomial denominator clearing and normality argument in (5.3); and verify both the all-n calculation (6.1) and the exactness countercontrol (7.1).

Mutation checks: omit an e=1 point and confirm the trace-image denominator changes; merge equal-value points before (2.1) and exhibit loss of individual residue freedom; replace f by N(q)/Delta directly and check poles at retained points; drop the order-three condition at infinity and observe the numerator bound change; replace the shifted A0 source adapter by an unshifted one and reject that unsupported step.

The new red-parent narrowing is exact: `R30_E_GENERIC_KELLER_COMPATIBILITY` becomes annihilation of (1.6), equivalently the finite scalar criterion (4.2) for the complete source trace image. It remains OPEN. No universal source theorem is promoted by the finite computation below.

## 9. Actually executed finite replay

The following exact script was executed with Python and SymPy 1.14.0 in this session. It returned PASS for n=5,7,9, including all trace-basis pairings of the monomial control, and the dimension-three Riemann--Roch control's polynomial identity. This is not an all-n computer proof, a repository gate, or an independent review.

```python
"""Exact finite controls for E-GENERIC; not a proof of source vanishing."""
import json
import sympy as s
q, t = s.symbols('q t')
K = s.QQ.frac_field(t)
records = []
for n in (5, 7, 9):
    D = s.Poly(q**n + q + t, q, domain=K)
    Dq = D.diff()
    c = s.invert(Dq, D).mul_ground(-1)
    pairing = c.nth(n-1)
    expected = -s.Integer(n)*(n-1)**(n-2)/(s.Integer(n)**n*t**(n-1)+(n-1)**(n-1))
    assert s.cancel(pairing-expected) == 0
    assert (c*Dq + s.Poly(1, q, domain=K)).rem(D).is_zero
    M = s.Poly(q**n+t, q, domain=K)
    cm = -s.invert(M.diff(), M)
    assert (cm-s.Poly(q/(n*t), q, domain=K)).is_zero
    # Complete trace-image monomials N=q^ell, 0 <= ell <= d-3.
    assert all((cm*s.Poly(q**ell,q,domain=K)).rem(M).nth(n-1)==0 for ell in range(n-2))
    records.append({'n':n,'nonaffine_pairing':str(s.factor(pairing)),
                    'monomial_all_trace_basis_pairings_zero':True})
# The complete L(4 infinity) control has q=x^2 on y^2=x^5+t.
D=s.Poly(q*(q**5-t**2),q,domain=K)
a=s.Rational(2,5)/t
assert s.Poly(s.diff(D.as_expr(),t)+a*q*s.diff(D.as_expr(),q)-6*a*D.as_expr(),q,domain=K).is_zero
result={'status':'PASS','scope':'exact rational identities at n=5,7,9 and the dimension-three RR control; not an all-n or source-theorem proof','sympy_version':s.__version__,'records':records,'dimension_three_AP_identity':True}
print(json.dumps(result,indent=2))
```

Actual nonaffine outputs:

    n=5: -320/(3125*t**4 + 256)
    n=7: -54432/(823543*t**6 + 46656)
    n=9: -18874368/(387420489*t**8 + 16777216)

The separate executable and JSON receipt were preserved locally for delivery. SHA-256 of the exact executable: `c95987af9e497656a772d0f1e7d2bc10b3f7f876b917875d14766037d0f18935`; SHA-256 of its captured JSON output: `6c885dd2664d55ea4dbd07510004b40b5de37482e94d8547bbed67d3ddd7e915`.

## 10. Literature and provenance boundary

The divisor/Riemann--Roch and residue-duality background is classical; the primary Stacks Project Algebraic Curves section 53.5, tag 0B5B, was inspected. The exact affine-exhaustion, trace-image and source-witness proofs are given above; no historical novelty is asserted. The primary Kaliman and Chau hypothesis checks belong to notes 01--02 and the integration record, not a hidden import into Theorem TI.

Live cross-lane reading incorporated here: E-SPECIAL/02-finite-monodromy-keller-consumer.md at `4c2c34bb...`, blob `5592ae43321eec051fd2cfce8f4ccb3b997c64ba`; A0/02-trace-growth-and-shifted-keller-duality.md Sections 1--4; packet 176's ordinary-power theorem and scoped independent review. The E-SPECIAL consumer is parallel author work, not a fresh review of this lane. No files outside E-GENERIC were changed.
