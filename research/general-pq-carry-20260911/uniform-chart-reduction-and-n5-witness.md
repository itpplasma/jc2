# The uniform reduction of the d=4 chart system and the n=5 witness

13 September 2026. **PROVED HERE at the stated scope for its four
positive items (root projections polynomial and descending for arbitrary
m, the high-row normal form G=P_n+sum lambda_j P_j, the residual rows
exactly w^0..w^(3m-2) with the closed formula, the resonance indices
3,6,..,3m-3) and for the n=5 falsifier: Astra one-shot, lane L-F, 545
exact checks; independent Opus review PASS (fresh oracle, 75 checks,
brute-force rank confirmation of the high-row solution space for five
(m,n); recorded in `chris-wave-independent-reviews-20260913.md`). The
review's presentational repairs: the sharper bound deg_t phi_h <=
min(2m-ceil(h/2), 3m-h) makes f_0 the exact m-th power; the exchange of
expansions is settled by deg_t q_k <= 3j-k/2, giving deg_r c_l <= 6j-2l;
the witness also satisfies both GGV faces (review oracle B9); the
multinomial tail formula is verified through n=7.** Outcome: the arbitrary-odd-n
exclusion at m=2 is NOT proved; the naive repetition of the (2,3)
elimination fails at n=5 for an exactly exhibited reason. Durable content:

1. **Uniform reduction (m arbitrary).** Under the literal chart
   hypotheses every root projection P_j=[F^(j/m)]_+ (polynomial part of
   the Laurent expansion at w=infinity) is polynomial in (r,w) and lies in
   the descent ring; every solution of the high rows is
   G=P_n+sum_(j<n) lambda_j P_j with every constant retained; the residual
   rows are exactly w^0,...,w^(3m-2); closed binomial-tail formulas give
   the residual rows for arbitrary n; the rational Euler recursion has
   resonances exactly at tail indices 3,6,...,3m-3.
2. **The (2,3) chain reproduced** (nonzero constant D, W=z, 3TT'=z).
3. **The n=5 witness.** A=r(r-w)^3-(w-r)^2, B=r(w-r)+1/3, F=A^2+B,
   G=P_5-(5/24)A satisfies descent, the rectangle and both prescribed
   leading faces, has R2=r^2!=0 and J(F,G)=5r^2/8: every positive w-row
   vanishes without forcing R2=0, because at n=5 the highest residual row
   constrains a new mixed remainder rather than R2. It is an
   intermediate-step falsifier, not a Keller pair (it fails row 0 and the
   nonzero row-1 scalar); the W=0 stratum is retained.
4. **m=3.** The exhaustive two-digit form F=A^3+A B1+B0 with 57 retained
   coefficients; a descended composition control realizes the additional
   index-6 resonance. No consistent full m=3 Keller system is claimed.
5. **Controls.** Max's family violates the leading form; the (32,48)
   near-Keller control fails the used equation J_11=0 (J_11=486 r^4); both
   roots of the extreme-row control keep their nonzero row-2 defect.

Exact remaining gap: exclude the complete mixed-tail equations with kappa
nonzero for every odd n (no reduction to the n=3 equations exists); the
parallel lane L-G handles (2,5) and (2,7) by direct computation. A
complete exclusion for all admissible (m,n) would exclude degree gcd 16 for
a degree-sum-minimal counterexample. JC2 remains OPEN.

Frozen lane files: candidate SHA256 `2d068eb40602dea712d3f96f6b09cddd3d7cd48aa0a88095974b977549b3b783`, checker SHA256 `a0104398877ec339bbba08e2ffff9bd135df56fa84fa024d77fce4f83ca0ede8` (copied
verbatim as `check_uniform_chart_reduction.py`).

The lane text follows unchanged.

---

# Bounded lane LF: d=4 chart, m=2 and odd n

Started 2026-09-13 20:12 UTC. Read-only repository lane; all artifacts are in this directory. No external models, web, or repository mutations.

## Working packet (DISCOVER)

TERMINAL CLAIM: For every odd n>=3, no polynomial pair F,G in C[r,w] satisfying the literal d=4 chart hypotheses with m=2 has Jacobian J(F,G)=-kappa*w, kappa nonzero. Subsequently locate the first obstruction to general m; no claim about unrestricted JC2.

ESTABLISHED: The supplied (2,3) snapshot reports an exact row contradiction using F=A^2+B, the polynomial part of B^2/A, and rows 4,3,2,1. Its derivations and normalization still require reading and independent identity checks here.

FIRST GAP: Do the top-down rows for arbitrary odd n, with every permitted kernel constant retained, reduce the low rows to the same obstruction? In particular, neither a universal binomial normal form nor elimination of lower odd powers is assumed.

FALSIFIER: A retained kernel stratum, exact row calculation, or listed hostile control contradicting a proposed universal implication. A mechanism excluding a control that satisfies all hypotheses used is invalid.

FORBIDDEN INFERENCES: Finite verification is not a universal proof; no discarded zero strata or resonant Euler kernels; no coefficient-field to polynomial descent; no leading-form replacement; no promotion from this chart to unrestricted JC2.

CHECK: Read authoritative chart/descent and snapshot; state each computable prediction before executing it; verify identities independently for n=3,5,7; identify exact control failures. For general m retain resonances and stop at the first unsupported implication.

Initial prediction P0 (before computation): J(F, polynomial_part_w(F^(n/2))) can be expressed from the negative w-tail because the full formal binomial series commutes with F. This identity alone does not predict that the tails or kernel constants are the same for different n.

## Universal tail calculation: prediction P1 (20:17 UTC)

Put F=sum_(i=0)^6 f_i(r)w^i, f6=r^2. Let S=sum_(j odd,1<=j<=n) lambda_j F^(j/2), lambda_n=1; every lambda_j is retained. Write G=S_+ + E(F), with E arbitrary of degree <=(n-1)/2, whenever this normal form is proved, and S_-=sum_(ell>=1) t_ell(r)w^(-ell). Prediction: the only residual rows are s=0,...,4 and

    J_s(F,G)=sum_(i=s+2)^6 ((i-s-1) f_i' t_(i-s-1) + i f_i t_(i-s-1)').

Thus rows 4 and 3 force t1=t2=0 in C(r), whereas row 2 gives t3=c0/r, with the resonant constant c0 retained. These assertions follow from rational Euler equations, not an assumption that t3 vanishes. The proposed identification of these general tails with the n=3 remainders is NOT made.

Repository input branch chris was read at HEAD 85b47fe3a791f3e16102d5ca44e035f5e2feac8d; sources may be concurrently updated by the controller. The provided snapshot is a frozen local input. No state-changing git command was run.

P2 (before a polynomiality stress test): The high-row root projections P_j=(F^(j/2))_+ need not remain polynomial in r at arbitrarily large j. For n=3,5,7 the supplied quotient formulas predict polynomiality after descent; for n=9 the first quotient B^5/A can in principle have an r-pole. I will test the exact descended input A=r(r-w)^3-w^2+1, B=r*w^2+w+1. An r-pole would refute only the assertion that the unrestricted high-row solution space is automatically polynomial for every F and n, not the requested nonexistence theorem.

P2 outcome: The exact descended stress input has polynomial projections for every tested j=1,3,5,7,9,11. It does not falsify universal polynomiality. The initial suspicion is replaced by a filtered proof target: in t=rw coordinates, r^(2m)F(r,t/r) has leading term t^(2m)(t+1)^m; the coefficient of r^k is divisible by t^(max(0,2m-k))(t+1)^(max(0,m-floor(k/2))). This should imply that every projection (F^(j/m))_+ is polynomial and descends, by inspecting the finitely many r-orders k<2j. This is a proof target, not promoted on the finite test.

P3 (before symbolic residual comparison): For n=5 and n=7 the residual expressions involve genuinely new Euclidean remainders, not just scalar multiples of the n=3 Sigma. The exact common formula using the first five negative w-tail coefficients remains valid and will be independently checked.

P4 (before exact falsification of the proposed n=3 bridge): Set

    A=r(r-w)^3-(w-r)^2,
    B=r(w-r)+1/3, W=0, K=r, U=1/3-r^2.

These satisfy the literal F support/top/descent hypotheses. I predict that for a suitable retained lambda1, G=P5+lambda1*P1 has vanishing residual rows 4 and 3 although R2=r^2 is nonzero. This would decisively refute the inference "the two highest residual rows force the same R2=R1=0 for all odd n". It would not be a full Keller solution; the lower rows must remain visible.

P4 outcome (exact, 20:26 UTC): lambda1=-5/24 works. With G=P5-(5/24)A, direct differentiation gives

    J(F,G)=5*r^2/8.

Thus ALL positive w-rows vanish, while R2=r^2!=0. The pair satisfies F and G support, leading forms and descent (to be included in the standalone control checks). It fails row 0 and fails the required nonzero row-1 scalar: it is NOT a Keller pair. This is a decisive obstruction to repeating the snapshot's R2=R1=0 implication for arbitrary odd n. The residual Euler equation kills a different tail coefficient at n=5.

Next bounded repair prediction P5: Keeping A=r(r-w)^3-(w-r)^2+D(r), B=r(w-r)+1/3 and G=P5-(5/24)A, the high two residual rows still vanish, but the lower rows should constrain D. This is a test of whether the new exact n=5 stratum itself can be eliminated; it is not a claim that all n=5 strata have this form.

P5 outcome: Writing D'=dD/dr, direct differentiation yields

    J2=-(15/8)r^2(rD'+2D),
    J1=(5/4)r(3r^2-1)(rD'+2D),
    J0=-(5/8)r^2((3r^3-2r)D'+(6r^2-4)D-1).

Thus row 2 forces D=0 for polynomial D; then J1=0 and J0=5r^2/8. This entire displayed repair stratum is excluded, but its special shape has NOT been derived from the general n=5 equations. The failed inference remains the general reduction of the new remainders to the n=3 Sigma; eliminating this one stratum does not repair it.

## General-m tail normal form: prediction P6

Let D=3m, f_D=(-r)^m and f_(D-1)=m(-r)^(m-1)A2, A2=3r^2+a*r-1. The rational Euler recursion predicts the following necessary and sufficient condition on the first D-1 coefficients of T=S-G for all residual rows J=-kappa*w:

    T = sum_(j=1)^(m-1) nu_j F^(-j/m)
        + q_m*w^(-(3m-2)) + q_m*h_m*w^(-(3m-1)) + O(w^(-3m)),
    q_m = (-1)^(m+1)*kappa/(m*r^(m-1)),
    h_m = (15m-9)*r/5 + (2m-1)*a/2 - (m-1)/r.

Every nu_j is a free complex constant. Homogeneous resonances occur exactly at negative-tail indices 3,6,...,3m-3. In particular the m=3 index-6 kernel is retained. The proof will be coefficient induction, and the two forced coefficients will be checked independently by direct differentiation for m=2 and m=3.

P7 (before m=3 checks): F=A^3+b, G=A^4+(4/3)b*A with b any constant is a descended composition control with the prescribed m=3,n=4 top forms and J=0. It has nonzero resonant coefficient t6=2*b^2/(9*r^2) when b!=0; hence the index-6 kernel cannot be set to zero using vanishing rows. It fails the nonzero row-1 Keller scalar. A separate F=A^3+A*(r*w^2+w)+1 will test a genuine two-digit remainder and the eight-row formula, without predicting a full Keller solution.

P8 (before named-control replay): The near-Keller (32,48) control has J11!=0 while J12=J13=J14=0, so it fails a high-row equation used even to obtain the binomial normal form. Its first low failure remains J2(0)=-1683/8. Max's N=2 control has J=-kappa*(w+5r^3w^4+4r^6w^7), violates the required H^2 top form, and uses q=9 rather than q=12. The extreme-row control retains both roots of 6tau^2-5tau+324 and has J2(0)=36(9tau-5)!=0; it also lacks the required H^2,H^3 top forms. No claimed exclusion may be attributed just to its cusp.

# Mathematical result and exact remaining obstruction

Evidence labels in this section: **PROVED HERE** means the written algebraic proof below, with symbolic identities replayed independently. It does not mean external independent review. **OPEN** means no proof supplied. The requested arbitrary-odd-n nonexistence theorem is **OPEN in this lane**. The failed repetition of the n=3 remainder step is **REFUTED HERE** by the explicit n=5 control.

## 1. Normalization and a uniform polynomial-root projection lemma (PROVED HERE)

The nonzero constants c and lambda_0 can be normalized to 1 exactly as in the supplied snapshot. Choose nonzero a_s,b_s with a_s*b_s=c and lambda_0*b_s/a_s=1; replace r=a_s R,w=b_s W and scale F,G by a_s^(-4m),a_s^(-4n). The new scalar is kappa*a_s^(1-4m-4n)*b_s^2, still nonzero. This is an invertible diagonal source/target scaling and preserves all zero strata. The letter a below is an ordinary retained coefficient, not a_s.

**Lemma.** Suppose F in C[r,w] has total degree 4m, top form H^m, H=r(r-w)^3, w-degree 3m and top w-row (-r)^m, and satisfies all descent slices (D). For every integer j>=0 define

    P_j = [F^(j/m)]_+,

where the root at w=infinity has leading term (-r)^j*w^(3j), and + retains nonnegative w-powers. Then P_j is in C[r,w], satisfies (D), has total degree 4j and top form H^j, and has top w-row (-r)^j. Here P_0=1. No coefficient parameter is inverted.

**Proof.** A negative weight -h slice has the form w^h*phi_h(t), t=rw, with deg(phi_h)<=3m-h and (t+1)^ceil(h/2) dividing phi_h. If h>2m the degree is smaller than the required divisor degree, so the slice is zero. Hence

    Ftilde(r,t)=r^(2m)*F(r,t/r)=sum_(k>=0) r^k f_k(t)

is polynomial. Its r^0 coefficient is (-1)^m*t^(2m)*(t+1)^m. For every k, the nonnegative r-exponents of the original monomials and descent give

    t^max(0,2m-k) * (t+1)^max(0,m-floor(k/2)) divides f_k(t).

Its leading coefficient as a polynomial in t of degree 3m is the constant (-1)^m. Thus Q_j=[Ftilde^(j/m)]_+ in t is automatically a polynomial in r,t. Expand this root r-adically around f_0. In a contribution to r^k, division by f_0 loses at most k powers of t and at most floor(k/2) powers of t+1. Consequently, for k<=2j its coefficient q_k(t) is polynomial and satisfies

    t^(2j-k)*(t+1)^(j-floor(k/2)) divides q_k(t).

These calculations commute with the t-positive projection: f_k/f_0 has t-degree at most zero (strictly negative for k>0), and the root has a fixed finite upper t-degree 3j. The coefficient with k<=2j already is polynomial in t. Therefore

    P_j(r,w)=r^(-2j)*Q_j(r,rw)

has no negative power of r: for k<2j its t-degree is at least 2j-k; for k>=2j this is automatic. Its negative weight -h slice corresponds to k=2j-h and is divisible by (t+1)^(j-floor(k/2))=(t+1)^ceil(h/2). This proves polynomiality and descent simultaneously.

Finally, the usual w-inverse binomial recursion gives deg_r [w^(3j-k)]P_j <= j+k, since deg_r([w^(3m-i)]F/(-r)^m)<=i. Thus total degree is at most 4j. The total-leading root is H^j, giving equality and the asserted leading form. This proof covers all parameter-zero and repeated-root strata. It uses formal series only to prove finite polynomial identities, not to infer a Keller inverse.

In particular A=P_1 always is the following seven-parameter polynomial, independently of m:

    A=-r*w^3+A2*w^2+A1*w+A0,
    A2=3r^2+a*r-1,
    A1=-3r^3+b*r^2+d*r+a,
    A0=r^4+e*r^3+f*r^2+g*r+h.

The constants A2(0)=-1 and A1(0)=a are exactly its weight -2 and -1 descent conditions. Since F^(1/m)-A=O(w^(-1)), the remainder F-A^m has w-degree <=3m-4, total degree <=4m-1, and descends. For m=2 this is exactly

    B=U+K*w+r*W*w^2,
    K=W(0)+r*V,
    deg U<=7, deg V<=5, deg W<=4.

All 26 coefficients of F are retained. For m=3 the remainder has w-degree at most 5, not at most 2. Thus even the remainder size already changes in general m; a single quadratic B cannot be assumed there.

## 2. Exhaustive high-row normal form, with all constants (PROVED HERE)

For arbitrary m,n the complete solutions of the high-row subsystem

    J_s(F,G)=0 for s>=3m-1

with the prescribed G support and top form are precisely

    G=P_n+sum_(j=0)^(n-1) lambda_j P_j,  lambda_j in C.

Indeed J(F,F^(j/m))=0 formally, and its negative tail starts at w^(-1), so J(F,P_j) has w-degree at most 3m-2. The preceding lemma gives every required polynomial/support/descent property. Conversely, the highest nonzero w-row k of the difference of two solutions obeys

    m*(-r)^m/r * (k*g_k-3r*g_k')=0.

For a polynomial g_k this has a nonzero solution exactly when k=3j, and then g_k is a constant multiple of r^j. Subtract a multiple of P_j and descend in k, retaining every constant; at k=0 the solution is constant. Only nonzero numerical Euler eigenvalues are divided out. This proves exhaustiveness in every stratum.

For m=2, even P_(2j)=F^j are determinant-zero target shears. Therefore, modulo these terms,

    S=F^(n/2)+lambda_(n-2)F^((n-2)/2)+...+lambda_1 F^(1/2),
    G=S_+.

The odd projections P_j are essential. Literal terms A*F^k are not, by themselves, solutions of the high-row equations: for example J(F,A*F)=F*J(F,A) need not have w-degree <=4. A translation of F removes one next-highest odd constant, not every lower odd constant. At n=3 it absorbs lambda_1; at n=5 another essential odd constant remains.

## 3. Closed residual rows and a finite closed formula for every odd n (PROVED HERE)

Write F=sum_(i=0)^(3m) f_i(r)w^i and T=S-G=sum_(ell>=1)t_ell(r)w^(-ell). Direct differentiation of J(F,S)=0 gives the exact identities

    J_s(F,G)=sum_(i=s+2)^(3m)
      ((i-s-1)*f_i'*t_(i-s-1)+i*f_i*t_(i-s-1)'),
    0<=s<=3m-2.                                      (R)

All higher rows vanish. Thus the residual rows for m=2 are ALWAYS 0,1,2,3,4; for m=3 they are 0,...,7. This is not an arbitrary truncation: higher negative tail coefficients cannot enter these polynomial rows.

Here is an explicit finite multinomial expression, without division by W, for every m=2 tail coefficient. For odd j and ell>=1 put

    t_ell^(j) = sum_(k=(j+1)/2)^floor((3j+ell)/4) binom(j/2,k)
      sum_(v0+v1+v2=k; d=2v2+v1+ell-3e>=0)
        (k!/(v0!v1!v2!))*U^v0*K^v1*(rW)^v2*(-r)^(-e)
        sum_(u1+2u2+3u3=d)
          ((-e)_(u1+u2+u3)/(u1!u2!u3!))
          *(-A2/r)^u1*(-A1/r)^u2*(-A0/r)^u3,
    e=2k-j.

The falling factorial is (z)_q=z(z-1)...(z-q+1), with (z)_0=1. The total t_ell is sum_(j odd<=n)lambda_j*t_ell^(j), lambda_n=1. To compute (R) only ell=1,...,5 are needed. This is a closed finite formula at arbitrary n, not a sampled pattern. It follows by expanding A^(-e) and B^k and matching the coefficient of w^(-ell). Terms with k<=j/2 have no negative w-powers, and k>(3j+ell)/4 cannot contribute by degree.

For clarity, the rational Euler equations themselves can be solved uniformly in m. With A2 as above, put

    q_m=(-1)^(m+1)*kappa/(m*r^(m-1)),
    h_m=(15m-9)*r/5+(2m-1)*a/2-(m-1)/r.

The residual identity J=-kappa*w is equivalent to the following equality through negative order 3m-1:

    T = sum_(j=1)^(m-1) nu_j F^(-j/m)
        +q_m*w^(-(3m-2))+q_m*h_m*w^(-(3m-1))
        +O(w^(-3m)), nu_j in C.                       (E)

Proof: after all preceding tails have been removed, the row indexed 3m-ell-1 is a nonzero multiple of 3r*t_ell'+ell*t_ell. Its rational kernel is zero unless 3 divides ell, when it is C*r^(-ell/3). At ell=3j subtract a suitable constant times F^(-j/m), which commutes with F and has precisely this leading term. This handles ell<=3m-3 without discarding the resonant constants. Row 1 then uniquely forces t_(3m-2)=q_m. Row 0 uses f_(3m-1)=m(-r)^(m-1)A2; writing t_(3m-1)=q_m*h reduces it to

    3r*h'+2h=(3m-2)*A2'+(1-m)*A2/r,

whose unique rational solution is the displayed h_m. The remaining homogeneous powers r^(-(3m-2)/3), r^(-(3m-1)/3) are nonrational. This proves (E), including sufficiency for all residual rows.

For m=2, write nu_1=-c0. Equivalently the five conditions are

    t1=t2=0,
    t3=c0/r,
    t4=c0*A2/r^2-kappa/(2r),
    t5=c0*(A1/r^2+A2^2/r^3)
           +kappa*(-21/10-3a/(4r)+1/(2r^2)).           (E2)

The c0/r term is retained, not inferred to vanish. A proof of nonexistence for all odd n must show that the mixed multinomial tails cannot satisfy (E2) with kappa!=0. That implication is not proved here.

## 4. The n=3,5,7 projections and their verified residuals

Keep C=-rW^2*w-2WK-A2W^2 and Sigma=B^2-A*C=R2*w^2+R1*w+R0, where

    R2=(K+A2W)^2+rW(2U+A1W),
    R1=rA0W^2+A1A2W^2+2A1WK+2KU,
    R0=U^2+A0A2W^2+2A0WK.

Descent gives K+A2W=rY and R2=rE, with polynomial Y,E. Define

    Q3=B*C-rW*E*w-W*R1-rY*E,
    Q4=A*C^2+2C*Sigma-rE^2*w-2E*R1-A2*E^2,
    Q5=-r^2W^5*w-rW^4(5K+3A2W).

Polynomial division in w gives exactly Q3=[B^3/A]_+, Q4=[B^4/A]_+, Q5=[B^5/A^3]_+. Their quotient identities were checked with all six independent coefficient symbols A2,A1,A0,W,K,U, not just numeric specializations. Thus

    P3=A^3+(3/2)AB+(3/8)C,
    P5=A^5+(5/2)A^3B+(15/8)AB^2+(5/16)Q3,
    P7=A^7+(7/2)A^5B+(35/8)A^3B^2+(35/16)AB^3
             +(35/128)Q4-(7/256)Q5.

Let JAB=J(A,B). Compact closed full-Jacobian formulas are

    J(F,P1)=-JAB,
    J(F,P3)=-(3/2)B*JAB+(3/8)J(F,C),
    J(F,P5)=-(15/8)B^2*JAB+(5/16)J(F,Q3),
    J(F,P7)=-(35/16)B^3*JAB+(35/128)J(F,Q4)-(7/256)J(F,Q5).

Every apparent term above row 4 cancels. The checker verifies these identities against (R), using all six independent coefficients AND all six independent derivative jets. The closed multinomial tails are independently compared with an inverse-polynomial coefficient recurrence for each n=3,5,7. A separate one-parameter descended family is checked by expanding the full polynomials and directly differentiating them. Therefore the symbolic verification does not assume the sought nonexistence result.

## 5. Reproduced n=3 contradiction (PROVED HERE, fixed n=3)

A target translation of F absorbs the retained lambda_1*A term, without changing C. Even kernel terms do not affect the determinant. Then

    J(F,P3)=(3/8)(J(B,C)-2J(A,Sigma)).

Row 4 gives -(3/4)(3rR2'-2R2)=0, hence R2=0 for polynomial R2. Row 3 then gives -(3/4)(3rR1'-R1)=0, hence R1=0. Row 2 gives

    6R0'-(rW^3)'=0.

Put D=W^2(3K+2A2W). The exact row-1 reduction identity, including the terms used to reduce it, is

    8J1=3rD'+D+2A2(6R0'-(rW^3)')
              -12A0'R2-6A1'R1+6A1R1'.

Consequently 3rD'+D=-8kappa, so coefficientwise D=-8kappa is a nonzero constant. The product defining D now proves W=z is a nonzero constant; W=0 and every positive-degree W stratum are excluded by this equation itself, not by saturation. Descent gives D(0)=z^3 and kappa=-z^3/8. Put L=r+a/3. Then

    K=z(1-2rL),
    U=-(z/2)(A1+rL^2),
    A0=L^2-2rL^3-A1L,
    R0=(z^2/4)(A1+3rL^2-2L)^2.

The last three formulas follow in order from D=z^3, R2=0 and R1=0; division by z occurs only after z!=0 has been proved. With

    T=A1+3rL^2-2L
      =(b+2a)r^2+(d+a^2/3-2)r+a/3,

row 2 is 3*T*T'=z. A constant T gives zero; a nonconstant T gives degree 2deg(T)-1>=1. Both contradict nonzero constant z. This uses neither row 0 nor any cusp factorization. The checker reproduces the exact residual syzygies, square identity and the snapshot's small nonzero-z polynomial certificate.

## 6. Exact failure of that bridge at n=5 (REFUTED inference)

For n=5, put Delta3=B^3-AQ3=D2*w^2+D1*w+D0. Its exact coefficients are

    D2=r*(W R0+Y R1+E(U+A2Y+A1W)),
    D1=K R0+(U+A1W)R1+rE(A1Y+A0W),
    D0=U R0+A0W R1+rA0Y E.

For the fully retained odd combination P5+lambda3*P3+lambda1*A, the first tail is

    t1=-(5/16)D2/r+(5/128)rW^4
                 -(3/8)lambda3*R2/r-(1/2)lambda1*W.  (N5)

Row 4 forces THIS polynomial to vanish. It does not force R2=0. An exact witness with all structural chart hypotheses is

    A=r(r-w)^3-(w-r)^2,
    B=r(w-r)+1/3,
    F=A^2+B,
    G=A^5+(5/2)A^3B+(15/8)AB^2-(5/16)r^2-(5/24)A.

Here Q3=-r^2, lambda3=0, lambda1=-5/24, W=0, K=r, U=1/3-r^2. Direct calculation gives

    R2=r^2!=0,
    J(F,G)=5r^2/8.

Thus the witness satisfies every high row and even residual rows 4,3,2,1 with zero right side, while keeping R2 nonzero. It fails row 0 and the required nonzero row-1 scalar. It is not a Keller solution, and it does not refute a possible proof using kappa!=0 at an earlier stage. It decisively refutes the proposed reuse of the n=3 row-4/row-3 elimination before that stage.

Its descent also has an explicit original-polynomial realization. With R=xy^3-y and V=xy^2,

    A=R^4+(2-3V)R^2+3V^2-4V+1-x,
    B=V-R^2-2/3.

Substitution gives the displayed chart pair. Its original Jacobian is -(5/8)*y*R^2, visibly nonconstant. No leading-form hypothesis has been changed in making this control.

The tested repair allowing A -> A+D(r) with the same B and odd constants is excluded by row 2 as recorded above: it forces rD'+2D=0, hence D=0 and J1=0. This is a restricted repair only. After these two cycles the old R2 mechanism was not pursued through more special cases.

**Exact first unsupported implication for m=2:** the arbitrary retained odd combination of the new binomial remainders satisfying (E2) with kappa!=0 must be impossible, or must yield an actual degree-(2,3) chart mate with nonzero scalar. Neither statement follows from (N5), and neither is constructed here. The n=3 D/W/T suffix cannot simply be transplanted after setting its unforced R2,R1 to zero.

## 7. General m: what extends and what fails (PROVED formulas; OPEN exclusion)

The polynomial-root lemma, the full kernel-parametrized high-row form, the 3m-1 residual rows (R) and the rational-tail solution (E) extend to every m. For m=1 all P_j are powers of F, so the high-row normal form already gives J=0 and rules out nonzero kappa.

At m=3, A still has exactly the seven displayed parameters, but F-A^3 can have w-degree 5 and several independent lower digits. The explicit descended test

    F=A^3+A*(r*w^2+w)+1

already has a nontrivial term of w-degree 5 and a separate constant digit. Its P4 was constructed by the independent series recurrence, and all eight residual rows were checked by direct differentiation. It was not represented as a solution of the Keller equations.

Moreover (E) contains two independent resonant constants, at tail indices 3 and 6. They really occur: for arbitrary constant b,

    F=A^3+b,
    G=A^4+(4/3)b*A,

satisfy the full support, top forms and descent, and have J=0. Their formal tail has t3=0 and t6=2b^2/(9r^2), nonzero for every b!=0. Thus the second resonant kernel cannot be killed by a polynomial-Euler argument applied to a rational tail. Both b=0 and b!=0 are retained. This control fails the nonzero row-1 scalar; it is not evidence that the full m=3 Keller system is consistent.

The first missing general-m bridge is therefore the elimination of several coupled polynomial remainders and all these resonant constants from (E), while retaining every lower root mode. The m=2 nonexistence proof has already failed to generalize at n=5, before m=3 is reached. No full consistent m=3 system and no general contradiction are supplied.

## 8. Named hostile controls and precise scope

* Max's finite-row family has q=p+1. For p=8, q=9, not 12. Its coefficient [r^7*w]F is zero, while H^2 requires -6. At N=2 it obeys descent and the degree bound but has leading form r^8, and its full determinant is -kappa*(w+5r^3w^4+4r^6w^7). The wrong leading form prevents application of the root-projection theorem. The later nonzero row is explicitly retained.
* The actual supplied (32,48) near-Keller pair satisfies the top forms and descent but fails the USED high-row equation J11=0: direct differentiation gives J11=486r^4. It has J12=J13=J14=0, J0=0, J1=108, and J2(0)=-1683/8. It therefore never reaches the exhaustive high-row normal form. A cusp alone is not used to reject it.
* The extreme-row control keeps both roots of 6tau^2-5tau+324. It has J0=0, J1=108 and J5=54r^2(6tau^2-5tau+324)=0, but J2(0)=36(9tau-5)!=0 for either root. Its w-degrees are 3,3, so it also fails the prescribed H^2,H^3 leading data. Its complete descent and L=1 cusp are preserved in the checker.

A proof excluding every admissible coprime m<n in this literal d=4 chart would establish that no polynomial Keller pair meets these exact rectangle, monic-top, descent-ring and GGV-polygon hypotheses. With the repository's separately proved coverage of a degree-sum-minimal counterexample, that would exclude gcd(deg P,deg Q)=16 for that minimal counterexample. The m=2 theorem alone would exclude only the family (deg P,deg Q)=(32,16n), odd n>=3, within those hypotheses. This lane has NOT proved that family theorem or the general theorem. The universal normal form and the n=5 falsifier are not an unrestricted JC2 result.

## Final self-audit and verification

The default standalone run `python3 -B check_candidate.py` passed 460 counted exact checks, with additional quotient-degree assertions, under SymPy 1.14.0. In particular it checked all six coefficient symbols and all six independent derivative jets for n=3,5,7, rather than relying only on the smaller one-parameter examples. It also reconstructed the n=5 witness in the original plane and obtained J_xy=-(5/8)yR^2 independently.

The root-projection proof was checked for the potentially dangerous exchange of the r-adic and w-inverse expansions. After t=rw, Ftilde is monic up to a constant in t, and the t-degree of f_k/f_0 is nonpositive (strictly negative when k>0 because the top w-row is fixed). Thus both expansions lie in the same series algebra with bounded upper t-degree. Positive projection cannot introduce the missing negative r-exponents. The proof does not use generic rank, saturation, or regularity of a coefficient cover.

Final extra prediction P9: for the independent descended deformation F=A_base^3+tau*w^5*(1+rw)^3 (the added term is exactly tau*x^3*y in the original plane), both P1 and P4 remain polynomial, descend, and have top forms H and H^4 for every symbolic tau, including tau=0. This tests the root-projection lemma without initially presenting F as A^3 plus a remainder of degree <=5. A bounded check supports the written proof but does not replace it.

P9 outcome: both symbolic projections passed the support, top-row, leading-form and every descent-slice test, with tau retained. This check is now included in the default standalone reproducer.

Rectangle/polygon scope audit: the chart support and (D) used above do preserve the original rectangle. A nonnegative-weight monomial r^i*w^j (i>=j) descends as R^(i-j)*(xy^2-1)^j and has original x-degree at most i and y-degree at most 3i-j. A negative-weight slice of weight -h descends as x^e*y^(2e-h)*psi(xy^2-1), e=ceil(h/2); its largest original x-degree is the largest t-degree i in the slice and its y-degree is at most 2i-h=3i-j. Hence i+j<=4m gives deg_x<=4m and deg_y<=12m. The monomial r^(4m) gives the exact rectangle corner and pure leading x-coefficient y^(12m). The total-chart degree gives the (4,-1) face H^m under the established monomial dictionary, while the maximum (1,-1) chart weight gives the original (-2,1) face R^(4m). These are the two GGV polygon bounds. In particular the n=5 witness has the literal original rectangle and both faces; its failure is the displayed determinant, not hidden failure of those hypotheses. Its origin values are F(0,0)=1/3 and G(0,0)=-1/24, so the origin vertex is present too.

## Complete remainder structure, including the m=3 two-digit form

For general m>=2, the remainder E=F-A^m is completely parametrized by the following linear slice spaces; this is stronger than merely giving its maximum w-degree. Put M=3m-4 and L=4m-1. For weight ell>=0 the slice is

    r^ell*psi_ell(rw),
    deg psi_ell <= min(M,floor((L-ell)/2)).

For weight -h<0 it is

    w^h*(1+rw)^ceil(h/2)*chi_h(rw),
    deg chi_h <= min(M-h,floor((L-h)/2))-ceil(h/2).

A negative upper bound means the slice is zero. These are independent vector spaces, with every scalar coefficient free. In particular only h<=2m-3 can be nonzero. Conversely, any such E and any displayed A produce an admissible F with P1=A. The bounds make F-A^m too small in w to alter the polynomial part of the m-th root. This supplies the general remainder structure without assuming any coefficient is nonzero.

At m=3 there is a more compact, exhaustive form

    F=A^3+A*B1+B0,
    B_i=U_i+(W_i(0)+rV_i)*w+rW_i*w^2,
    deg(U1,V1,W1)<=(7,5,4),
    deg(U0,V0,W0)<=(11,9,8).

Thus there are 7+19+31=57 free coefficients before any G or Jacobian conditions. Here subscripts label digits, not evaluation at zero.

To prove exhaustiveness, write E=sum_(j=0)^5 E_j*w^j. Descent first gives E5 in r^2*C[r] and E4 in r*C[r]. If c2=[r^2]E5, its weight -3 slice forces E3(0)=c2 and [r]E4=2c2. Polynomial division by A proceeds by

    (B1)_2=-E5/r,
    (B1)_1=-(E4-A2*(B1)_2)/r,
    (B1)_0=-(E3-A2*(B1)_1-A1*(B1)_2)/r.

The first two numerators are divisible by r as written. The last is divisible because (B1)_1(0)=-c2 and A2(0)=-1. Also (B1)_2 is divisible by r and (B1)_1(0)=[r](B1)_2=-c2; these are exactly descent for a quadratic-w digit. Therefore B1 descends, and B0=E-A*B1 descends and has w-degree at most 2. The stated total-degree bounds follow directly from these three divisions. No parameter is divided out, and all zero strata survive. This explains exactly the second independent digit that the m=2 mechanism lacks; it does not eliminate it.

Final default verification after adding the independent symbolic-tau deformation: **543 counted exact checks passed**, exit status 0. The checker writes no files, imports nothing from the repository, and uses no network or subprocesses.

The general-m binomial producer is also finite in closed form. For E=F-A^m as just parametrized,

    P_n=sum_(k=0)^floor(3n/4) binom(n/m,k)*[A^(n-mk)*E^k]_+.

Indeed deg_w(A^(n-mk)E^k)<=3n-4k, independently of m. The coefficient t_ell uses only k<=floor((3n+ell)/4), and only k>n/m can contribute a negative power. The multinomial formula in section 3 generalizes by replacing (U,K,rW) with (E_0,...,E_(3m-4)), setting e=mk-n and replacing 2v2+v1 by sum_a a*v_a. The inverse-cubic inner sum is unchanged. All zero digits remain in this formula. Individual rational quotients need not be assumed polynomial to derive it; the entire projected sum is polynomial by the proved root-projection lemma. For m=3,n=4 the finite formula is

    P4=A^4+(4/3)A E+(2/9)[E^2/A^2]_+-(4/81)[E^3/A^5]_+.

The m=3 independent power-series and full-Jacobian checks verify this same polynomial projection and its eight residual rows. No inference from these universal formulas to nonzero-scalar impossibility has been made.

P10 (before a final m=3 binomial comparison): for the two-digit test B1=r*w^2+w and E=A*B1+1, polynomial division predicts [E^2/A^2]_+=B1^2 and [E^3/A^5]_+=r. Hence P4 should equal A^4+(4/3)A^2B1+(4/3)A+(2/9)B1^2-(4/81)r. Its full determinant is not predicted to be a nonzero scalar multiple of w; an explicit failed row will be retained.

P10 outcome: the explicit m=3 binomial formula agrees with the independent recurrence. This two-digit test fails row 7, with J7=(8/27)r^2(21r^2+5), and at r=0 its determinant is (4/27)w^2(10w^3+24w-1). It is not a full Keller solution. The binomial formula and row-7 identity are included in the reproducer. The final full run passes **545 counted exact checks**, exit status 0.
