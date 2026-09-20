# E continuation: the Bezout repair has exactly the old generic residue obstruction

20 September 2026. **AUTHOR-PROOF / AUTHOR-REPAIR; fresh Luna review required for this revision.**
Authoring route: GPT-6 Astra Pro. Original pre-write main: `2dbc314378aad99caf6fd7eb84ff129325e554b6`. Repair pre-write main: `a2cee18da3a678b86d940bebd960c28ab6016b7b`; freshly read old blob `304c12d92d7fa39991d26a4a3cbf2d3f507e5b13`. No mathematical CAS, gate, Lean or independent review of this revision is claimed.

This revision fixes a substantive notation error: principal parts are GLOBAL SECTIONS OF A QUOTIENT SHEAF, not the quotient of global section spaces. The latter is already the image and cannot have the asserted cokernel. The corrected exact sequence below proves the retained conclusion. Formulas damaged by escaped control characters are rewritten in plain mathematical notation.

## 1. Exact input and target

Use one actual generic curve, its complete E bounds and the notation of the repaired packets 05--06. The coefficient field is k=C(t); q=Q; Kq=div(dq). For f in Fcal, let

    U*Delta+V*Delta_q=R_delta(t),
    C_f=V*Delta_t*f,
    R_delta*D0f=G_f+Dq(C_f),                            (1)

where U,V are target polynomials and R_delta=Res_q(Delta,Delta_q) is nonzero. It is a scalar in k, not the base derivation. Packet 06 proves C_f and G_f satisfy the required finite bounds; it does NOT assert that D0f and Dq(C_f) separately satisfy them.

We want a correction r regular at retained finite points, satisfying

    v_b(r)>=1-e_b at every finite omission,
    r-C_f=O(z_a^(m_a+1)) at EVERY q-pole.               (2)

Then a=C_f-r is in Acal, g=G_f+Dq r is in Fcal, and (1) becomes the strict bounded equation R_delta*D0f=g+Dq a. The converse is proved in packet 06, including e_b=1.

The finite condition in (2) is exactly membership in O_C(Kq) away from the q-poles. This uses the COMPLETE differential divisor, not a selected boundary component.

## 2. The correct principal-parts sheaf and exact sequence

Choose an effective divisor J supported on the q-poles, with coefficient at a at least

    max(0,m_a+1-v_a(C_f)).

Its coefficients before splitting use the actual closed points. Let

    Q_J=O_C(Kq+J)/O_C(Kq),
    P_J=H0(C,Q_J).

The local forbidden coefficients of C_f define a class u_f in P_J. This definition is local at J and does not presume C_f itself lies in L(Kq+J) globally: it may have larger finite poles. The desired r exists if and only if u_f lies in the image of

    ev_J:L(Kq+J)->P_J.                                 (3)

For J nonzero, curve duality gives H1(O(Kq+J))=0 and H1(O(Kq))=k. The divisor sequence therefore gives

    0 -> L(Kq) -> L(Kq+J) -> P_J -> k -> 0.             (4)

The final map is total differential residue after multiplying by dq:

    u -> sum_a Tr_(kappa(a)/k) Res_a(u_a*dq).            (5)

It vanishes on global sections by the global residue theorem, is nonzero on the full principal-part space, and its one-dimensional target follows from (4). Consequently (5) is the entire obstruction, not only a necessary condition. All residue-field traces and all points are retained.

If J=0, P_J=0 and no infinity repair is required; (5) is identically zero. There is no one-dimensional cokernel claim in that branch.

The old expression L(Kq+J)/L(Kq) is the IMAGE of (3), not P_J. Replacing P_J with that image would assume the lifting condition being tested.

## 3. Evaluate the one generic obstruction

At finite omitted b, f*dq has pole order at most e_b, while q-alpha_b vanishes to order e_b. For any target polynomial H(t,q),

    Res_b(H*f*dq)=H(t,alpha_b)*Res_b(f*dq).             (6)

This calculation includes missing unramified points. Define the aggregate residue vector rho(f) in the distinct-value algebra Vval=k[T]/Delta as in packet 01, and let tau be its trace. This is not the source-field trace.

There are no poles of C_f*dq away from the finite omitted points and the q-poles. Thus the global residue theorem and (6) give

    sum_infty Tr Res(C_f*dq) = -tau((V*Delta_t)*rho(f)). (7)

At every simple root alpha of the generic reduced Delta,

    Delta_t(t,alpha)+Delta_q(t,alpha)*alpha'=0,
    V(t,alpha)*Delta_q(t,alpha)=R_delta(t).

Hence V(t,alpha)*Delta_t(t,alpha)=-R_delta(t)*alpha'. Substitution into (7) gives the exact evaluation

    sum_infty Tr Res(C_f*dq)
       =R_delta(t)*tau(c*rho(f))
       =R_delta(t)*Lambda(f).                          (8)

Both ramified and unramified missing points enter rho before value aggregation. Repeated source points with one value may cancel, but none is discarded. Their individual residue-field factors are already in the trace pushforward.

Since R_delta is nonzero in k, equations (3)--(8) prove

    generic Bezout repair exists  iff  Lambda(f)=0.     (9)

For a step starting at R_delta*f, add R_delta'(t)*f to the bounded right-hand term; this does not change the criterion.

## 4. Generic repair versus original-polynomial specialization

The r furnished by (4) is a rational function on the ACTUAL curve and is regular on the original generic affine source, so it belongs to k tensor_C[P] C[x,y]. It need not be an original polynomial before base-denominator clearing. Therefore (9) does NOT assert that the particular multiplier R_delta alone clears all finite-parameter denominators of a polynomial correction.

Those additional conditions are retained in packet 03's finite C[P]-module and its torsion factors. Packet 12 supplies a simultaneous original-polynomial connection with one fixed base multiplier on the maximal flat-residue domain. Neither statement kills a nonzero generic Lambda.

## 5. What this evaluates and what remains open

The discriminant/Bezout construction is not an independent second evaluation of the distinguished E class. Its generic cokernel coordinate is precisely R_delta*Lambda. Finite Hamiltonian stability, a polynomial Bezout identity, and the global residue theorem do not force that coordinate to vanish.

The remaining source problem is an independent whole-plane theorem supplying a forbidden bounded correction for a nonflat residue direction, or a different incompatible source identity. This packet does not produce it. No source curve is replaced by an anonymous covering or by the normalization of its target image.

## 6. Controls and finite review obligations

For the non-affine localized hyperelliptic controls, Lambda can be nonzero; (8) then predicts a nonzero infinity principal-part obstruction. For the isotrivial controls the same scalar can vanish without removing their exceptional unscaled base poles. The source remains localized, not the polynomial plane.

Fresh Luna must verify the distinction P_J versus a quotient of global sections, exactness and the J=0 branch of (4), the local multiplier rule (6), the sign in (7)--(8), and the generic/polynomial distinction in Section 4. No earlier review is claimed to have checked this revised proof. No E or unrestricted JC2 closure is asserted.