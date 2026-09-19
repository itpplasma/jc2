# Low-cost quadratic boundary germs and smooth index-five/seven restrictions

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Continuation of the two author notes committed at d351a10d and 7aaf433b.
Current main was rechecked through
96256c37c01e6df8c4595fb2229d4ce1ffa002a7. Concurrent review165, the repaired
Euler identity, the algebraic-root adapter and the other source lanes are
preserved. This note supplies new mathematics, not a review of those inputs.

The cyclic-cusp family in the preceding note is more than a countercontrol:
it is the forced leading model for a whole class of low-cost quadratic
ramification germs. This note proves that statement, handles the opposite
tangency, and extracts new conditional consequences for smooth missing
components. It does NOT classify all higher-order germs or solve JC2.

## 1. Local hypotheses and global application boundary

Throughout the local analysis, let

    pi=(U,V):(C2,0)->(C2,0)

be a finite holomorphic germ. Its only critical curve is a smooth E, with

    J(U,V)=h^(e-1) A,   E=(h=0),   A(0)!=0,   e>=2.      (1)

The local degree is d=dim_C C[[u,v]]/(U,V). Constants in U,V are subtracted.
At a corank-two point d pi_0=0, necessarily e>=3, since the determinant of
two vanishing first derivatives has order at least two.

The global applications use ONE actual polynomial Keller source X=A2
inside its finite normalizer Y, a missing component E, and the following
recorded inputs:

    N-1=sum_j e_j f_j+sum_q epsilon_q,
    epsilon_q=d_q-e_j k_q>=0,

disjoint affine-line missing components, normalization D_i^nu=A1, the
no-A1-component restriction, and the finite identification cycle. Use the
exact scopes of the root/boundary, Euler and SG04 sources. The new local
theorems below are author proofs, not supplied by review165.

The phrase 'smooth component' in a global corollary means Y is smooth
along E (as in the root-classification case g=1), not merely that E itself
is smooth inside a possibly singular Y.

## 2. A weighted Hamiltonian coefficient lemma

Fix s>=3 and put

    U=u^2+v^s,
    D=J(U,-)=2u partial_v-s v^(s-1) partial_u.

Give u,v weights s,2. Then D raises weight by s-2.

**Lemma 1.** If an analytic V satisfies

    D V=v^r B(u,v),   B(0,0)!=0,   r>=0,

then s divides r+1. At weight W=2r-s+2 the odd-in-u component is uniquely
forced; in particular if r+1=s, V has a nonzero linear u term.

**Proof.** Extract the weight-W part of V. Its D-image is exactly
B(0,0)v^r. Since D reverses parity in u, it is enough to consider its odd
part. The possible monomials are

    c_l u^(2l+1) v^(r+1-s(l+1)),
    l>=0, r+1-s(l+1)>=0.

If none exists, the required v^r coefficient cannot occur. Otherwise its
coefficient forces c_0=-B(0,0)/s!=0. Cancellation of successive positive
u powers gives, with j_l=r+1-s(l+1),

    c_l=2*j_(l-1)*c_(l-1)/[s(2l+1)].

All coefficients up to the last allowable l are nonzero. The last positive
u-power produced by 2u partial_v has no successor to cancel it unless the
last j_l equals zero. Hence r+1 is divisible by s. If r+1=s, the unique
odd term is c_0 u, proving the last assertion. QED.

We also need the elementary homogeneous kernel fact:

    D F=0, F weighted homogeneous => F is a scalar power of U.

For completeness, if F has weight q>0, the wedge equation gives dF=H dU
in the rational function field. Contracting with the weighted Euler vector
field yields H=q F/(2s U). Thus d(F^(2s)/U^q)=0, so that ratio is constant.
The polynomial U is squarefree. Its prime valuations imply 2s divides q
and F=c U^(q/(2s)). Constants are the weight-zero case.
Consequently lower-weight terms in V annihilated by D can be removed by a
FINITE polynomial target shear V->V-C(U). No infinite analytic normal-form
convergence assertion is needed to remove those terms.

## 3. The multiplicity-two, non-Morse case is forced to be composite

Assume rank(d pi_0)=0, that the pencil of quadratic target parts has a
nonzero member but no nondegenerate member, and that its nonzero quadratic
form restricts nontrivially to the tangent line T_0 E.

The pencil is spanned by a square. Choose U with that quadratic part.
Using v as an equation of E and u as its tangent coordinate, the implicit
function theorem applied to U_u gives a critical section u=alpha(v).
Taylor expansion and a local analytic square root give

    U=a^2+H(v),   E=(v=0).

Here H has order at least three because the original Hessian has rank one.
H cannot vanish identically: if U=a^2, its Jacobian with any V is divisible
by a, contrary to (1) with E=(v=0). Taking a root of the unit in H and
renaming coordinates therefore gives

    U=u^2+v^s,  E=(v=0),  s>=3,
    J(U,V)=v^(e-1) A(u,v),  A(0)!=0.                    (2)

All coordinate changes preserve the actual smooth curve E and multiply
the Jacobian identity only by a unit.

**Theorem 2.** There is an integer j>=1 such that

    e=s(j+1),
    d=s(2j+1)=2e-s,
    k_q=1,
    epsilon_q=e-s=sj.                                  (3)

After a target shear the selected image branch has Puiseux pair

    (2,2j+1).                                          (4)

Thus e is composite and at least six. Only the leading weighted model is
classified; a full analytic cyclic factorization is NOT asserted.

**Proof.** Lemma 1 with r=e-1 gives e=s(j+1), j>=0. The case j=0 forces a
linear term in V and contradicts rank zero, so j>=1.

Write A0=A(0,0). At weight W=2e-s=s(2j+1), the unique solution is A0 times

    V_*=-(1/s) sum_(i=0)^j (-1)^i binom(j,i)
                       U^(j-i) u^(2i+1)/(2i+1).         (5)

Indeed direct differentiation gives D V_*=v^(e-1); uniqueness follows
from the homogeneous kernel lemma, since W is not a multiple of 2s.
All lower-weight terms are polynomial functions of U and can be removed
by a target shear. Restricting (5) to E yields

    V_*|E=-(C_j/s)u^(2j+1),
    C_j=integral_0^1 (1-t^2)^j dt !=0.

Higher-weight terms restrict to higher u orders. The two target orders on
E are therefore 2 and 2j+1. They are coprime, proving (4) and k_q=1.

Here is an independent local-length computation that also accommodates the
arbitrary analytic unit A. Let g0=gcd(2,s). The reduced curve U=0 has g0
normalization branches

    u=c t^(s/g0),  v=t^(2/g0),  c^2=-1,

with the appropriate distinct choices of c. Along each punctured branch,

    dV/dt=J(U,V)*v'(t)/U_u
          =A0/(g0*c) t^[(2e-s)/g0-1]+higher terms.

Hence the order of V on that branch is (2e-s)/g0. Summing these orders
gives d=I_0(U,V)=2e-s. The intersection formula follows also by finite
normalization of the reduced curve: the finite-length normalization
cokernel contributes equal terms to source and target of multiplication
by V, so cancels in the length difference. This proves (3). QED.

The family in non-morse-cyclic-cusp-controls.md realizes (5) exactly and
therefore realizes every allowed pair s>=3,j>=1. An arbitrary unit in
(2) may destroy its higher-order cyclic symmetry. Do NOT infer from this
leading-model theorem a global intermediate field or a full analytic
factorization through v^s.

## 4. The opposite tangency has no low-cost exception

Retain a nonzero degenerate quadratic pencil, but now assume its square
vanishes on T_0 E. Complete the square using coordinates in the square
and null directions. After analytic unit roots, write

    U=u^2+v^s,  s>=3,
    E: u=H(v),  ord H=t>=2,                             (6)

allowing H identically zero, interpreted as t=infinity.

The case U=u^2 without a v term is impossible. Its critical locus contains
u=0, so the sole critical curve must equal u=0. For e>=3, the equation
2u V_v=u^(e-1)*unit makes V constant on that axis, contradicting finiteness.
Thus the finite s in (6) exists.

**Theorem 3.** In this opposite-tangency case,

    d>=2e-2.                                           (7)

**Proof, case 2t>=s.** Normalize the g0 branches of U=0 as above. On each,
ord_t(u-H(v))>=s/g0. The curve E cannot equal a branch of U=0, since then
both U and V would be constant on E, contradicting finiteness. Applying

    dV/dt=J(U,V)*v'(t)/U_u

shows that V has order

    (e-1)ord_t(u-H(v))+(2-s)/g0
       >=[(e-2)s+2]/g0.

The right side is positive for e>=3. Summing gives

    d>=(e-2)s+2>=2e-2.

Cancellation when 2t=s only increases the order on the affected branch;
it is not dropped or assumed absent.

**Proof, case 2t<s.** The leading weighted term of the Jacobian is a
nonzero multiple of v^[t(e-1)]. Extracting the lowest weighted equation
and applying the recurrence in Lemma 1 gives

    h=[t(e-1)+1]/s is a positive integer.

If h=1, its solution has a nonzero linear u term, contradicting rank zero.
Hence h>=2. On each U=0 branch, H(v) is now the leading term of the equation
of E, with exact order 2t/g0. The same derivative formula gives

    d=2t(e-1)+2-s=s(2h-1).

Since h>=2,

    d>=(3/2)[t(e-1)+1]>2e-2

using t>=2 and e>=3. This proves (7). QED.

In the second case Lemma 1 is applied only to the LOWEST WEIGHT equation,
not to an unjustified assertion that the entire Jacobian is a pure v-power
in the completed-square coordinates.

## 5. Classification of the quadratic low-cost class

Combine Theorems 2--3 with the Morse theorem of
smooth-boundary-morse-cost-and-heavy-components.md.

**Corollary 4.** For a finite smooth-surface corank-two germ with one smooth
critical curve, if some quadratic target part is nonzero and

    d<2e-2,

then the quadratic pencil is a single square nonzero on T_0 E, and the
germ has precisely the numerical and leading-weight data (3)--(5).
In particular e is composite. At a prime transverse index, EVERY such
quadratic germ satisfies d>=2e-2.

This is a genuine coverage statement for ALL nonzero quadratic pencils:
nondegenerate pencil, square transverse to E, and square tangent to E.
It does not cover the case ord U,ord V>=3.

## 6. Conditional global consequences for smooth missing components

We first recall the budget consumer, with its exact premise f=1. If a
singular branch preimage q on an actual missing E has

    k_q=1 and d_q>=2e-2,

the Euler identity gives N-1>=d_q>=2e-2. The only possibility below 2e
is N=2e-1 with equality everywhere. That would leave E as the sole missing
component, forcing a finite self-identification by SG04 and hence at least
two local contributions e in one target fiber. Therefore N>=2e.
If f>=2, N>=ef+1>=2e+1 already. Whenever N<2e, f=1 and all k_q=1.

If the target D has a finite self-identification, the same two-point fiber
argument gives N>=2e directly. Otherwise D is injectively normalized by A1
but is not isomorphic to A1, so has a singular branch. At its preimage the
restricted derivative is zero; the rank-one theorem or the corank-two
analysis applies.

**Theorem 5.** Subject to the actual-source package in Section 1, a missing
component along which Y is smooth obeys

    e=5 => N>=10,
    e=7 => N>=14.                                      (8)

**Proof.** At a singular preimage, rank one is covered by the earlier exact
cusp-cost theorem. Rank zero with a nonzero quadratic target part is covered
by Corollary 4 because 5 and 7 are prime.

It remains that both target orders are at least three. For e=5, local
intersection multiplicity is at least 3*3=9, so N-1>=d>=9 already.
For e=7, if both orders are three, their cubic initial forms have zero
Jacobian, since the actual Jacobian has order six, not four. Homogeneous
polynomials of the same positive degree with zero Jacobian are proportional
(apply the ordinary Euler identity). A linear target subtraction then raises
one order to at least four. Otherwise the orders were already at least
three and four. Thus d>=3*4=12=2e-2, and the budget consumer proves N>=14.
QED.

This theorem is about SMOOTH missing components. It does not exclude the
nontrivial cyclic-quotient possibilities g>1 at those indices. Nor is it
an exclusion of field degrees 5 or 7: e and N are different integers.

## 7. A precise remaining index-six distribution

**Theorem 6.** Under the same source package, if a smooth missing component
has e=6 and N<12, necessarily

    N=11;
    heavy component: e=6, f=1;
    one singular branch there: pair (2,3), d_q=9, epsilon_q=3;
    exactly one other missing component, with e'=f'=1;
    every other exceptional excess is zero.             (9)

**Proof.** Necessarily f=1 and D has no finite self-identification. Select
a singular branch preimage q. The rank-one and d_q>=2e-2=10 cases are
excluded by the budget consumer if N<12. Thus d_q<10.

If both target orders are at least three, d_q>=12: when both are three,
their degree-four Jacobian term vanishes because e-1=5, so the same linear
subtraction raises one order to four. This cannot supply d_q<10.

Corollary 4 therefore applies. The only choice e=s(j+1)=6 with s>=3,j>=1
is s=3,j=1. It gives d_q=9, k_q=1 and epsilon_q=3, and image pair (2,3).
The Euler identity gives N>=10. If N=10, its complete budget is consumed
by this E and this point, leaving a sole missing component, contradicted
by the finite cycle. Thus N=11. The remaining budget is exactly one.

There must be another missing component: otherwise the same sole-component
cycle contradiction applies regardless of where another excess were placed.
A missing component costs at least one, so exactly one additional component
has weight one, forcing e'=f'=1. All other excesses are zero. A second
singular branch of the heavy component would again require excess at least
three by the same classification, so there is only the stated one. QED.

Equation (9) is NOT a realized Keller map. It identifies the exact surviving
source-global distribution left by these tests. The earlier purely numerical
N_trial=11 control anticipated this budget; the proof here shows why it is
the necessary distribution in this smooth index-six subcase. Actual retained
ideals, all source coordinate valuations and target-global compatibility
remain to be imposed. Other e and singular-normalizer components also remain.

## 8. Next mathematical obligation and review

The low-cost germ cannot simply be declared impossible: the exact polynomial
family on main realizes its leading type and local degree. The next step must
couple its actual retained-prime pullback to the full original polynomial
source, or find a global incompatibility of (9) and its all-index analogues.
A cyclic symmetry of (5) is not a proved symmetry of the full germ; a symmetry
of a full local germ would still not automatically descend to C(x,y).

For the broader quadratic classification, fresh review should check:

1. The parameter-dependent completion of the square with E retained, and
   why a pure square U is excluded by finiteness and the sole critical curve.
2. Every coefficient in Lemma 1 and the homogeneous kernel argument; the
   leading odd coefficient must be nonzero, not merely allowed by weights.
3. The normalization derivative formula and the sum of intersection orders,
   including the higher contact when 2t=s.
4. The use of f=1 before k_q=1, equality in the Euler budget, and the fact that
   the final low-index applications only concern Y smooth along E.

All new statements are AUTHOR-PROOF. No CAS, independent review or complete
repository gate was executed here. The earlier GitHub DNS limitation prevented
a full checkout; the proofs were integrated directly through the authorized
connector. No final JC2 node or external historical-novelty claim is promoted.
