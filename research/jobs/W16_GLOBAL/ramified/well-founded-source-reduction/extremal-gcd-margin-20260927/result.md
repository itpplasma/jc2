# U1: exclude the entire extremal-gcd two-pole boundary

27 September 2026. **AUTHOR PROOF; independent mathematical review pending.**
Consumer: `W16_INTEGRALITY`. Universal target: U1.
Existing job: `W16_GLOBAL/ramified/well-founded-source-reduction`.
Read base: `2e15584d1b1c1efdc465ecb657a108627590febb`.
This is additive mathematical evidence, not a graph/queue promotion or an agent launch.

## 0. Exact change in the universal terminal obligation

The existing source-pole reduction leaves regular-coordinate records (R) and
nondividing two-pole records (B). For (B), write

    q=d*a, r=d*b, d=gcd(q,r), 2<=a<b, gcd(a,b)=1.

Its necessary arithmetic condition is d*(a*b-a-b)<e. This note excludes,
for EVERY integer d>=1 and EVERY lower coefficient, the complete boundary

    (q,r,e)=(2*d,3*d,d+1).

There is no bound on d, source-output degrees, or delay. Consequently every
surviving (B) record has

    e>=d+2, q<=2*e-4, r<=3*e-6, deg(beta)<=6*e-10.       (0)

The conditional source reduction still needs its own independent review.
The concrete chart theorem below is stated independently of that reduction.
The complement is explicit: all (R) records, and (B) with e>=d+2. Nothing
here excludes that complement or proves W16/JC2.

Globality contract:
- kind: theorem
- claim: Exclude the entire extremal-gcd boundary of the ramified two-pole terminal set.
- quantifiers: All d>=1, every finite beta with the stated leading pole, every finite pair of original-source polynomials, and every nonzero constant Jacobian; no degree or delay cutoff.
- gain: Remove d=e-1 from every two-pole terminal record and strengthen the universal pole/support bounds (0).
- failure: The claim fails if its sign adapter, source-polynomial H, or all-degree no-cancellation proof fails. The next-layer control below prevents silently extending the conclusion to d=e-2.

## 1. Fixed source and exact chart theorem

Let d>=1, q=2*d, e=d+1 and n=q+e=3*d+1. Embed the SAME source
S=C[x,y] into E=C(u,z), with z transcendental, by

    x=u^(-2*d), y=phi(u)+u^(3*d+1)*z,                    (1)

where phi is any finite Laurent polynomial with least exponent -3*d,
nonzero coefficient a there, and every exponent strictly below 3*d+1.
Thus its support is contained in the integers [-3*d,3*d]. Let nu be the
u-adic Gauss valuation restricted to L=C(x,y), and set

    I=S intersect C[u,z], inside E.                     (2)

A source polynomial has a finite Laurent pullback with polynomial z
coefficients. Hence it belongs to I exactly when its nu-value is nonnegative.
L and E are not identified: u^(2*d)=1/x is the Kummer relation.

THEOREM 1. No P,Q in I satisfy J_(x,y)(P,Q)=kappa in C*.

For an actual W16 application, (1) must be supplied by the existing
primitive actual-prime adapter, with e=e_M. Every other actual prime and
the literal R=C[P,Q] remain attached to the same source. The proof neither
constructs such a source nor assumes a singleton or a selected q=1 chart.

## 2. The whole-polynomial sign input and its source adapter

We use exactly the published key-form sign theorem, not an assumption that
Laurent key forms are polynomial. For completeness the adapter is specified.
For a finite Puiseux prefix with nonzero exponents m_1<...<m_t<n, put

    d_0=q, d_i=gcd(d_(i-1),m_i), g=d_t,
    K=sum_i (d_(i-1)-d_i)*m_i, Sigma=g*n+K.              (3)

The last key form for delta=-nu has nu-value n+K/g=Sigma/g. To match the
normalizations, the fixed prefix has q/g distinct conjugates; the last
key form is monic in y of degree q/g. Of the q root-of-unity lifts,
exactly d_(i-1)-d_i first separate at exponent m_i, with each distinct
conjugate counted g times. Its matching factor has order n, since a fixed
Puiseux coefficient cannot cancel the transcendental z. This gives (3).
The corresponding key form need not equal the raw cyclic norm and need
not lie in S. Extra higher Puiseux terms do not change these orders.

This uses Mondal [M16, Theorem 3.17(4), Definition 3.20 and Proposition 3.21]
for the key-form/Puiseux correspondence and degree. Here the restriction
is primitive: the gcd of q, n and all support exponents is one, since the
support includes -3*d and gcd(d,3*d+1)=1. Positive rescaling would not
change the sign implication in any event.

If Sigma<=0, then delta(last key form)>=0. By [M17, Theorem 1.4(1)],
delta(F)>=0 for every nonconstant F in S, equivalently nu(F)<=0.
Every nonzero member of I then has nu=0. Reduction to the valuation
residue field is an injective C-algebra homomorphism on I: a nonzero
kernel element would have positive nu. The residue field is contained
in C(z) and has transcendence degree at most one. Thus trdeg_C(I)<=1.
A nonzero constant Jacobian implies that P,Q are algebraically independent,
so a hypothetical pair as in Theorem 1 necessarily satisfies

    Sigma>0.                                           (4)

This is a whole-source-polynomial consequence, not an inference from the
value of one nonpolynomial rational expression. It imports neither
polynomiality of key forms nor algebraic contraction.

## 3. Gcd descent forces the entire beta phase

The first exponent -3*d drops the gcd from 2*d to d and contributes
-3*d^2 to K. Suppose some later support exponent is not divisible by d.
Then the final g is a proper divisor of d, so g<=d/2. Every subsequent
exponent that actually reduces the gcd is at most 3*d-1: the only larger
allowed exponent, 3*d, is divisible by every intermediate gcd.
Consequently

    K<=-3*d^2+(d-g)*(3*d-1),
    Sigma<=g*(3*d+1)-3*d^2+(d-g)*(3*d-1)
          =2*g-d<=0.                                   (5)

This contradicts (4). Therefore EVERY nonzero exponent of phi is divisible
by d. For d=1 this conclusion is automatic; no exceptional case is lost.

The polynomial source shear y->y-alpha*x-beta removes the exponents
-2*d and 0. This only re-expresses P,Q in source coordinates: S, R,
kappa and the valuation are unchanged. It is not a localized target change.

Exact J also removes exponent 2*d. Indeed,

    d(x dy-kappa^(-1) P dQ)=0

on the original plane, so this polynomial one-form has a polynomial
primitive. Its pullback has zero normal du/u residue, while P dQ is
regular in the chart. If c_(2d) is the coefficient of u^(2*d) in phi,
then Res(x dy)=2*d*c_(2d); hence c_(2d)=0. This is the usual beta_e=0
condition with the sign convention in (1).

After these lawful steps the FULL chart, not a truncated jet, is

    x=u^(-2*d),
    y=a*u^(-3*d)+b*u^(-d)+c*u^d+f*u^(3*d)
      +u^(3*d+1)*z, a!=0,                              (6)

where b,c,f are arbitrary complex constants. No coefficient outside
these four phases has been assumed away; (4)-(5) excluded it.

## 4. A genuine polynomial H and an exact intersection presentation

Define in the original source ring

    C(x)=a^2*x^3+2*a*b*x^2+(b^2+2*a*c)*x+2*a*f+2*b*c,
    H=y^2-C(x).                                        (7)

This is monic of y-degree two. With v=u^d, exact expansion of (6) gives

    H=2*a*u*z+(c^2+2*b*f)*v^2+2*b*u*v^2*z
      +2*c*f*v^4+2*c*u*v^4*z+f^2*v^6
      +2*f*u*v^6*z+u^2*v^6*z^2.                        (8)

Therefore nu(H)=1 and its leading coefficient is 2*a*z. In particular it
is nonconstant in the transcendental chart coordinate. All other terms
have u-order at least two, for every d>=1 and every b,c,f.

Repeated monic division gives, uniquely for EVERY F in S, a finite expansion

    F=sum_(i,k>=0; j=0,1) A_(i,j,k)*x^i*y^j*H^k,
    A_(i,j,k) in C.                                    (9)

There are no negative source powers in (9). A summand has nu-value
-2*d*i-3*d*j+k, with leading coefficient a^j*(2*a*z)^k.
For fixed k, a tie of values would give 2*(i-i')+3*(j-j')=0.
Since j,j' lie in {0,1}, both indices agree. Across different k, the
leading coefficients have distinct powers of z and cannot cancel.
Thus the minimum is exact at every finite degree:

    nu(F)=min_(A_(i,j,k)!=0)(-2*d*i-3*d*j+k).            (10)

It follows not just that I is contained in C+H*S, but that

    I=C[H, x*H^(2*d), y*H^(3*d)].                       (11)

To verify both inclusions, each generator is regular by (10), while each
regular monomial in (9) factors as
H^(k-2*d*i-3*d*j)*(x*H^(2*d))^i*(y*H^(3*d))^j.
The exponent is nonnegative exactly when (10) permits that monomial.

Writing T=H, V=x*H^(2*d), W=y*H^(3*d), the sole relation is

    W^2=a^2*V^3+2*a*b*T^(2*d)*V^2+(b^2+2*a*c)*T^(4*d)*V
        +(2*a*f+2*b*c)*T^(6*d)+T^(6*d+1).               (12)

The identity follows from (7). Conversely division by this monic W^2
relation leaves terms T^k*V^i*W^j with j=0,1. Their images are distinct
members of the monic source basis (9), so there is no additional kernel.
This argument proves the full presentation, not just its fraction field.

## 5. The constant-Jacobian contradiction uses all source degrees

Equation (10) implies every nonconstant regular monomial has k>=1.
Hence P=p_0+H*U and Q=q_0+H*V_0 for some U,V_0 in S. The complete source
Jacobian, with no row or endpoint discarded, is

    J(P,Q)=H*(U*J(H,V_0)+V_0*J(U,H)+H*J(U,V_0)).         (13)

The nonunit H divides J(P,Q), contradicting kappa!=0 constant. This proves
Theorem 1. Smoothness, irreducibility and reducedness of H=0 are unnecessary.
All source degrees and delays were treated simultaneously by (9)-(13).

Geometrically every member of I is constant on the same source curve H=0.
This is a source-side contraction obstruction, not an assertion that an
auxiliary cover is the original source or that a missing line is a source line.

## 6. Consequence for every two-pole terminal record

Conditional on the existing source-pole reduction, let
L0=a*b-a-b. For coprime 2<=a<b, L0>=1, and d*L0<e implies d<=e-1.
If d=e-1, then d*L0<d+1 forces L0=1. The equation
(a-1)*(b-1)=2 then gives (a,b)=(2,3), excluded by Theorem 1.
Therefore every surviving two-pole terminal has d<=e-2 and e>=3.

The sharper bounds (0) follow without enumeration. If (a,b)=(2,3), use
d<=e-2 directly. Otherwise L0>=3: if a=2 then b is odd and b>=5;
if a>=3 then L0>=5. Hence d<=floor((e-1)/3), and e>=4 in this case.
The elementary inequalities a<=L0+1 and b<=L0+2 yield

    q<=e-1+d<=4*(e-1)/3<=2*e-4,
    r<=e-1+2*d<=5*(e-1)/3<=3*e-6.

Adding e gives deg(beta)=q+e+r<=6*e-10.
These are necessary source-terminal bounds, not sufficient realization tests.
No bound on e or on the output degrees is obtained. The regular-coordinate
terminal is untouched. The former e=2 exclusion is recovered at d=1;
the new scope is all d, including every noncoprime extremal terminal.

## 7. Exact next-layer control: why the proof is not an all-e induction

For any d>=1, consider the weaker chart data

    q=2*d, r=3*d, e=d+2,
    x=u^(-2*d), y=u^(-3*d)+u^(3*d+1)+u^(3*d+2)*z.        (14)

They satisfy the residue condition. For H=y^2-x^3 one has exactly

    H=2*u+2*u^2*z+u^(6*d+2)*(1+u*z)^2, nu(H)=1.         (15)

Its leading coefficient is now CONSTANT, unlike (8). Put

    K0=x*H^(2*d)-2^(2*d), F0=x*K0^(2*d) in S.

Binomial expansion of (15) gives nu(K0)=1, with leading term
2*d*2^(2*d)*u*z. Thus nu(F0)=0 and F0 belongs to the actual intersection
of the two rings in this control. But modulo the genuine source polynomial H,

    F0=2^(4*d^2)*x mod H,                               (16)

which is nonconstant in S/(H): monic y^2 division leaves x unchanged.
So this intersection is NOT contained in C+H*S. The no-cancellation proof
cannot simply be repeated with the same H at e=d+2.

This is an exact control on complete source polynomials, not a finite-jet
survivor and NOT a constant-Jacobian pair or Keller counterexample. It does
not rule out another obstruction, another key form, or lawful further descent.
It fixes the first place where a claimed automatic extension would fail.

## 8. A finite local-map falsifier of discarding the source-end condition

The following independent control family keeps a finite, noncontracting
boundary map and the sharp local quotient/Jacobian exponent for every g>=1.
It strengthens the older contracting invariant-germ control; it supplies no
actual W16 source and is not used as a premise of Theorem 1.

Let r0=2*g-1, lambda=g-1/2, b_k=binomial(lambda,k), and define

    A=c0^(2*g)+u*c0,
    B=sum_(k=0..g) b_k*u^k*c0^((g-k)*r0).               (17)

Then

    J_(u,c0)(A,B)=-g*b_g*u^g, b_g!=0.                  (18)

For a direct proof on c0!=0, put t=u/c0^r0 and f(t)=sum b_k*t^k.
The Jacobian is g*c0^(g*r0)*[r0*f-2*(1+t)*f']; the binomial recurrence
kills every term except -b_g*t^g. Equality of polynomials extends (18)
across c0=0. Both A and B are invariant under
(u,c0)->(zeta*u,zeta^(-(g+1))*c0), zeta^g=1.
Their boundary restriction is (c0^(2*g),c0^(g*(2*g-1))), with normalization
field C(c0^g) and degree g. It is not a contracted boundary.

The map is finite, not merely generically finite. With T=c0^(2*g),

    B*c0^g=sum_(k=0..g) b_k*T^(g-k)*(A-T)^k.             (19)

The coefficient of T^g on the right is
sum(-1)^k*b_k=(-1)^g*binomial(g-3/2,g), a nonzero constant. After
substitution T=c0^(2*g), (19) is therefore monic up to a nonzero constant
in c0. Then (17) is monic up to b_g in u. Successive integrality proves
C[u,c0] finite over C[A,B].

Nevertheless these maps fail original-source membership for EVERY W16
substitution u=1/w, c0=w^(q+e)*y+beta(w), with beta in w*C[w] and
q,e positive. Here c0 has w-order at least one. Every k<g term of B has
w-order at least (g-k)*(2*g-1)-k>=g, whereas its unique pure-u^g term
has order -g. That retained pole cannot cancel. B is not in C[w^q,y].
Thus finite local maps with the exact determinant and nonconstant boundary
cannot replace the full unchanged polynomial-source hypothesis. These are
not counterexamples to Theorem 1 or JC2. The g=2 member recovers the older
finite e=3,f=2 local control, rather than claiming that control anew.

## 9. What remains and the independent-review checklist

Before: d*(a*b-a-b)<e, with a possible terminal at every d=e-1.
After this author proof: that ENTIRE extremal boundary is excluded and (0)
is necessary. The residual is still (R), plus (B) at e>=d+2, with all
source-polynomial/Jacobian equations and unrestricted output degrees.
Neither literal-R reciprocal integrality nor universal W16 closure follows.
A proof of the residual or a further well-founded source reduction is required.

Independent review must reconstruct: (i) the last-key contact and primitive
normalization adapter; (ii) why 3*d cannot lower any intermediate gcd;
(iii) the exact source shear and residue; (iv) the polynomial H and tied-term
argument at every degree; (v) both inclusions and kernel in (11)-(12);
(vi) the next-layer nonconstant source remainder, not just its jet; and
(vii) any attempted application to an actual same-source prime.

No independent agent or review was available in this session. Seven
computational check groups were run on five local processes, not seven
research agents or an independent proof review. The checker freezes its
own executed bytes and distinguishes identities from bounded falsifiers.
There is no full-repository CI or formal-kernel certification claim.

## 10. Frozen inputs and primary-source read depth

All repository inputs below were read at the base commit in the header:
- `research/jobs/W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/ramified-pole-descent-and-terminal-bound-20260926.md`, blob `3d6c060c155fa9f6f90076ffa306b4cb11237492`: existing author source reduction, sign adapter, old e=2 exclusion; not reclassified as independently reviewed here.
- `research/jobs/W16_GLOBAL/ramified/mixed-residue-normal-form/result.md`, blob `a0200c0443ba1f245ee77206cfade2f1d8f19847`: arbitrary-beta normal form; its literal source-end gap remains.
- `research/jobs/W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/mixed-beta-coprime-poles-20260926.md`, blob `2c3d815fcf0e3c5169d8c8271bd752c9034b8802`: already-existing coprime norm-truncation theorem, not claimed anew.
- `research/jobs/W16/uniform-chart-exact-j/quotient-point-jacobian-20260925/result.md`, blob `7f86f485802f725c6190ce7eb3813fe7815f7295`: local quotient exponent and contracting control; no hidden promotion to a finite/source map.
- `research/jobs/W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/simple-ramification-boundary-test-20260926.md`: e=2 primitivity and the earlier g=2 finite countercontrol.
- `docs/agent/rules.md`, `mathematical-contract.md`, and `repo-safety.md`.

[M16] P. Mondal, Algebraicity of normal analytic compactifications of C^2
with one irreducible curve at infinity, Algebra & Number Theory 10 (2016),
1639-1682. Theorem 3.17(4), Definition 3.20, Proposition 3.21, printed
pp.1651-1652. Primary PDF and both theorem-page images inspected:
https://msp.org/ant/2016/10-8/ant-v10-n8-p02-p.pdf

[M17] P. Mondal, How to Determine the Sign of a Valuation on C[x,y],
Michigan Math. J. 66 (2017), 227-244. Theorem 1.4(1), printed p.229.
Primary text and theorem-page image inspected:
https://pinakimondal.org/papers/mmj.pdf

Read depth is the exact imported statements and adapter, not a fresh
independent reconstruction of either published proof. No priority claim over
classical key-polynomial/valuation theory is made. The new contribution of
this packet is the extremal-gcd source exclusion and its precise residual.
