# The complete Laurent row system and an extreme-row control with a cusp

13 September 2026. **AUTHOR PROOF (Astra one-shot, lane L-C; 1396 exact
SymPy checks); independent audit pending.** Outcome: the suggested
top-row Euler mechanism fails at its first support inference; the complete
row system in the Laurent coordinates is derived and shown equivalent to
the w-rows, and a new all-listed-hypotheses control with a cusp isolates the
next unsupported implication. Durable content:

1. **Slice criterion and complete rows.** The controller slice criterion
   (P in A iff every slice S_h(X)=sum_a p_(a,2a+h) X^a with h>=1 is
   divisible by (X-c)^h) is proved with two support clarifications. With
   z=X-c and s=1/r, the coefficient of z^j in P is s^j F_j(1/s), and the
   determinant row in z^n is exactly -s^(n-1) J_n(1/s) where J_n is the old
   w-row; so the (s,X) Laurent rows are the w-rows. For j>p the polynomial
   part of the z^j coefficient vanishes and the surviving rows consist
   entirely of tails, so the row degree bounds do not justify treating the
   highest rows as tail-free, and the highest determinant equation only
   constrains leading Laurent coefficients, not an Euler identity for the
   complete polynomial parts frak_f, frak_g.
2. **Extreme-row control.** An exact pair with p=8, q=12, full polynomial
   descent, finite support, pure leading edges, rectangle bounds, literal
   depression, primitive boundary and full source fields, and a cusp with
   gcd(f',g')=r and L=1: for either root of 6 tau^2-5 tau+324=0 its
   (r,w)-Jacobian rows satisfy J_0=0, J_1=108 and the extreme equation
   J_5=0, but J_2(0)=36(9 tau-5)!=0; its first negative slice 36X(X-2)
   vanishes at X=0 but not at X=1. It satisfies every hypothesis of the
   stated extreme-row implication and fails the complete Keller identity.
3. **Controls re-checked.** The (32,48) control satisfies its three highest
   determinant equations while retaining the row-two defect, and its L=1
   depression does not preserve the literal descent ring (the multiplier
   is 1 only after a w-dependent translation); max's exact cusp pair fails
   descent while its finite approximants have the specified delayed
   defects.
4. **A restricted exclusion.** The complete determinant excludes max's
   common-scalar repair ansatz: descent forces H(-c)=0 while the
   determinant requires H H'=z, incompatible. Extending this needs control
   of the independent mixed polynomial terms and additional tails.
5. **Exact identities.** The Laurent-residue identity and the X=0 Jacobian
   identity are derived with their distinct scopes.

First unsupported implication: any inference from rows 0, 1 and the
extreme rows to L=0; the complete system with all mixed terms is needed.
JC2 remains OPEN.

Frozen lane files: candidate SHA256 `0681066a08663e868c126549a99472246c6bbd72a1e1f913c841f1bf99aae534`, checker SHA256 `ff588be19a2967752e5e878d07b83ed1214960de8aa90574bf86b2a71203270b` (copied
verbatim as `check_laurent_row_system.py`).

The lane text follows unchanged.

---

# Complete Laurent descent: bounded triple-root cusp lane

Started 2026-09-13 19:34 UTC. All work is confined to this directory. Repository is read-only; no delegation or web access.

## Working packet (initial; to be refined after source audit)

MODE: DISCOVER, followed by FALSIFY at the first proposed universal bridge.

TERMINAL CLAIM: Original unrestricted JC2 over C: every polynomial plane map with nonzero constant Jacobian has a polynomial two-sided inverse. OPEN. This lane concerns only the stated degree-minimal triple-root cubic chart.

ESTABLISHED (input scopes, pending direct identity checks): F,G in C[r,w], monic of r-degrees p,q; J_rw(F,G)=-kappa*w; full descent to A=C[x,xy,xy^2,xy^3-cy]; rectangle bounds; immersed boundary implies a strictly smaller counterexample. Local cusps and every finite prescribed descent jet have hostile controls.

FIRST GAP: Whether the COMPLETE finite Laurent row system, rectangle bounds, monicity and X=0 divisibility force the boundary pair to be immersed, or enable a genuine smaller polynomial Keller map.

FALSIFIER: A claimed consequence that also excludes a cuspidal control satisfying all hypotheses actually used. No finite-row or local calculation alone can exclude the known cusps.

FORBIDDEN INFERENCES: finite computation -> proof; finite determinant jets -> full determinant; formal/localized descent -> polynomial plane descent; omit zero strata; assume tails are absent in high X-c rows without proving their support; infer boundary immersion from a leading face alone.

CHECK: Derive the exact coordinate/slice dictionary and full X-c row equations; verify them by direct Jacobians on the specified controls; state each computable prediction before computing; test the proposed highest-row Euler mechanism and the boundary multiplier L.

## Predictions recorded before computation

P1. The controller slice criterion follows by grouping fixed h=b-2a and expanding at X=c. Substitution should yield J_(r,X)=-kappa*(X-c)/r^2 and J_(s,X)=kappa*(X-c), including the sign.

P2. With z=X-c and P=sum_j A_j(s)z^j, Q=sum_j B_j(s)z^j, the z^n determinant row is sum_(i+j=n+1) [j A_i'(s)B_j(s)-i A_i(s)B_j'(s)] = kappa*[n=1]. This is an exact system only when all supported rows are retained.

P3. The boundary first row should be F_1(r)=r*partial_X frak_f(r,c)+S_(-1)(c), with no division by r. Its relation to L must be checked on both controls without suppressing zero coefficients.

P4 (hypothesis under test, not asserted). Highest z rows might be tail-free and force an Euler identity on frak_f, frak_g that implies immersion. A supported tail occurring in those rows, or a cuspidal control satisfying precisely the selected equations, refutes this proposed inference.

## Source audit and exact dictionary

Read AGENTS.md, the live PLAN and relevant proof-graph nodes, docs/target.md, the immersed-source reduction, local cusp lemma, descent-versus-cusp note, two-ended dictionary/budget, gcd16 controls, obstruction catalog A/B, frontier-efficiency audit, source-Euler finite-reconstruction reader map, and the supplied max-cusp-additions.md. The global budget does not exclude cusps: missing finite-Q boundary terms cannot be discarded. The literal and depressed charts must be distinguished: in the (32,48) control the multiplier is 1-3r/4 in the literal descent chart and 1 only after r=u+3w/4. Applying the original descent test unchanged to that translated chart would be invalid. The general calculations below use the literal chart; sharper depressed bounds are invoked only if they hold there.

### PROVED HERE: the controller slice criterion, with two support clarifications

Write z=X-c and use a different letter D for gcd(f',g') to avoid confusing it with the numerical gcd(p,q). For an original polynomial H, group its terms as

    H = sum_h y^h S_h(X),  X=xy^2, h=b-2a.

After y=r/z, the h>0 term is r^h S_h(X)/z^h. In the equivalent substitution X=c+rw it has w-power -h times S_h(c+rw). Distinct h have distinct r-degree minus w-degree, so their poles cannot cancel. Thus chart polynomiality is exactly z^h | S_h(X) for every h>0. If deg_x H<=p, then S_h=0 for h>p and T_h=S_h/z^h has degree <=p-h. The h=0 term is S_0. For h=-k<0, original y-polynomiality is exactly

    S_(-k)(X) is divisible by X^ceil(k/2),  1<=k<=2p.

Consequently

    H = A(r,X)+sum_(k=1)^(2p) r^(-k) z^k S_(-k)(X),
    A(r,X)=S_0(X)+sum_(h=1)^p r^h T_h(X), deg_total A<=p.

Conversely every displayed term is an original polynomial: r^h T_h(X) is polynomial in x,y, and y^(-k)X^a=x^a y^(2a-k) when a>=ceil(k/2). The same terms are polynomial in r,w. More explicitly, an even negative slice is a product of x and X, and an odd negative slice is a product of x, xy and X; hence they belong to the displayed generator ring A itself. This proves both directions with all zero slices retained.

The pure highest-x coefficient strengthens the coarse controller bounds: A=r^p+terms of total degree <=p-1, and deg S_(-k)<=p-1. Indeed the coefficient of x^p is the sum over distinct y-powers 2p+h; only h=p survives. In particular k<=2(p-1). Without this strengthening, the coarse bound k<=2p is valid. The negative s-exponents have magnitude at most p; 2p bounds positive s-exponents (the pole at s=infinity), not the pole at s=0.

If the depressed positive-row r-degree bound holds in the SAME literal chart, then every nonconstant T_h satisfies h+deg T_h<=p-2, deg S_(-k)<=p-2, and k<=2(p-2); also deg S_0<=p-2 when S_0 is nonconstant. Constants in T_h, including the monic r^p boundary term, are retained. This follows weight by weight; it must not be transported through a w-dependent translation without transporting the descent ring too.

The birational coordinates are

    r=1/s, w=s z, y=1/(s z), x=s^2 X z^2.

Direct differential determinants give

    J_(r,X)(x,y)=-z/r^2,
    J_(s,X)(x,y)=z,
    J_(s,z)(r,w)=-1/s.

Thus the supplied Jacobian signs are correct: J_(s,X)(P,Q)=kappa*z. These are rational-coordinate identities, not polynomial automorphisms or degree reductions.

### PROVED HERE: complete z rows and their exact old-row equivalence

Write

    a_j(r)=[z^j]A(r,c+z),
    sigma_(k,l)=[z^l]S_(-k)(c+z),
    P=sum_(j>=0) A_j(s) z^j,
    A_j(s)=a_j(1/s)+sum_(1<=k<=min(j,2p)) s^k sigma_(k,j-k).

Missing indices are zero; no nonzero coefficient is assumed. The polynomial part obeys deg a_j<=p-j. A tail in the k-th slice occupies z-degrees k through k+deg S_(-k), with possible zero coefficients throughout. The global bound is deg_z P<=3p (or the sharper bounds just proved).

For Q use B_j and q. The COMPLETE determinant equations are

    R_n(s):=sum_(i+j=n+1) (j A_i'(s)B_j(s)-i A_i(s)B_j'(s))
           =kappa*[n=1],
    0<=n<=deg_z P+deg_z Q-1.

Every equality is an equality of Laurent polynomials in s, including all Laurent coefficients. Equivalently, if A_i=sum_e a_(i,e)s^e and B_j=sum_f b_(j,f)s^f, then

    sum_(i+j=n+1,e+f=m+1) (j e-i f)a_(i,e)b_(j,f)
       =kappa*[n=1 and m=0].

Most importantly, A_j(s)=s^j F_j(1/s), and

    R_n(s)=-s^(n-1) [w^n]J_(r,w)(F,G)|_(r=1/s).

The cancellation of the two i*j terms proves this directly. The z-row equations are exactly the w-row equations, not extra conditions.

### First failed inference of the suggested top-row mechanism

REFUTED: "the highest z=X-c rows are tail-free." For j>p it is the polynomial part a_j that is zero. Any nonzero such row consists ENTIRELY of tails. The single permitted monomial x^a has slice S_(-2a)=X^a and Laurent expression s^(2a)z^(2a)(c+z)^a, whose highest z row is s^(2a)z^(3a). Adding it to r^p with 1<=a<=p-2 preserves the literal monic and depressed chart bounds. Thus all structural hypotheses used to remove these tails permit them explicitly. Neither the full determinant nor a no-cusp theorem has been contradicted.

## Predictions for the next independent symbolic checks

P5. P=r^8+x^6 and Q=r^12+x^9, written in the literal original ring, should retain the full rectangle, monicity, depressed positive-row bounds and numerical gcd 4, while their highest z rows are s^12 z^18 and s^18 z^27. Their highest determinant row should vanish because 27*12-18*18=0. Their full Jacobian is not predicted to be Keller. This is an all-structural-hypothesis control for the claimed absence of high-row tails, not a counterexample to JC2.

P6. In the supplied (32,48) near-Keller control, the z degrees should be 6 and 9, with highest coefficients s^4 and -s^6. The top determinant rows n=12,13,14 should vanish, since the common H-power contribution cancels and corrections have z degree at most three. Nevertheless the cusp and the row-two defect should survive. This tests the inference from the extreme high equations, full descent, the faces and the low cusp congruence to immersion.

P7. For max's control, put phi_N(z)=1+(-1)^N*z^(N+1)/c^(N+1) and H_N(z)=z*phi_N(z). Then

    P_N=f(1/s)+alpha*s*H_N(z),
    Q_N=g(1/s)+alpha*(q/p)*H_N(z),
    J_(s,X)(P_N,Q_N)=kappa*H_N H_N'.

The tail S_(-1)=alpha*phi_N(X-c) vanishes at X=0 but equals alpha at X=c. The exact control has phi=1, giving the required determinant but failing that X=0 test. These formulas should agree with the supplied complete determinant defect under the coordinate change.

P8. The boundary multiplier is determined without excluding a zero component by

    F_1=r*A_X(r,c)+S_(-1)(c),
    G_1=r*B_X(r,c)+T_(-1)(c),
    L=a(r)F_1+b(r)G_1,  aU+bV=1.

Divisibility of S_(-1) by X does not force its value at X=c to vanish because c!=0. In the near-Keller control its value should be U(0)=-36, and the Q value V(0)=-162. In max's control it should be alpha, with L=alpha/p.

## Repair of the top-row idea: the information actually supplied

The extreme z equation for M=deg_z P and N=deg_z Q, with actual nonzero leading Laurent coefficients C(s),D(s), is

    N C'(s)D(s)-M C(s)D'(s)=kappa*[M+N=2].

When M,N>0 and M+N>2, the right side is zero and C^N/D^M is a nonzero constant. This follows in C(s) and constrains the extreme coefficients only. It supplies no Euler identity for the COMPLETE polynomial parts A(r,X),B(r,X). The case M=N=1 is retained: its extreme row is the FORCED row kappa, as in max's exact chart control. If M or N is zero, retain the full row equation without introducing that ratio. If a candidate leading coefficient vanishes, M or N decreases and the corresponding stratum is reconsidered without saturation.

The leading r equation is equally limited. For monic chart polynomials write a(w)=[r^(p-1)]F and b(w)=[r^(q-1)]G. Then

    [r^(p+q-2)]J = p*b'(w)-q*a'(w).

Its vanishing gives simultaneous depression (b-(q/p)a is constant). It does not yield a relation among all lower r rows or force L=0 at a cusp.

### P9: predictions for exact global coupling identities

A Laurent-residue consequence of the FULL determinant should be

    sum_(k>=1) k*(X-c)^k
      (S_(-k)(X)*B_k(X)-A_k(X)*T_(-k)(X)) = 0,       (RES)

where A_k=[r^k]A and B_k=[r^k]B. The derivative of the displayed polynomial is exactly the s^(-1) Jacobian coefficient; the integration constant is zero at X=c. This couples the polynomial parts and tails but is only one necessary consequence. Max's finite controls are predicted to satisfy it despite their later determinant defect.

At X=0, only k=1,2 tails can contribute to one X derivative. Put

    a(r)=A(r,0), b(r)=B(r,0),
    u_P=S_(-1)'(0), v_P=S_(-2)'(0),
    u_Q=T_(-1)'(0), v_Q=T_(-2)'(0).

The exact axis consequence should be

    a'(r)*(r^2*B_X(r,0)-c*r*u_Q+c^2*v_Q)
     -b'(r)*(r^2*A_X(r,0)-c*r*u_P+c^2*v_P)=kappa*c.   (AXIS)

This forces gcd(a',b')=1, but a,b are the original x=0 restrictions under r=-cy, NOT the boundary pair A(r,c),B(r,c). The formula should match direct original differentiation on both controls; neither control is predicted to satisfy its target constant. The failure must remain visible rather than be attributed to its boundary cusp.

### P10: a control with literal depression and noncoprime degrees

The supplied near-Keller control requires a translation to get L=1, so it cannot by itself be advertised as satisfying literal descent AND literal depressed bounds. To test the same leading-row bridge without that mismatch, construct a bounded auxiliary control as follows. This is an explicit test, not a search for a Keller pair.

Keep h=r^4-3r^2+3, f=h^2, g=h^3+r^3, D=r, U=f'/r and V=g'/r. Set kappa=-108 and

    M=(U'V-UV'-108)/(2r).

Choose the polynomial C0 of degree <deg U satisfying C0*V=M mod U, put D0=(C0*V-M)/U, and retain the ENTIRE free constant tau by C=C0+tau*U, D2=D0+tau*V. Using the literal lifts T1,T2 in the supplied control, define

    P_tau=f(R)+T1(U)+T2(C-U(0)*r),
    Q_tau=g(R)+T1(V)+T2(D2-V(0)*r), R=xy^3-y.

Prediction: these are original polynomials with p=8,q=12, numerical gcd 4, pure leading edges, full rectangles, literal depressed positive-row bounds, first-row multiplier L=1, and determinant rows 0 and 1 exactly 0 and 108. Their w and z degrees are at most three. Their top determinant equation (row 5) is a nonconstant quadratic in tau, so it has a complex root; its roots are to be retained rather than generically saturated away. At least one such root should leave row 2 nonzero. That gives an all-hypothesis hostile control for the implication

    full descent + rectangle/monicity + literal depression + noncoprime
    degrees + cusp row-one congruence + extreme top determinant row => L=0.

It will NOT satisfy all determinant rows, and will NOT be represented as a counterexample to the full immersion target. No claim about the extra GGV faces is made for this new control.

## Confirmed P6--P8 and the scope of the controls

The independent oracle reconstructed the supplied near-Keller pair from its ORIGINAL polynomials. Its z degrees are (6,9), with extreme coefficients (s^4,-s^6). Determinant rows 12,13,14 vanish and row 11 is nonzero. Rows 0,1 are the required 0,108. Row 2 has value -1683/8 at r=0. Both literal Newton faces and both primitive field identities were checked. Its exact first negative slices are

    S_(-1)(X)=-18 X(3X-1),
    T_(-1)(X)=-(9/32) X(1723X-1147).

They vanish at X=0 but have values -36 and -162 at X=1. Hence global slice divisibility does not kill the first-row values. The literal multiplier is 1-3r/4. Translating r=u+3w/4 gives L=1 but, as independently checked by original substitution, the translated first component fails the old literal descent test. No claim combines those incompatible chart hypotheses.

For max's family, all predictions P7 hold for the symbolic formula and the checked instances N=0,...,4 with a divisor having a zero at r=0 of multiplicity 1, 2 or 3 and double zeros at r=+/-1. Every cusp multiplicity is retained. A determinant-one target interchange checks the opposite vanishing first-row component. The exact chart completion fails descent by the explicit alpha/y pole; the finite controls satisfy full descent and fail the determinant in precisely the displayed later row. These finite checks replay the universal algebraic identities; they do not prove a general cusp theorem.

## PROVED HERE: exact residual-degree control for the repaired extreme-row bridge

The P10 construction simplifies. Use c=1, R=xy^3-y, h=r^4-3r^2+3,

    f=h^2, g=h^3+r^3,
    U=f'/r=8r^6-36r^4+60r^2-36,
    V=g'/r=12r^10-90r^8+288r^6-486r^4+432r^2+3r-162.

Let tau be EITHER root of

    6 tau^2-5 tau+324=0.

Both roots are allowed: (5 +/- i*sqrt(7751))/12. Define

    C=20r^4-54r^2+30+tau*U,
    D2=9(r^2-1)(6r^2-11)h+tau*V,
    A3=(30-36tau)r+36r^2,
    B3=(297-162tau)r+(162+3tau)r^2,
    F=f+U*w+C*w^2+A3*w^3,
    G=g+V*w+D2*w^2+B3*w^3.                         (CONTROL)

Their exact original polynomials are given without any denominators by

    P=f(R)+T1(U)+T2(C+36r),
    Q=g(R)+T1(V)+T2(D2+162r),

where, for a polynomial a(r) with a0=a(0), a1=a'(0),

    T1(a)=(xy^2-1)*(a(R)-a0)/R+a0*xy,
    T2(a)=(xy^2-1)^2*(a(R)-a0-a1*R)/R^2+(a0+a1*R)*x.

The quotients are polynomials by Taylor divisibility. These formulas are the literal lifts; no w-dependent chart translation is used.

The pair has p=8,q=12, ordinary degrees (32,48), numerical gcd(p,q)=4, p not dividing q, pure highest-x coefficients y^24 and y^36, and the full rectangles. Its positive w-row r-degrees are at most 6 and 10, so the depression bound holds in the original descent chart. The boundary has derivative gcd r and first-row multiplier L=1. The local cusp congruence holds as a POLYNOMIAL identity, not only at the root.

Direct multiplication gives

    [w^0]J=0, [w^1]J=108,
    [w^5]J=54r^2*(6tau^2-5tau+324)=0,
    [w^2]J|_(r=0)=36*(9tau-5) != 0.                 (DEFECT)

The last nonvanishing holds for BOTH roots: substituting tau=5/9 into the quadratic gives 8723/27 != 0. Only its nonzero value is used. Thus the countercontrol has a cusp despite complete descent, finite support, monicity, rectangle and literal depressed bounds, the noncoprime degree conditions, the entire row-one congruence, and the extreme top determinant equation. These are ALL the hypotheses of the repaired intermediate implication being falsified. The ALL-row Keller identity is not among its satisfied hypotheses; the failed row is explicit.

It follows that propagating the extreme leading-coefficient relation into an identity of the COMPLETE polynomial parts that forces immersion is unsupported. The control refutes that propagation from the stated reduced premises. It is not a counterexample to the complete remaining immersion problem.

## A complete but restricted scalar-repair exclusion

PROVED HERE only for the common scalar-repair ansatz underlying max's family. Let f'=pD, g'=qrD, alpha!=0, kappa=alpha^2 q/p, and let phi(z) be any polynomial with phi(0)=1. Put

    H(z)=z phi(z),
    P=f(1/s)+alpha*s*H(z),
    Q=g(1/s)+alpha*(q/p)*H(z).

Full descent of P requires phi(-c)=0. Direct differentiation gives J_(s,X)=kappa H H'. If this were kappa z, then (H^2-z^2)'=0; since H(0)=0, H^2=z^2, and the domain C[z] gives H=+/-z. Normalization phi(0)=1 leaves H=z, contradicting phi(-c)=0. Equivalently the highest nonzero z coefficient rules out every nonconstant phi. This is an exact finite-support argument, not an induction on a fixed number of low rows.

There is an even more direct X=0 certificate for this ansatz: H(-c)=0 makes J_(s,X)|_(X=0)=0, whereas the target is -kappa*c!=0. Thus each finite max approximant has an entire original critical line x=0. The exact chart completion has the required determinant but fails the polynomial slice condition. This test does not exclude the general cusp problem: general polynomial parts depend on X and general tails have several independent s powers. Omitting those terms would be the first unsupported step in extending this restricted exclusion.

## Final global-coupling proof and surviving first gap

The two P9 identities are PROVED HERE as exact algebraic consequences, with independent differentiation checks. For RES, write P=sum_i p_i(X)s^i and Q=sum_j q_j(X)s^j. The coefficient of s^(-1) in the determinant is

    sum_i i*(p_i*q_(-i))' = (sum_i i*p_i*q_(-i))'.

Pairing positive and negative indices gives precisely the displayed RES polynomial. Every summand vanishes at X=c, so a zero derivative gives RES=0 with no unproved integration constant. This proof retains every slice and needs no special cusp stratum.

For AXIS, S_(-k)(0)=0 makes P_r(r,0)=A_r(r,0). In one X derivative, only k=1,2 survive, because X^ceil(k/2) divides S_(-k). Substitution in r^2 J_(r,X) gives exactly AXIS; moreover its left side equals

    -J_(s,X)(P,Q)|_(s=1/r,X=0) = c*J_(x,y)(P,Q)|_(x=0,y=-r/c).

The latter is a polynomial identity in r and hence also holds at r=0. No local inverse or extension of regularity is inferred. The proof explains why immersion of A(r,0),B(r,0) is only the original x=0-line condition, not immersion of A(r,c),B(r,c).

The controls' failed full hypotheses are now explicit at these global tests too. Max's finite family has RES=0 but AXIS=0 instead of kappa*c. The supplied near-Keller pair has a nonzero RES polynomial and AXIS(0)=-257445/16 instead of -108. The new literal depressed control has

    AXIS(0)=-972*(6tau+5),
    RES=36X(X-1)^3*(648X tau^2-1476X tau+870X
                   -648tau^2+1471tau-708).

Thus it is NOT asserted to satisfy these further consequences of the complete determinant. The exact first failure of the desired determinant is still row two, as (DEFECT) proves. No control satisfying fewer equations has been promoted to a full Keller counterexample.

The new control also has both primitive field identities. The boundary field is unchanged from the supplied pair, C(f,g)=C(r). Put lambda=(54+tau)/12. Modulo the defining quadratic in tau, G-lambda F has w-degree two: the cubic coefficient vanishes, and its quadratic coefficient has leading r^10 term 12tau, nonzero at both roots. F has w-degree three. Over C(r), the extension degree [C(r,w):C(r,F,G)] divides both 3 and 2, so it is one. This is a function-field statement only; it supplies no polynomial inverse or Keller reduction.

MODE / RESULT: FALSIFY, with a checked exact countercontrol and a bounded scalar-repair exclusion. The proposed support-based removal of highest-row tails is false. After retaining them, the extreme-row relation and X=0 divisibility still do not force L=0; (CONTROL) satisfies every one of those stated premises in the literal depressed noncoprime chart.

FIRST UNSUPPORTED INFERENCE: propagating constraints on the actual extreme Laurent coefficients to a homogeneous/Euler identity of the complete polynomial parts that forces boundary immersion. Neither the corrected support bounds nor the extreme equation justify that propagation. Removing the independent mixed polynomial coefficients or higher negative slices to apply the scalar-repair exclusion would be the same unsupported truncation in a different form.

OPEN FULL OBLIGATION: prove that the entire degree-dependent row system, with all slice divisibilities, all X=0 identities and all rectangle/leading constraints, excludes every nonconstant gcd(f',g'), or construct a genuinely smaller polynomial Keller pair. This lane supplies no proof of that implication and no smaller Keller counterexample. It does not assert that (CONTROL), max's finite controls, or the near-Keller pair meets the ALL-row premise.

SURVIVING CONDITIONAL SUFFIX: if immersion is subsequently produced under the actual source hypotheses, the supplied audited cyclic reduction gives a smaller polynomial Keller counterexample with strict degree loss and noninvertibility. That premise remains missing here. No unrestricted JC2 claim is promoted.

Verification is by the standalone check_candidate.py under Python 3 / SymPy 1.14. It uses no repository imports or writes, no network, no subprocesses and no models. The proofs above are single-run algebraic derivations and exact counterexample identities; there has been no independent human or model review. Finite checks are not a universal immersion proof. No fixed source-Euler Taylor cutoff has been substituted for a Jacobian-row cutoff.

## Final verification and read-only source freeze

Final complete execution: `python3 -B check_candidate.py`, SymPy 1.14.0, exit status 0, **1396 exact checks passed**. The comparisons use direct differentiation of original polynomials, independent chart substitutions, complete Laurent coefficient rows, literal slice divisibility and exact polynomial gcds. Every displayed exceptional control and both roots of the new quadratic are retained. A checker-side extra r^2 factor in the first AXIS comparison was caught by the original-coordinate oracle and corrected before this successful run; the written AXIS formula was unchanged.

Read-only repository branch: chris. Base commit at the source freeze: `e30a368e29617f057ea3329891cffb5f581e3088`. SHA256 of the tracked source-path worktree patch against that base: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (0 bytes). No state-changing git command was run. Sources were frozen by content hashes, not by editing or committing the repository.

Source-file SHA256 manifest:

    1eb93951851efcf5169cd90e67a2bd777fbb6148c8ca15936526782f439b289c  AGENTS.md
    93819464a6bbf9d907792e7f422f82ec56aee58ca887516c158d81e8294ffd15  PLAN.md
    046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab  docs/target.md
    4a79864b62f5328d73f84d4121210bd91c6e1ca20a7c9a90cb98c3b9ff47878f  docs/proof-graph.yaml
    8e5124a2c79619860190ce033e1a8f4e62c4b7bec4b53a19e879cbdbc60d38fa  research/general-pq-carry-20260911/immersed-source-cyclic-keller-reduction.md
    647f54a9eb34d0f66b52764a7dd9404596a729f04fabf47bff9ae1597d0f5779  research/general-pq-carry-20260911/local-boundary-cusp-lemma.md
    310233dbf99b4a68cab02791ce42261c53dc4e1de80b352f1c3993d33d75ff0f  research/general-pq-carry-20260911/descent-versus-boundary-cusp.md
    9ae5c0d216668f60c87ce32f725043c334a320588d9f043811afbb996e4fa803  research/general-pq-carry-20260911/two-ended-dictionary-and-global-budget.md
    ecdd1cb0643f5dc38861c81b8f9f5b1d7986ccd5d99818d9fb2c1b4fd8f04edf  research/general-pq-carry-20260911/gcd16-corner-normalization-and-controls.md
    936aee6b83b115fddcb62b44bafdec3fe31cdf1cafb0b9406e83582fda76d969  research/general-pq-carry-20260911/obstruction-catalog-20260913.md
    b78f6ea56c56d084592ef8509951d9f7a60c333cdcf81107bb7a45a5328a65cc  research/general-pq-carry-20260911/frontier-efficiency-audit-20260912.md
    b6579fa72e934afa0917bb8a9a13604ee566aeb59390dd2369a22964e6e8d335  research/general-pq-carry-20260911/source-euler-finite-reconstruction-20260913.md
    20610fe5922704549b36bf3e31138773c3b465e97caa14b5c26630e62b47c45d  supplied max-cusp-additions.md

Only candidate.md, check_candidate.py and report.md were created or modified by this lane, all in the permitted scratch directory. The supplied max-cusp-additions.md was read only. No agent, other model, web service or protected host was used.
