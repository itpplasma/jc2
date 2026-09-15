# R8 CI: logarithmic boundary certificates with all higher modes retained

**Hypotheses and scope.** Characteristic zero; d=3h, integer h>=2; exact corrected normalized R5 descending GGV construction; BOTH leading-root factors and EVERY coefficient-zero stratum. In R=K[q_1,...,q_(d-2),c], with wt(q_i)=i, wt(c)=d, let J_d=(R_(2d),...,R_(3d-2)). Theorems below are **AUTHOR PROOF**, unreviewed. They supply polynomial certificates and a CI SUBIDEAL over a smaller base, not the full CI_d or B16.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
This publishes the previous plaintext cascade package after 18f9555; concurrent work through acc034f is preserved. Main checked at 4a7add6104d021c2f2f3b0e903f66d15096b56c9. The previous dyadic and sharpened certificates have both been replayed.

    TERMINAL CLAIM: all d>=4, J_d is an origin-supported CI.
    ESTABLISHED: R5 Sections 1-3,8; prior R8 repeated-index cubic units;
      half-band section Theorem 3 (boundary unit), monic free-cover theorem.
    FIRST GAP: the remaining low-coordinate support is not eliminated.
    FALSIFIER: a missing high mode, zero scalar, or failed cofactor identity.
    FORBIDDEN: section as projection; free-coordinate inverse; finite
      cases as an all-d proof; a CI subideal as the entire prefix.
    CHECK: check_r8_ci_boundary_cascade.py with sibling section checker,
      original-square identities, complete polynomial cofactors, 58 s cap.

## 1. Exact triangular section

Set r=2h, m=h-2, u=q_r, v_j=q_(r+j), 1<=j<=m. Let pi set ONLY q_i=0 for i<r; retain every higher coordinate and c. Define F0=pi(R_(6h)), G_j=pi(R_(6h+j)), H=pi(R_(7h)). Then exactly

    F0=eta*c^2+gamma*u^3,
    G_j=beta_j*u^2*v_j+T_j(u,v_1,...,v_(j-1)),
    H=delta*u^2*c+T(u,v_1,...,v_m).                       (1)

Here eta is the reviewed R5 unit, gamma=N_(r,r,r), beta_j=3N_(r,r,r+j), and

    delta=9theta^2(110theta^3-178theta^2+95theta-18)/
      [4(3theta-2)(4theta-3)(5theta-3)^2(7theta-6)],
    theta^2=h.                                           (2)

All are scalar units at both roots. The cubic units are the prior R8 Theorem 2. At the first residual row e=2d the prescribed a_(2d)=-c^2/4 has no q-cubic part and the b source has no cubic contribution, so the same diagonal formula applies. This boundary coefficient and (2) are verified symbolically from the original equation by the sibling section checker; half-band Theorem 3 proves the latter unit uniformly.

Every monomial of T_j is a q cubic. If its positive v-indices are i_1,...,i_k, then k=2 or3, their sum is j, and its u-power is 3-k. Every monomial of T has the same description with index sum h; at least two positive indices occur. Proof: three q factors start at weight6h and four at8h; c times two q factors starts at7h. Two q factors have maximum weight6h-4 and c plus one q maximum6h-2. Therefore the weight6h+j rows, j<=h-2, are exactly q cubics. Only u^2v_j can contain v_j. At weight7h the sole c-term is u^2c; the remaining cubics have positive-index sum h, larger than any available single index h-2. All the selected rows lie inside [2d,3d-2]. No equation was replaced by an unsupported truncation.

## 2. Polynomial cofactor construction

Define e(0)=0, e(1)=2 and, for j>=2,

    e(j)=max(e(floor(j/2))+1,
             e(floor(j/3))+2 if j>=3).                    (3)

Its exact closed form is

    e(j)=2+max{a+2b: a,b>=0, 2^a*3^b<=j}
        =2+2b0+1_(j>=2*3^b0), b0=floor(log_3 j), j>=1.    (4)

The first equality follows by the first factor 2 or3 in the product. Replacing two factors2 by one factor3 keeps the objective and decreases the product; hence a maximizing pair has a=0 or1. Comparing these two possibilities proves the second equality, and also monotonicity of e.

**Theorem 1.** There are explicit homogeneous polynomial cofactors with

    u^N=A0*F0+sum_(j=1)^m A_j*G_j+AH*H,
    N=5 if h=2,
    N=5+2b+1_(h>=2*3^b), b=floor(log_3 h), if h>=3.       (5)

Consequently q_(2h)^N lies in J_(3h)+(q_1,...,q_(2h-1)), with every higher mode and c retained. Only scalar units are divided out.

Construct certificates C_j supported on G_1,...,G_j for u^e(j)*v_j. At j=1 use G_1/beta_1. For general j start with u^(e(j)-2)*G_j. A tail monomial a*u^(3-k)*M, where M is a product of k positive v-indices, contains v_i for some i<=floor(j/k). Subtract

    a*u^(e(j)-2+3-k-e(i))*(M/v_i)*C_i.

Every exponent is nonnegative by (3) and monotonicity; the positive indices are <j. After all tails are cancelled, divide the cofactor vector by beta_j. Its value is u^e(j)*v_j. This is a polynomial induction, valid also at u=0.

For h>=3 put L=e(h)-2. A tail of H with k positive indices has an index i<=floor(h/k), so L+3-k>=e(i). Multiply H by u^L and cancel its tails with the C_i exactly as above; divide by delta. The resulting certificate Cc has value u^(L+2)c. Now

    u^(L+2)*F0-eta*c*value(Cc)=gamma*u^(L+5).

Division by gamma proves (5). At h=2 the tail and C_j lists are empty; H=delta*u^2c gives u^5 directly. Every operation is naturally homogeneous; the final weight is rN because 2d=3r. The bounds in (5), for h=2,...,10, are 5,7,7,7,8,8,8,9,9. Minimality is NOT claimed. QED.

The earlier dyadic prescription also works: use e_2(j)=2*bit_length(j), e_2(0)=0, cancel a smallest positive index <=j/2 without using extra u factors, and use L=e_2(h-2). It gives N=5+2*bit_length(h-2). The checker replays both prescriptions; (5) is sharper.

## 3. Homogeneous lift to the actual ideal over a smaller polynomial base

View the cofactors in (5) inside the FULL ring and set

    F_h=A0*R_(6h)+sum_j A_j*R_(6h+j)+AH*R_(7h) in J_d.

Then pi(F_h)=u^N as an EXACT polynomial. Thus every monomial of F_h-u^N has a lower factor q_i, i<r. Let B'=K[q_1,...,q_(r-1)] and

    P'_d=(R_(2d), R_(3(r+1)),...,R_(3(d-2)), F_h) subset J_d. (6)

**Theorem 2.** Normalize the raw rows by their scalar pure-power coefficients. The generators (6) are a monic Groebner basis over B' for an explicit global order, and

    in(P'_d)=(c^2,q_(r+1)^3,...,q_(d-2)^3,u^N).             (7)

Their quotient is FREE over B', basis

    u^i*c^epsilon*prod_(j=1)^m v_j^alpha_j,
       i<N, epsilon<2, alpha_j<3,

rank 2N*3^(h-2), and the generators are a regular sequence.

Proof. Set M=3d^2+1, C=(N+4)(M+d^2)+1. Give each low q_i weight0 and each other variable of natural index i weight Ci-M-i^2 (c has index d). Refine by a monomial order. High weights are positive; this is also a relative monomial order over B'.

In R_(2d), the only high-only terms are c^2 and u^3, and omega(c^2)-omega(u^3)=M-6h^2>0. A term with a low factor has high natural weight at most2d-1, so it loses since C>2(M+d^2). Thus c^2 leads. In R_(3s), r<s<=d-2, every high-only term has at least three factors. With three indices summing to3s, their squares sum to at least3s^2, with equality only for q_s^3. Four or more factors lose because M>3s^2. Terms with a low factor lose because C>3(M+s^2). Hence q_s^3 leads with its proved scalar unit.

Finally F_h is homogeneous of weight rN and every other term has a low factor. Its omega is at most C(rN-1), while omega(u^N)=CrN-N(M+r^2)>C(rN-1). All leading monomials in (7) are monic and pairwise coprime. The product criterion gives a monic Groebner basis over B', unique normal forms, the displayed free basis, and regularity as in the previous free-cover theorem. No coefficient polynomial is inverted. QED.

The relative Hilbert series is

    [sum_(i=0)^(N-1)t^(ri)]*(1+t^d)*
    prod_(s=r+1)^(d-2)(1+t^s+t^(2s)) / prod_(i=1)^(r-1)(1-t^i).

The origin fiber has top weight r(N-1)+d+2sum_(s=r+1)^(d-2)s. Its top-coefficient pairing is perfect over B' by the previous free-cover complementary-basis argument, which needs only strictly decreasing monic reductions and the rectangular standard basis. IMPORTANT: F_h is a polynomial combination of raw rows, not a unit row replacement. A presentation of the full quotient must retain every original row not explicitly imposed.

## 4. Checks, adjacent-degree target, and controls

Publication replay: `python3 check_r8_ci_boundary_cascade.py`, 55 PASS, zero failures, 1.252 seconds; 58-second cap. It reconstructs all higher-mode polynomials and complete cofactor vectors at d=6,9,...,30, both roots, including split d=12,27. The lift is checked with ALL coordinates at d=6 and with all high coordinates plus q_1 at d=9,12. Both d=12 cofactor identities are also verified over Q with tau=6,-6. No rational Groebner basis was computed. Every stated prediction matched.

The previous continuation isolated, but did not prove, a coefficient K_h for d=3h+2, r=2h+1: after setting only lower q_i=0, on u=q_r!=0 the pure cubic rows force v_j=A_j*v_1^j/u^(j-1), j<h. The marked absence of q_(d-1) makes the next cubic row K_h*v_1^h after normalization. Its uniform nonvanishing was the next target, not an inference from sign probes. The current checker compares that recurrence with actual rows at d=8,11,...,32 but claims no all-h nonvanishing on that basis.

First gap: B' still has 2h-1 coordinates. The remaining raw rows are not proved to eliminate its non-origin support. Full CI_d, B16 and JC2 remain unproved; no independent review or repository-wide gate is claimed. The inherited full d=4 length90/top20 calibration is unchanged.

Controls: all higher-coordinate and c zero strata survive the polynomial cofactor construction. Only eta,gamma,beta_j,delta are inverted, all scalar units. The weighted curve x=y^2 warns against section-to-global inference; the older d=3 family is outside this scope and remains in the sibling checker. Abhyankar, triangular and composition brackets are replayed there. Completion, finite-row, (32,48) and extreme-row controls retain their upstream dictionary exclusions. Relative freeness is never identified with Artinianity over K.
