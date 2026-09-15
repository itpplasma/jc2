# R8-3: origin-order dichotomy and delayed-jet degree bounds

**Hypotheses.** For polynomial conclusions assume a FULL corrected normalized
scalar GGV solution over C, c=0, b!=0, q monic of degree d>=4, deg A=2d,
q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, [y^2]A=0. Both leading roots,
both m strata, every zero coefficient, and arbitrary contact/noncontact
multiplicities are retained. Formal-germ statements expressly do not require
polynomiality. New results are AUTHOR PROOF, unreviewed; the arbitrary mixed
exclusion, (Res_j), and B16 are not claimed proved.

```
TERMINAL CLAIM: exclude every full c=0,b!=0 mixed solution, all degrees.
ESTABLISHED: reviewed reconstruction, rational T, leading roots and C5 modulus.
NEW: m!=0 excludes every even origin order of T >=4; exact odd-order
     source coefficient and all-order formal lifts; refined global degree bound.
FIRST GAP: odd-order and resonant-order-two full polynomial candidates remain.
FALSIFIER: wrong original-E leading row, lost resonant zero jet, or missing
          denominator/root factor in the global modulus.
FORBIDDEN: formal solvability => polynomiality; odd order => emptiness;
           division by q_2 or by the resonant BR coefficient.
CHECK: check_r8_mixed_origin_dichotomy_astra.py, original-square regressions.
```

Branch: worker/r8-mixed-infinity-residual-astra-20260916.
Parent checkpoint: 51f8c262851602d061761721ee443b4ee0f53aba.
Current main read: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
No main/max, controller dashboard, or another worker's file is changed.
Paths in the following references are relative to research/general-pq-carry-20260911/.
[C5] r3-resj-uniform-astra-c5-20260914.md, section 1, equations (2),(5),(6).
[R5] r5-mixed-contact-divisor-gpt-6-astra-pro-20260914.md, section 1.
[R6] r6-mixed-moment-gpt-6-astra-pro-20260915.md, Lemma 1.
[Review] controller-uniform/reviews/r6-mixed-moment-astra-opus.md.
[Infinity] r8-mixed-infinity-rigidity-astra-20260916.md, on this branch.
[GC] controller-uniform/handoffs/r7-global-connection-square-class-astra-20260915.md.
The reviewed C5 identity and R5 m=0 source coefficient are cited, not reproved.
The infinity decoder, global connection, CRT controls, and the publication
lane's minimal-pole/h=2 exclusions are not duplicated.

## 1. The exact source-order restriction

Use the complete square, with no root-location assumption:

 B0=mq/4-by/6,
 E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2,
 C=q^2-2mq+4by, R=1-2yT, A=C/(4R),
 F=A'-6yT^2 A-b(1+3yT)+(3/2)mqT.                       (1)

[R6] gives E=-4AyF. The reviewed normalization gives T=O(y^2) and
T=theta/y+O(y^-2) at infinity, with 3theta^2=d, so T is not identically
zero. Write nu=ord_0 T>=2 and tau=[y^nu]T!=0.

**Theorem 1 (nonzero-m dichotomy).** Suppose m!=0 and set
ell=ord_0(q-m)>=2, eta=[y^ell](q-m)!=0. Then exactly one of the following
necessary alternatives holds:

 (a) nu=2; no assertion that q_2 is nonzero;
 (b) nu=2ell-1>=3 and tau=ell*eta^2/[m^2*(2ell-3)].      (2)

In particular EVERY stratum with m!=0 and even nu>=4 is empty, for every
d and every mixed root profile. This does not require fixed-degree data.

Proof. Put z=q-m and A0=-m^2/4+by. In the complete local ring,

 A=A0+z^2/4+2yT*A0+O(y^(2ell+nu+1))+O(y^(2nu+2)).

In F, the terms of lowest possible orders are consequently

 F=(m^2/2)*(2T-yT')+(1/2)zz'
                  +O(y^(nu+1))+O(y^(2ell)).             (3)

For clarity, the other linear-T term is b(yT+2y^2T'), the mq correction
is (3/2)m zT, and the nonlinear-T terms have order at least 2nu+1.
All have strictly greater order than min(nu,2ell-1). If nu>2, the first
term in (3) has nonzero leading coefficient m^2*(2-nu)*tau/2. The zz'
term has nonzero leading coefficient ell*eta^2/2. A formal identity F=0
therefore forces their orders equal and their leading coefficients to
cancel. This is exactly (2b). If nu=2 the first coefficient vanishes,
so that branch is retained, not divided out. QED.

**Corollary 1.1 (stratum detector).** The reviewed m=0 formula is
nu=2k-2, tau=-k*eta^2/[2b(4k-3)] with k=ord_0q>=2. Together with
Theorem 1 it follows that nu odd forces m!=0, while nu even >=4 forces
m=0. The order nu=2 alone distinguishes neither stratum. This is not a
reality or squarefreeness claim about any roots.

For a reduced rational presentation T=N/P with P(0)!=0, the condition
is read directly from the first nonzero coefficient of N. Thus the
exclusion applies on an explicitly defined coefficient stratum of the
full rational-profile parameter space, not only to a bounded root list.

## 2. The odd-order alternative has full formal germs

**Theorem 2 (formal lifting, not polynomial existence).** Fix ell>=2,
m,b!=0 and any formal T=tau*y^(2ell-1)+O(y^(2ell)), tau!=0. There are
exactly two formal q with q(0)=m and ord(q-m)=ell on reconstruction (1)
for which the WHOLE E vanishes. For each sign of

 eta^2=m^2*(2ell-3)*tau/ell,                            (4)

all later q coefficients are unique. For n>ell, changing [y^n]q by eps
changes no E row below n+ell, and changes that row by

 (m^2/2)*(n+ell)*eta*eps.                              (5)

Proof. On q=m+eta*y^ell+..., every E row below 2ell is identically zero,
and the degree-2ell row is m^2/2 times
ell*eta^2-m^2*(2ell-3)*tau. This follows from (3) and -4Ay=m^2*y+O(y^2).
Thus (4) cancels the first row. If delta q=eps*y^n, n>ell, then

 delta A=(eta*eps/2)y^(n+ell)+O(y^(n+ell+1)).

The derivative of this term is the unique lowest variation in F:
T*delta q has order n+2ell-1>n+ell-1 and yT^2*delta A has still higher
order. In the exact E=-4AyF difference, delta A times the old F also
has higher order. This proves (5), whose pivot is nonzero. Recursively
choose each coefficient n=ell+1,ell+2,... to cancel its new E row; the
recursion converges formally and fixes every coefficient. It neither
assumes nor proves termination. Both choices of eta are nonzero and
give the two and only two germs of the prescribed order. QED.

Consequently Theorem 1 cannot be strengthened by claiming that all
nu>2 germs are impossible. Even rational T can have such full formal
lifts; the remaining problem is their global polynomial termination.
[Infinity] gives uniqueness of a normalized polynomial lift of a fixed
T, not a contradiction with these m,b-dependent formal germs.

## 3. A sharper full-modulus degree bound on delayed q-m strata

Let P be the monic denominator of reduced T, p=deg P=2h+s, where h is
total contact multiplicity and s is the number of simple-A locations.
Put z=q-m and define the reviewed C5 expressions

 J=m^2*(2T-yT'-9yT^2+6y^2T^3)
                       +2by*(T+2yT'+2yT^2),
 BR=4yR z'-3zR(R-1)^2-2yzR'+6mR^2(1-R).              (6)

The second expression is C5's B_R after substituting q=m+z; the m term
MUST remain. On a full solution, [C5] gives exactly

 P^3 J=-z P^3 BR/(4y),
 deg(P^3 J)=3p, lc(P^3 J)=2b theta(2theta-1)!=0.       (7)

**Theorem 3 (delayed-jet bound, m!=0).** Define
r0=min(ell,nu+1). Then polynomial divisibility with multiplicity holds:

 y^(r0-1)*(q-m) divides P^3 J,
 d+r0-1<=6h+3s.                                      (8)

In particular, on the odd-order alternative (2b),

 d+ell-1<=6h+3s.                                     (9)

On the resonant alternative nu=2, ell>=3 gives d+2<=6h+3s. When ell=2
this reduces to the old d+1 bound and asserts no improvement.

Proof. Each term in BR has order at least r0: the first has order ell,
the second at least ell+2nu+2, the third at least ell+nu+1, and the last
at least nu+1. Since P(0)!=0 and P^3 BR is polynomial, it is divisible
by y^r0. Substitute into (7). This proves (8) as polynomial divisibility,
without any coprimality assumption between y and q-m and without treating
multiple-root vanishing as squarefree divisibility. The nonzero leading
coefficient in (7) makes the degree comparison legitimate.
In (2b), nu+1=2ell, so r0=ell and (9) follows. QED.

More precisely, in (2b) ord_0 BR=ell with coefficient 4ell*eta!=0;
ord_0 J=2ell-1 with coefficient -ell*eta^2. At nu=2,ell=3 the first
possible BR coefficient is 12(eta+m*tau); it MAY vanish. The argument
uses only its order lower bound and never divides by that coefficient.
For ell>3 it is instead 12m*tau!=0 at order three. All zero strata remain.

Equations (8)-(9) are necessary bounds, not an arbitrary mixed exclusion.
They use the COMPLETE residual through (7); the local CRT reconstructions
need not satisfy them. No upper bound on h or s has been proved here.

## Verification and predictions

The checker gives 56 PASS, 0 FAIL in 10.642 s; optimized Python also gives
56 PASS in 10.679 s. It derives the coefficient at min(nu,2ell-1)+1
from the ORIGINAL square with complex higher jets, checks the pivot (5),
constructs full formal odd-order germs for both eta signs, and independently
verifies 8R^3 E=C*(-4yJ-zBR) with free jets before imposing E=0. It checks
the infinity coefficient of P^3J directly in polynomial arithmetic.
Finite ell,nu,p checks are regressions of the valuation proofs, not the
all-degree proof. All predictions matched. The resonant q_2=0 control
passes its two prescribed rows and is not declared a polynomial solution.
No rational Groebner basis, independent referee or repository-wide gate.

## First gap

Theorem 1 excludes the even-nu>=4 part of m!=0; Theorem 2 proves that
every remaining odd-nu class has full formal germs. Neither Theorem 3
nor the infinity decoder proves that all globally polynomial candidates
in these odd classes, or in the resonant nu=2 class, fail E. The m=0
arbitrary mixed sector is also not closed. No B16 or JC2 promotion.

## Controls

The arbitrary-b degree-zero family, the homogeneous b=0 families at
both leading roots, and the genuine d=3,m!=0,q_2=0 family survive the
original-square tests; b=0 and degree zero lie outside the new exclusion.
No q_2, eta+m*tau, leading root, or m=0 coefficient is divided away.
The completion f+alpha*w, Max's finite-row family, the (32,48) near-Keller
pair, the extreme-row control, Jacobian-zero compositions, triangular
automorphisms and Abhyankar's pair have no asserted new chart-to-scalar
map here. The theorem claims neither chart transfer nor plane descent nor
a perfect-power conclusion from a leading coefficient. Their upstream
scope exclusions remain intact; no missing map is pretended verified.
