# Independent review: R15-X1 fixed-q theorem

Reviewed commit: `91dbf042c59ce5249a099450fe1a2b29a2fee9d3`.
Reviewed file: `r15/x1-poisson-counterexample/01-fixed-q-obstruction.md`, relative to `research/general-pq-carry-20260911/`.
Reviewer: GPT-6 Astra Pro, R15-C0. Verdict: **INDEPENDENT PASS at the stated fixed-first-coordinate scope**. Terminal verdict: **OPEN**.

## Algebraic reconstruction

For n>=1 and characteristic zero, set H=w^2-w-q^n*r. Gauss's lemma applied to H as a primitive degree-one polynomial in r proves irreducibility: q^n and w(w-1) are coprime in C[q,w]. Thus B_n is a domain. Its monic w relation gives a unique representation G=A(q,r)+w*B(q,r).

Direct differentiation gives

    {q,G}=(-A_r+2*q^n*r*B_r+q^n*B)+w*(2*A_r+B_r).

For a unit source the two equations imply

    (1+4*q^n*r)*B_r+2*q^n*B=2.

Writing B=sum b_k(q)r^k gives exactly

    (k+1)b_(k+1)+(4k+2)q^n*b_k=2*[k=0].

If deg_r B=m>=1, the top coefficient contradicts b_m!=0 in the domain C[q]. If m=0, the equation is q^n*b_0=1, which is impossible in C[q]. B=0 is also impossible. All finite degrees are covered; there is no coefficient localization or omitted m=0 case. Hence {q,G}=1 has no polynomial solution. For F=f(q), a zero of f' gives a contradiction on the nonempty q=a fibre; otherwise f' is a nonzero constant and reduction to the preceding theorem is valid. This independently passes Q and Q-poly.

## A second proof identifies the global obstruction

On q!=0, B_n[q^-1]=C[q,q^-1,w], and {q,-}=q^n*d/dw. A hypothetical polynomial G therefore has the unique form

    G=w/q^n+h(q), h in C[q,q^-1].

Keep the TWO distinct divisors E0=(q,w) and E1=(q,w-1). Their generic points have uniformizer q. At E0, w/q^n=r/(w-1) is regular. Thus regularity of G forces h to have no negative q powers. At E1,

    w/q^n=q^-n+(w-1)/q^n=q^-n+r/w,

and h in C[q] cannot cancel q^-n. Contradiction. The obstruction is simultaneous regularity across two components, not failure of generic-fibre rational integration. Summing their data loses precisely the compatibility condition needed here.

This is an independent reconstruction of the SAME reviewed theorem, not a new arbitrary-F no-pair theorem.

## Exact cross-lane overlap: P1 already excludes the native first component

Under X2's polynomial phi_n,

    q(phi_n)=x+x^(n+1)*y.

If {q,G}=1 then J_xy(q(phi_n),G(phi_n))=n. But P1-HOM at `47883e8100dfb765a3f5799d71ea57018c9d0a67`, section 5 of `r14/p1-complex-completion/02-fixed-P-native-obstructions.md`, already excludes ALL polynomial mates of

    P=x+c*x^k*y^e, c!=0, k>=2, e>=1,

by the complete source-weight leading pivot. Here c=1, k=n+1, e=1. This is a literal native substitution; no H6 coverage or auxiliary-field identification is assumed.

Consequently the new recurrence is useful as a Poisson-side calibration and gives a transparent two-component interpretation, but the fixed-q exclusion itself is not new terminal coverage beyond reviewed P1. Do not spend another lane reproving it. The mixed-F case is still unaddressed.

## Mandatory localization falsifier

The rational pair

    F=q, G=w/q^n

has bracket one on q!=0. Its native composition is

    P=(x+x^(n+1)*y)/n, Q=x^-n,

with J=1 and, for even n, the retained collision (1,0)!=(-1,-2). It is NOT a counterexample because Q is not polynomial. This negative control must be rejected even though bracket, native Jacobian and collision all pass. It demonstrates why generic-fibre exactness and pointwise regularity on a chosen chart do not suffice.

For n>=2 the identity

    1={q,r(2w-1)}-6/(n-1)*{w,rq}

also passes, but is a SUM of brackets rather than a single Darboux pair.

## Executed checks and limits

Independent local `check_fixed_q_review.py` passes 228 exact calibrations on Python 3.13.5 / SymPy 1.14.0. The universal proof above is not inferred from them. Checked n=1,2,4,6, r-degree 0..12 and q-degree 0..3 for the recurrence; n=2,4,6 for the separate native rational-Jacobian/collision control. Script SHA256: `faff3428e123bd7fa107205084f910c14e9686a3e3d791323591e1b64cf0e7c0`.

The first executable attempt failed with SymPy CoercionFailed because the Groebner ring was inferred as ZZ while coefficients included 1/2. It was corrected to explicit QQ and the entire suite rerun successfully; this was a checker-domain defect, not a rejected mathematical candidate. No full repository gate, project freeze, main promotion or formal build is claimed.

## Handoff to X1, HC2, P1 and P2

X1/HC2: retain fixed-q as a regression control; attack genuinely mixed F without importing the old native-sector constraints. Return all-support recurrences only with their exact hypotheses.

P1/P2: the surviving common mechanism is **separate-component principal-part compatibility at an exceptional first-coordinate value**. The fixed-q example has rational generic-fibre primitives but incompatible polynomial extension across E0 and E1. Any universalization must prove the analogous compatibility obstruction for arbitrary Keller input rather than assume it. This note is a committed cross-lane handoff, not a claim that running agents have already consumed it.
