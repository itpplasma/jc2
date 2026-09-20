# E-GENERIC 01: full-space affine exhaustion and the original-source velocity equation

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Initial live main: `f18ef30dd71a1b213d1c99669025e546682a2992`.
Instruction refresh: `076a0f07d7518979653a4f3c4bd3792e2e6ba3ce`.
Pre-write main: `1cf68a48dfe6f7d2c3a504630993811192ee238e`.
The intervening E-SPECIAL packet was read and is not overwritten.
No CAS, gate, independent-review or Lean execution is claimed.

## 0. Claim, input and consumer

This note proves a completeness theorem for the **constant-jet solution locus inside the entire Riemann--Roch space**. It does NOT assume or assert that the entire Riemann--Roch space has basis `1,q`.

For the reviewed E datum, it upgrades affine-in-q interpolation from a sufficient subspace test to an exact test, even when `dim L(E_q)>2`. It then writes that exact test on every actual missing component of the original finite normalization. The universal claim that a Keller source satisfies this test is **not** proved here.

Inputs: the curve and complete boundary of the reviewed E1 contract, and, only in Section 6, the original-source normalization record in `docs/generic-fiber-mordell-weil.md`, Sections 0--1, with packet 186 and its scoped review. The already reviewed logarithmic-lift equivalence is used as a consumer, not reproved.

## 1. Quantified full-space theorem

Let K be a characteristic-zero field. Let C/K be a smooth projective geometrically integral curve, q a nonconstant element of K(C), and S a finite reduced divisor containing every pole of q and every zero of dq. After a finite separable splitting extension, assume all points of S are K-rational. At finite marked points and poles write

    q = alpha_b + u_b z_b^e_b,   e_b >= 1,
    q = v_a z_a^(-m_a),          m_a >= 1,

with u_b and v_a units. Put

    E_q = sum_a m_a a,
    Z   = sum_b e_b b,
    J_Z = direct_sum_b O_(C,b)/(z_b^e_b),
    A_const = direct_sum_b K inside J_Z.

Each summand of A_const is independent, including points with the same q-value. Let ev:L(E_q)->J_Z be the full evaluation map.

**Theorem AE (affine exhaustion).**

    ev^(-1)(A_const) = K*1 + K*q.                         (AE)

In particular, for ANY prescribed constants c_b, the full system

    h in L(E_q),   h = c_b mod z_b^e_b for every b

is solvable if and only if there exist a,beta in K with

    c_b = a alpha_b + beta for every b.                  (AE1)

### Proof

Take an arbitrary h in the full space L(E_q) satisfying the constant-jet conditions. The quotient dh/dq is a rational function on C. We check every place.

At a finite marked point b, h=c_b+O(z_b^e_b). The differential is relative to K, so dc_b=0 and ord_b(dh)>=e_b-1. Characteristic zero gives ord_b(dq)=e_b-1. Therefore dh/dq is regular at b. This also handles e_b=1: differentiating a regular function introduces no pole.

At a finite unmarked point, h is regular and dq is nonvanishing by the completeness assumption on S. Hence dh/dq is regular there.

At a pole a of order m_a, membership h in L(E_q) gives ord_a(dh)>=-m_a-1, while ord_a(dq)=-m_a-1. Thus dh/dq is regular at a as well. Cancellation in dh can only improve the inequality.

Consequently dh/dq is a global regular function on the projective geometrically integral curve, hence equals a scalar a in K. Therefore d(h-aq)=0. In characteristic zero the kernel of the relative differential on K(C) is the relative algebraic closure of K; geometric integrality makes that field K. Thus h=aq+beta for beta in K.

Conversely aq+beta has poles bounded by E_q, and at every finite marked point its class modulo z_b^e_b is the constant a alpha_b+beta. This proves (AE) and (AE1). QED.

The completeness proof quantified over EVERY h in L(E_q). It therefore does not replace L(E_q) with an unproved basis. Missing a zero of dq would invalidate the regularity check; ignoring infinity would invalidate its other essential half.

## 2. Exact consequence for the distinguished obstruction

Now let k=C(t), delta=d/dt, and extend delta uniquely to the finite separable splitting field K. Retain every conjugate point and the E1 datum

    j_b = delta(alpha_b) mod z_b^e_b.

The coefficients of j_b are constants with respect to the curve differential d over K, even though they are not constants for delta. These two derivations must not be confused.

**Corollary AV.** The distinguished obstruction vanishes if and only if

    delta(alpha_b)=a alpha_b+beta for every finite b       (AV)

for scalars a,beta in K. Every solution of the full E1 system is then

    h=aq+beta.

Thus the complete constant-jet obstruction is the image under a canonical injection

    A_const / ev(K*1+K*q)  -->  coker(ev:L(E_q)->J_Z).     (AI)

Indeed the kernel of A_const->coker(ev) is exactly A_const intersect ev L(E_q), which equals ev(K*1+K*q) by (AE). No dimension count is used.

For three distinct finite values alpha_i,alpha_j,alpha_l, affine compatibility implies

    (delta alpha_i-delta alpha_j)*(alpha_l-alpha_j)
      -(delta alpha_l-delta alpha_j)*(alpha_i-alpha_j)=0.  (AV2)

All such equations, together with equal-velocity conditions at equal values, are sufficient. In the distinguished datum equal values automatically have equal derivatives, but the original local factors and their multiplicities remain separate throughout the proof.

When g(C)>=1 there must be at least two distinct finite branch values. Otherwise all ramification of q would lie over at most one finite value and infinity. Each fibre contributes at most deg(q)-1 to ramification, so Riemann--Hurwitz gives 2g-2<=-2, a contradiction. In particular this applies on the g>=2 branch. Two distinct values determine a,beta uniquely, in agreement with the reviewed uniqueness theorem.

### Descent and residue degrees

Pass to a finite normal splitting field if necessary. Because delta on a separable algebraic extension is unique, it commutes with every k-automorphism of that extension. The full set of equations (AV) is Galois invariant. On the high-genus branch uniqueness therefore implies a,beta in k, and h descends. This is not averaging unrelated local lifts.

Before splitting, all divisor degrees are residue-degree weighted. Explicitly,

    deg E_q = sum_a m_a [kappa(a):k] = deg(q),
    deg Z   = sum_b e_b [kappa(b):k],
    deg S   = sum_p [kappa(p):k].

Each closed point contributes all its geometric conjugates after splitting. The identity div(dq)=Z-E_q-S and hence deg Z=deg(q)+2g-2+deg S are unchanged. A closed-point count cannot replace deg S in that identity.

## 3. A complete finite polynomial criterion, without an RR matrix

Let Delta(t,T) in k[T] be the monic squarefree polynomial of the DISTINCT finite values, with every conjugate root, and let d=deg_T Delta. On the high-genus branch d>=2.

**Corollary AP.** The full obstruction vanishes if and only if there exist a,beta in k such that

    Delta_t + (a T+beta) Delta_T = d a Delta.             (AP)

Proof. Differentiating Delta(t,alpha)=0 shows that (AV) holds at every root precisely when the left side before subtracting d a Delta is divisible by Delta. Its degree is at most d, and its leading coefficient is d a; therefore the multiple is exactly the one displayed. The reverse implication follows by evaluating at each simple root. QED.

Using distinct values in (AP) is licensed by Theorem AE for this particular constant-jet problem. It is not a license to deduplicate the boundary divisor or arbitrary jet matrices.

Write

    zeta(t) = -coefficient_(T^(d-1))(Delta)/d,
    Phi(t,X) = Delta(t,X+zeta(t))
             = X^d + sum_(i=2)^d c_i(t) X^(d-i).

Then (AP) is equivalent to

    beta=zeta'-a zeta,    c_i'=i a c_i for 2<=i<=d.       (AC)

This follows by substituting T=X+zeta, with the coefficient of X^(d-1) giving the first equation. Some c_i is nonzero, since Delta is squarefree and d>=2. Choose any index j with c_j != 0. The complete scalar certificate is

    a = c_j'/(j c_j),
    j c_j c_i' - i c_i c_j' = 0 for every i=2,...,d.      (AC1)

Identically zero c_i impose the zero identity; a coefficient that only vanishes at special parameter values is NOT identically zero. Every zero of c_j and every denominator of the source coefficients remains in the exceptional-value record. This gives an exact all-degree symbolic test, not a generic numerical rank test.

A nonzero left side in (AC1), or in (AV2), is a proved obstruction to the original full Riemann--Roch system by Theorem AE. It is not merely failure of a guessed subspace.

## 4. Full-space control where dim L(E_q)>2

Let C/k be the projective curve

    y^2=x^5+t,    k=C(t),    q=x^2.

It has genus two and one point infinity, with pole orders ord_infinity(x)=-2 and ord_infinity(y)=-5. Thus E_q=4 infinity. The complete basis of L(E_q) is

    1, x, x^2.

Completeness: a function with poles only at infinity lies in the affine ring k[x,y]/(y^2-x^5-t), uniquely A(x)+y B(x). The two summands have even and odd pole orders respectively, so cannot cancel their leading poles. The bound four excludes B and forces deg A<=2.

The full finite marked set contains the five y=0 points, each of q-ramification order two, AND both points x=0, y=+/-sqrt(t), also of order two and with the same q-value zero. There are no other zeros of dq: away from y=0 use x as local parameter, and dq=2x dx; at y=0, x is nonzero and x-x_b has order two. At infinity dq has pole order five. This also checks the canonical divisor degree 7-5=2.

At the two x=0 points the required constant two-jet condition removes the x coefficient of an arbitrary h=A+B x+C x^2 in the full space. The remaining system has the unique solution

    h=2q/(5t).

At y=0, differentiating x_b^5=-t gives delta(x_b^2)=2x_b^2/(5t); at x=0 both the velocity and h vanish, with h of order two. All points, including the duplicate value, are retained. The distinct-value polynomial is

    Delta=T*(T^5-t^2),

which satisfies (AP) with a=2/(5t), beta=0 and d=6. This is a control of the distinction between full-space completeness and an incorrect claim that L(E_q) always has dimension two.

It is not a Keller counterexample: the map (y^2-x^5,x^2) has nonconstant Jacobian -4xy, and the marked affine curve is obtained after the required deletions.

## 5. Both mandatory all-odd-degree controls

For odd n>=5, the localized family y^2=q^n+q+t has E_q=2 infinity and complete L(E_q)=span(1,q), by the same parity argument. Here Delta=T^n+T+t. An affine solution would give

    1+(a T+beta)(n T^(n-1)+1)=n a (T^n+T+t).

The T^(n-1) coefficient forces beta=0, the T coefficient forces a=n a, hence a=0, and the constant coefficient then gives 1=0. Its FULL obstruction is nonzero.

For y^2=q^n+t, Delta=T^n+t and

    a=1/(nt), beta=0, h=q/(nt)

satisfy (AP). The corresponding lift is

    V=(q/n partial_q+y/2 partial_y)/t.

The unavoidable pole t=0 is retained; the second family proves neither special-value extension nor a Keller example. Both families live on Spec C[q,y,y^(-1)], whose original-plane Jacobian is -2y.

An e=1 mutation gives a further exact test. In the second family add BOTH unramified points above q=1 to S. Their prescribed value velocity is zero. The formerly unique solution has value 1/(nt) there, so the enlarged full system is obstructed. Deleting these unramified marked points would incorrectly recover success. Splitting fields and every conjugate must be recorded for this test.

## 6. The exact original-source adapter

Take a literal polynomial Keller pair F=(P,Q), normalized to J=1. Fix and record the legal polynomial target automorphism used in the Kaliman reduction, including its inverse, and the final generic linear choice. The selected P has all closed fibres irreducible and is nonconstant on every missing image. None of the former Newton/RNS degrees is carried through unchanged.

Use the SAME finite normalization Y of C[P,Q] in C(x,y) and the open immersion U=A^2->Y. In the reviewed source record, the finite omitted generic-fibre points are precisely the generic points of the missing affine lines E_j. In their actual parameters w_j write

    p_j(w_j)=P|E_j,    q_j(w_j)=Q|E_j.

Both are polynomials and p_j is nonconstant. The residue degree over k is deg p_j=f_j delta_(i(j)). After splitting, each root w_b of p_j(w)=t supplies one point of the generic boundary, not one point per distinct q-value. Its value is alpha_b=q_j(w_b). Differentiating the ACTUAL equation p_j(w_b)=t, with the extended delta, gives

    delta(w_b)=1/p_j'(w_b),
    delta(alpha_b)=q_j'(w_b)/p_j'(w_b).                  (SV0)

Therefore the complete generic obstruction vanishes if and only if one common pair a,beta in C(t) satisfies, for EVERY missing component,

    q_j'(w)=p_j'(w)*(a(p_j(w))*q_j(w)+beta(p_j(w)))
                     in C(w).                          (SV)

This is an exact source-derived equation for the distinguished class. The ramification orders e_b are still essential in Theorem AE and in the divisor record; their disappearance from (SV) is a proved consequence of constant-jet exhaustion, not an omission of ramification data.

Polynomiality of p_j also proves that every q_j(w_j) is integral over C[t]: w_j satisfies a monic polynomial obtained from p_j(w_j)-t. The monic squarefree polynomial Delta of the union of these values consequently belongs to C[t,T], since C[t] is integrally closed. This source integrality will be used in the separate source-global consumer. It is stronger than merely knowing Delta in C(t)[T].

The first unproved implication remains that the ORIGINAL Keller equations force the common affine-velocity equation (SV). The affine coframe and commuting D0,Dq do not do so: the first mandatory localized control has both properties but violates (SV). Source polynomiality must enter beyond their existence.

## 7. Dependencies, concurrent handoff and evidence boundary

Theorem AE is independent of Kaliman, Picard-rank bounds, topology and special-fibre extension. It uses only characteristic zero, projectivity/geometric integrality and the COMPLETE divisor conditions. Corollaries AV/AP use the extended base derivation and full descent. Section 6 uses the actual source record, not an anonymous curve or cover.

The reviewed E1 equivalence turns (AP) into a unique generic logarithmic lift on the high-genus branch. Conversely, such a lift now forces (AP) by the complete proof above. This narrows `R30_E_GENERIC_KELLER_COMPATIBILITY` to a common affine-motion identity; it does not close that red parent.

Concurrent E-SPECIAL input read: `research/frontier-parallel-20260920/E-SPECIAL/01-extension-defects-and-euler-replacement.md`, blob `65bf7496d0cb823520a435f8b104b49c693742bf` at `1cf68a48...`. Its Euler consumer is AUTHOR-PROOF and its special-fibre classification remains open there. The polynomial equation (AP) and source integrality supply a different route to that classification, via the finite normalization rather than an assumed extension of V. That separate deduction is not assumed in this note.

Luna review obligations for this frozen note: reconstruct the three local checks for dh/dq; verify geometric-integrality constants and descent; check (AP)/(AC1); rebuild the dimension-three control and its seven finite marked points; test the e=1 mutation; and verify the original p_j,q_j adapter with residue degrees. No checker or review is claimed to have run.

Primary background inspected in this session: Stacks Project, Algebraic Curves, Section 53.5 (tag 0B5B), ordinary divisor/Riemann--Roch facts; Kaliman, Proc. AMS 117 (1993), 45--51, DOI 10.1090/S0002-9939-1993-1106179-7, primary scan pp.45,49,50, for the target reduction and finite excluded directions. The elementary proofs above are independently written. No priority claim is made. Proposed bibliography/dashboard changes belong in this lane's integration note, not edits outside the write scope.
