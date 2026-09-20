# B0 — All-order target transitions and the first transverse observable

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **NOVELTY-UNRESOLVED**. No CAS, gate, Lean or independent review receipt is claimed. This note proves universal necessary structure, not JC2, and does not turn an initial-algebra statement into actual one-seed membership.

Source dependencies were read at `f18ef30dd71a1b213d1c99669025e546682a2992` and `9d8922f51444cbec57d43263654a24e8b815a77f`. Subsequent live comparisons through `9bb084063710bc6f58dba2f2850232ec18a80c4b` did not change the original RNS reduction or the named RNS packages. The first lane theorem was committed at `0512d1c527afb6867ce14c49f4729d94982ebcd4` and verified remotely. This note's central proofs do not depend on its Euler-rigidity theorem.

## Research contract

**CLAIM.** Every actual target polynomial observable has positive-weight initial exponents in an explicitly quantified nonnegative angular lattice. The statement is stable under complete target-generated brackets, even after leading cross-brackets cancel. Moreover a transverse observable exists within a finite parameter-dependent target degree, and an observable of minimal such degree has one explicit transverse northeast corner simultaneously for all positive weights.

**SOURCE.** An actual original polynomial RNS pair, with all literal closed rectangles, positive unequal u,v, and the complete identity J(P,Q)=1. No one-seed hypothesis, angular period, generic coefficient, face-root simplicity, or primitivity of H is imposed. The degree-sum-minimal source-orbit reduction is consumed only when applying this to a hypothetical minimal counterexample.

**FIRST OPEN IMPLICATION.** The new transverse observable has polynomial nonunit Jacobian cofactors. It is not yet a coordinate, and its existence does not contradict the original support. A further source theorem must exclude those cofactors/rectangles or produce an actual polynomial complement and strict degree decrease.

**CONSUMER.** The theorem tests every target-generated transition, not merely bounded passports: an exposed forbidden angular exponent disproves that transition for an actual Keller pair. It also supplies a parameter-uniform, finite-dimensional producer for a genuinely target-generated transverse object, removing the need to infer that producer from a one-seed formal chart.

**CONTROLS.** Raw remainders, approximate roots and newly inserted native seeds need not belong to the target algebra. The reviewed aperiodic and two-seed controls are non-Keller. The rational unit-Jacobian control from note 01 is not a polynomial pair. No such control is misclassified as a counterexample.

## 1. Definitions and the exact target action

Use the original coordinates and write

    H=x^u y^v=M^d, d=gcd(u,v), p=u/d, q=v/d, M=x^p y^q,
    P=H^r+U, Q=beta H^s+V, J(P,Q)=1,
    u,v>0, u!=v, 1<r<s, gcd(r,s)=1, beta!=0.

Here p,q are positive coprime unequal integers. Write (Z,T) for independent target variables, to avoid confusing them with the source remainders U,V. Set

    ev(F)=F(P,Q),  A=ev(C[Z,T]) subset C[x,y].

The map ev is injective. An elementary proof is to choose a nonzero kernel polynomial F of minimal ordinary total degree. The chain rule gives an invertible source Jacobian matrix multiplying (ev(F_Z),ev(F_T)), so both vanish. Minimality makes both derivatives zero; characteristic zero then makes F a constant, which cannot vanish under evaluation.

The full Keller identity gives

    J(P,ev(F))=ev(F_T),
    J(ev(F),Q)=ev(F_Z),
    J(ev(F),ev(G))=ev(F_Z G_T-F_T G_Z).                       (1)

These are complete polynomial identities, not leading-row approximations.

For a source exponent (i,j), define the rational angular level

    n(i,j)=(p j-q i)/(p-q).                                  (2)

If this number is an integer, then there is a unique integer m with

    (i,j)=m(p,q)+n(i,j)(1,1).

Indeed p(j-n)=q(i-n), and gcd(p,q)=1. Denote by Gamma the set of nonnegative source exponents with integral n>=0. Its monomial algebra is

    C[Gamma]=C[M,M^(-1),xy] intersect C[x,y].                 (3)

Negative m are permitted exactly when both literal source exponents remain nonnegative. Nonprimitive H is handled by M, never by pretending ker J(H,-)=C[H].

For every positive real weight w=(a,b), the literal RNS rectangles give

    in_w P=M^(rd), in_w Q=beta M^(sd).

Call an initial form central if it is a nonzero scalar times a power of M, including a constant. This terminology concerns the selected initial form, not the entire polynomial.

## 2. The all-order angular transition theorem

**Theorem 2.** Let F be a nonzero polynomial in C[Z,T]. For every positive real weight w, every monomial x^i y^j in in_w(ev(F)) has

    n(i,j) in Z,   0 <= n(i,j) <= min(deg_Z F,deg_T F).       (4)

In particular every positive-weight initial form of the actual target algebra belongs to C[Gamma]. Neither A subset C[Gamma] nor A subset C[M,M^(-1),S] for a single native seed S is asserted.

**Proof.** First establish the upper bound deg_T F by induction on that degree. At degree zero ev(F) is a polynomial in P, with central initial monomial.

For the induction step put L=in_w(ev(F)). If J(M^(rd),L)=0, the elementary monomial-kernel calculation implies L is central, and (4) follows. Otherwise the leading part of the first identity (1) is exactly

    in_w(ev(F_T))=J(M^(rd),L).                               (5)

For an individual monomial,

    J(M^(rd),x^i y^j)
      =rd(p j-q i) x^(i+rd p-1)y^(j+rd q-1).                (6)

Distinct monomials on the left produce distinct exponents on the right. A noncentral source monomial is not killed. Its output angular level is n(i,j)-1. By induction, every such output level is an integer between 0 and deg_T F-1. Thus every noncentral monomial in L has integral level between 1 and deg_T F. Monomials killed by (6) have level zero. This proves the first bound, including tied leading rows and kernel terms.

The second identity (1), applied by induction on deg_Z F with leading Q=beta M^(sd), proves the same assertion with deg_Z F in place of deg_T F. The sign of the coefficient changes but the shift in angular level is again minus one. This proves (4). QED.

### Exact repeated derivative while the leading row is transverse

Suppose in_w(ev(F))=c_0 M^m(xy)^n is a single monomial with n>=1. For 0<=j<=n,

    in_w(ev(partial_T^j F))
      =c_0 [rd(p-q)]^j n(n-1)...(n-j+1)
           M^(m+j rd)(xy)^(n-j).                            (7)

At j=0 the empty product is one. Formula (7) follows by repeatedly applying (5)-(6); until the nth derivative its displayed coefficient cannot vanish in characteristic zero. At j=n the displayed leading row is central. A further derivative can expose a lower source row, so (7) does NOT assert that ev(partial_T^(n+1) F)=0. The actual derivative depth is bounded by deg_T F, not by one leading angular level alone.

Thus angular level is a strictly decreasing nonnegative integer along the displayed noncentral derivative segment. It is not claimed to decrease under arbitrary insertion of a new generator or under every bracket.

## 3. Accumulated cross-brackets: what is actually controlled

For two monomials with angular levels n_1,n_2, a nonzero Jacobian has angular level

    n_1+n_2-1.                                              (8)

If both levels are zero, the monomials are powers of M and their bracket is zero. Hence C[Gamma] is Poisson-closed. This is only a leading-algebra observation.

The stronger source-faithful fact is (1): any finite expression built from genuine target observables by polynomial combinations and Jacobians is itself ev(K) for an explicitly generated polynomial K(Z,T). Theorem 2 applies afresh to its ACTUAL leading form. It therefore survives cancellation of the leading cross-brackets, multiple later transverse seeds, and arbitrarily many tied rows. No intermediate bracket defect is reset to one.

For implementation, keep the target expression K alongside each source polynomial. Addition and multiplication update K literally, and a bracket updates K to K_Z L_T-K_T L_Z. This is an exact provenance adapter. A raw source seed without such an expression is outside this theorem; it cannot be inserted by division by H or saturation.

The exact rejection consumer is:

    a claimed ev(K) has an exposed positive-weight source monomial
    whose angular level is negative, nonintegral, or greater than
    min(deg_Z K,deg_T K)
      => the claim cannot hold for an actual polynomial RNS Keller pair.

It is not a claim that some forbidden monomial must occur universally.

## 4. A first transverse target observable exists

**Theorem 3.** There is F in C[Z,T] with ordinary target total degree

    deg F <= 2 s d-2                                       (9)

such that in_w(ev(F)) is noncentral for at least one positive weight. Let n_* be the least target total degree for which such an F exists. Every F of degree n_* exhibiting a noncentral positive-weight initial has, for some integer t>=0 and gamma!=0,

    G=ev(F)=gamma xy M^t+G_lower,
    supp(G_lower) subset [tp+1] x [tq+1] minus {(tp+1,tq+1)}, (10)

where the bracketed intervals in (10) mean [0,tp+1] and [0,tq+1]. The same transverse monomial is initial for EVERY positive weight. Both F_Z and F_T are nonzero and their evaluations have the exact central northeast corners

    in_w(ev(F_T))=gamma rd(p-q) M^(rd+t),
    in_w(ev(F_Z))=-gamma beta sd(p-q) M^(sd+t).              (11)

Their entire literal supports lie in the rectangles dominated by those corners.

**Proof of existence and the bound.** Let E_N=ev(C[Z,T]_{<=N}). Injectivity gives

    dim E_N=(N+1)(N+2)/2.

Every element has source ordinary degree at most

    N deg Q=N s d(p+q).

If every nonzero element of E_N had a central ordinary initial, the associated source-degree filtration would have at most one dimension in each degree k(p+q), for 0<=k<=Nsd, and zero in other degrees. Hence

    dim E_N <= Nsd+1.

For N=2sd-2, the difference between the preceding dimension formula and this upper bound is

    N(N+3-2sd)/2 = N/2 > 0.

This is a contradiction. Therefore an ordinary-weight transverse initial exists within (9). In particular n_* is a well-defined positive integer. This argument is finite-dimensional linear algebra in the original polynomial ring, not a generic rank assumption.

**Proof of the normal form.** Fix F of minimal degree n_*. Every nonzero first target derivative of F has smaller total degree, so its evaluation has a central initial for every positive weight.

At a weight where L=in_w(G) is noncentral, the leading equation (5) has a nonzero central monomial on its right. Formula (6) implies that exactly one noncentral monomial occurs in L, of the form gamma xy M^t, t integer. Any other monomial in L would be in C[M]. But if a power M^j had the same positive weight as xy M^t, then

    j-t=(a+b)/(ap+bq),

strictly between 0 and 1 because p,q are positive unequal. This is impossible. Thus L is the displayed single transverse monomial. Its two source exponents are nonnegative; since at least one of p,q is at least two, t cannot be negative.

The same argument works at EVERY positive weight where L is noncentral; where it is central it is already a single monomial. A finite-support polynomial whose initial is a single monomial at every positive weight has one and the same maximizer throughout that cone: two different maximizers would force a tie on a connecting segment. Taking weights near either coordinate axis then shows that this monomial dominates the entire support coordinatewise. Since G is transverse for at least one weight, its corner everywhere is gamma xy M^t. This proves (10).

Finally apply (1) directly to this corner. The coefficients are nonzero, giving (11) for every positive weight. The same near-axis argument gives the full rectangles for the derivative evaluations. QED.

## 5. This is a producer, not a fictitious coordinate descent

Theorem 3 produces a **genuine target polynomial F**, not merely a formal or saturated native root. For fixed parameters and actual coefficients it can be obtained by finite linear elimination among the evaluated monomials P^i Q^j with i+j<=2sd-2. A pivot with a noncentral ordinary initial must occur by the dimension proof. To obtain the globally minimal n_* used for (10), inspect all positive-weight initial spaces at successively increasing target degrees; each space has finite support, so its positive Newton fan is finite. No such execution is claimed here.

This parameter-dependent bound is not a uniform fixed truncation of the native recurrence. It neither contradicts the arbitrary-depth prefix controls nor asserts that bounded passports cover arbitrary u,v,r,s.

The exact Jacobian of (P,G) is ev(F_T), whose corner is specified in (11), NOT the constant one. The Jacobian of (G,Q) is ev(F_Z), also generally nonconstant. Producing G therefore does not itself lower a Keller pair. In particular neither (P,G) nor (G,Q) may replace (P,Q) in a minimality argument.

An actual coordinate descent requires a polynomial companion K(Z,T) with J_target(F,K) in C*, an explicit inverse target change, and a proved decrease of the original source degree measure. None is supplied by (9)-(11). Alternatively, a contradiction theorem may consume the literal rectangles and the exact cofactor identities without claiming a coordinate operation.

The first remaining implication is now concrete:

    the minimal transverse G and the two central cofactor observables
    in (10)-(11), together with the complete original equations,
      => an impossible native coefficient or a lawful smaller Keller pair.

This remains OPEN. Note 01 independently excludes the special first-cancellation equality branch; it does not exclude the general G of Theorem 3.

## 6. Mandatory controls and finite Luna obligations

The entire argument uses original polynomial coordinates; no signed/toric chart is substituted and no pole is discarded. Axis terms are included in every closed rectangle. All positive weights, including tie weights, are quantified. Nonprimitive centers use M and retain every permitted k or t. No squarefree-face, period, maximal-span, or rank-genericity guard is hidden.

- **Two seeds:** The reviewed full rectangular non-Keller example has later source seed x. It does not refute Theorem 2: it lacks J=1, and the raw seed has no supplied target expression. Even for a genuine Keller pair, the theorem does not forbid multiple target-generated transverse seeds.
- **Aperiodic prefixes:** Full support lattice Z^2 is compatible with the theorem, which constrains exposed initial forms of target observables, not every monomial of P or Q. The control's nonconstant Jacobian changes (1) by an extra Jacobian factor.
- **Rational unit Jacobian:** Polynomiality is needed for finite nonnegative source supports, the native rectangles, and the finite-dimensional source-degree bound. Rational Keller examples are not in the quantified input.
- **Initial algebra versus actual algebra:** C[Gamma] may be used to test initial exponents only. It supplies no one-seed source adapter and no saturation/division operation. The reviewed initial-algebra non-finite-generation control is not bypassed by a claim of finite SAGBI termination.
- **Minimality:** n_* is newly defined target-expression degree minimality for one fixed pair. It is not identified with ordinary degree-sum orbit minimality, degree-gcd minimality, or any literature minimal-pair notion.

Finite fresh Luna obligations:

1. Check the evaluation-injectivity proof and all three identities (1), including bracket orientation.
2. Prove the angular shift (6) and integrality of m; audit the induction when a leading row contains both kernel and nonkernel monomials.
3. Verify (7), including its explicit stop at the central leading row; check (8) without assuming that leading cross-brackets are nonzero.
4. Audit the filtration dimension argument, the exact N=2sd-2 arithmetic, and the all-positive-weight minimality argument leading to (10)-(11).
5. Check all native rectangles without dropping axis terms or zero-coefficient strata. In particular check that t<0 cannot have two nonnegative source exponents for positive unequal p,q.
6. Replay the named two-seed, aperiodic and rational controls at their actual scopes. Do not report their failure of J=1 as a new counterexample exclusion.

No shared dashboard is modified. Proposed integration, exact dependency scopes, prior-art comparison and the execution record belong in the lane integration note.
