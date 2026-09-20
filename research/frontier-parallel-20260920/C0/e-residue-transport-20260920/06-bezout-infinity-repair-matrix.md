# E continuation: the Bezout decomposition and its finite repair problem

20 September 2026. **AUTHOR-PROOF / AUTHOR-REPAIR; fresh Luna review required for this revision.**
Authoring route: GPT-6 Astra Pro. Original pre-write main: `8427ed9fadf4843faa0b88938019abed661276f7`. Repair pre-write main: `820852a9afb119ab5baba32f7e6b7549eb5bdacb`; old blob `61ce9386fc66a34b2422a5edc1d2eaaea0973a3d`. No CAS, gate, Lean or independent review of this revision is claimed.

This version restores legible formulas and repairs the overstatement that EVERY term of the decomposition satisfies the common finite pole bound. C_f and G_f do; D0f and Dq(C_f) need not do so separately. Packet 07 computes the generic repair obstruction exactly, so this is no longer an unevaluated extra route to E.

## 1. Fixed source and polynomial Bezout identity

Use the one actual source and complete generic-curve bounds of packets 01 and 05. Let Delta(t,q) in C[t,q] be the monic reduced equation of its complete nonproper image, of q-degree d, and put

    R_delta(t)=Res_q(Delta,Delta_q) != 0.

Sylvester's polynomial identity supplies U,V in C[t,q] with

    U*Delta+V*Delta_q=R_delta(t).                       (1)

Here V can be chosen with q-degree less than d. R_delta is a polynomial parameter multiplier, not the derivation delta=d/dt and not the source field degree.

For H=Delta_q*D0-Delta_t*Dq define

    C_f=V*Delta_t*f,
    G_f=U*Delta*D0f+V*Hf-Dq(V*Delta_t)*f.

Expanding the Leibniz rule gives the exact identity

    R_delta*D0f=G_f+Dq(C_f).                           (2)

If f is an original source polynomial, C_f and G_f are original polynomials. No trace selector, finite cover replacement, or division by Delta_q on the source occurs in (2).

## 2. Correct finite-boundary membership

At each finite omitted point b, after splitting write q=alpha+unit*z^e. The E bound is v_b(f)>=1-2e. Then

    v_b(D0f)>=1-3e,
    v_b(Delta)=e,
    v_b(Delta*D0f)>=1-2e.

The local logarithmic Hamiltonian calculation gives v_b(Hf)>=v_b(f). Every target polynomial is regular at b, and Dq of a target polynomial is still a target polynomial. Consequently C_f and G_f both satisfy v_b>=1-2e. The same conclusions hold on the original retained affine source, where all expressions are regular. These arguments include e=1 and all residue fields.

It is NOT asserted that the two separate terms R_delta*D0f and Dq(C_f) satisfy the finite bound 1-2e. Their worse principal parts can cancel in (2). The old phrase 'every term in (1.2)' was too strong.

Thus C_f and G_f can fail membership in Acal and Fcal, respectively, only at the q-poles. This is a generic-curve statement. It does not assert equality of ordinary products and reflexive hulls on the finite normalization surface.

## 3. One coupled finite infinity defect

At a q-pole of order m, the required bounds are

    v(C)>=m+1, v(G)>=2m+1.

A fixed target polynomial V*Delta_t and the bounded space Fcal give a finite lower bound for C_f's order. Therefore only finitely many Laurent coefficients violate its threshold, at the COMPLETE set of q-poles. Let pp_infty(C_f) denote their tuple. Residue degrees and all geometric conjugates are retained.

Packet 05's corrected local formula proves that D0f already satisfies the Fcal infinity bound. Also Dq raises order by at least m. Taking the forbidden jets in (2) therefore gives

    pp_F(G_f)=-pp_F(Dq C_f).                           (3)

The two defects are coupled by the exact source equation; they are not independent obstructions.

## 4. Necessary and sufficient repair condition

A strict bounded decomposition of R_delta*D0f exists exactly when there is a rational r on the same curve with:

    r regular at every retained finite point,
    v_b(r)>=1-e_b at every finite omitted b,
    r-C_f has order >=m_a+1 at every q-pole a.          (4)

Given r, set a=C_f-r and g=G_f+Dq r. Its finite bound in (4) implies that Dq r satisfies the finite Fcal bound. Its infinity jets and (3) prove a in Acal and g in Fcal, with

    R_delta*D0f=g+Dq a.

Conversely a legal decomposition gives r=C_f-a. It satisfies the infinity condition, is regular at the retained points, and Dq r=g-G_f has the finite Fcal bound. If r had a negative leading term z^l with l<1-e, differentiating it would give a nonzero term of order l-e<1-2e. Thus such a term cannot occur; the finite bound in (4) is necessary as well. For e=1 the same argument excludes all poles of r.

Condition (4) is a principal-parts lifting problem for O_C(Kq), with a finite extra divisor at infinity. It is not a claim that every tuple lifts. Packet 07 states the quotient-SHEAF exact sequence and computes its total-residue obstruction.

For the corresponding step applied to R_delta*f rather than R_delta*D0f, add R_delta'(t)*f to g. This term is still in Fcal and does not change the obstruction.

## 5. What a finite matrix can and cannot prove

With a complete Riemann--Roch basis, (4) is a finite linear system. Its source contains the finite principal-part restrictions and its target contains every forbidden infinity coefficient. A quotient of global sections is not a replacement for the sections of the quotient sheaf: the latter are precisely where failure of lifting is measured.

The generic cokernel evaluation is computed in packet 07 as

    R_delta(t)*Lambda(f).

Thus this matrix is not an independent source invariant whose vanishing can be presumed from Hamiltonian stability. The factor R_delta is a unit over k=C(t) and cannot change a nonzero generic obstruction. Its finite zeros must nevertheless be kept in the ORIGINAL polynomial-lattice specialization record.

The exact source-polynomial module formulation in packet 03 and the maximal bounded construction in packet 12 retain those distinctions. None of them asserts that a nonflat residue class has a strict bounded correction.

## 6. Controls and review obligations

For a simple q-pole, Dq is a unit times z^2*partial_z. A constant coefficient is killed, so local order counts alone do not invert the jet map. At finite ramification, cancellation between R_delta*D0f and Dq(C_f) is allowed and can be necessary; it must not be replaced by separate integrality.

The localized hyperelliptic controls can have a nonzero repair obstruction. They do not identify their source with the polynomial plane.

Fresh Luna should verify (1)--(4), especially the repaired finite membership and the converse bound on r, then check packet 07's quotient-sheaf residue calculation. No new run, review, E closure or JC2 conclusion is claimed.