# Independent Astra xhigh review: correction-to-period map

VERDICT: PASS

REVIEWED SCOPE: The single frozen worker-7 result, restricted to the stated
complex, selected q_chart=1, chart exponent 3, beta=s carrier, d>=3,
delta>=2, D>=3, nontrivial connected Kummer field, and multiroot survivors
of first exactness. This review covers the forced differential, its entire
character-T meromorphic exactness quotient, polynomial reduction, dimensions,
infinity splitting, exact source endpoint cancellation, finite membership
corrections, order-two power compatibility, and both displayed differential
controls. It does not certify a full nonzero-Jacobian pair or a source exclusion.

FIRST BAD BRIDGE: None within those claims. The implication from the constructed
membership/order-two corrections to corrections satisfying all higher power
and Jacobian equations is unsupported, but the candidate expressly does not
make it. That remains the first unproved bridge to any full-system conclusion.

REPLACEMENT ARGUMENT: None required. The independent reconstruction below
makes the actual-degree, pole-order, and endpoint details explicit.

## Immutable inputs and method

Reviewed on 2026-09-26 as the requested independent Astra xhigh reviewer.
Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.
The only candidate is the copy in
`/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-period-input/worker-7/`.
SHA-256 values, independently recomputed:

| Input | SHA-256 |
|---|---|
| Parent `review-period-input/freeze.json` | `75c7461a5ed9bfb1fb867bddb52d08c90cf739b1381b70e3c36870c4a716218e` |
| Frozen `result.md` | `aab948249c49b2a56899acc05cb5f447c86fdd366fd14363bc6a4ed131d1461b` |
| Frozen `verify.py` | `0198d3ed4710389d6c165b24a6196bf5f122f02744f126870c4cf47224a6ba5b` |
| Frozen worker `freeze.json` | `23c5bf2135f32cae912bd20a7951f6898944b5b858431d8a8ed4752d22cd5b34` |
| Uncommitted payload patch, frozen recipe | `eae0ef2d3883cac32639548e4f0196d08019de062531c51ff5c9bc9dfaac1812` |
| Assigned `worker-7-scratch/capsule.yaml` | `db945542e15692ffcb568e2a9ca132e7c2de54bc6f0053db9ac1924406d31562` |
| `/home/ert/.codex/skills/proof-audit/SKILL.md` | `76183704f4e0296cb3b0927b09e68fb922d69c0f8bf1e9ef9ec567d395bb0f3d` |

All three packet-file hashes match the parent manifest. The payload digest
was reproduced after checking that both corresponding repository files equal
their frozen copies. All 13 prerequisite hashes in the worker manifest match
their exact base-commit blobs. Concurrent author-level packets were not used
as mathematical premises. Rules and supporting passages actually consulted:

| Repository input | SHA-256 |
|---|---|
| `AGENTS.md` | `97ce23e8f4016960777d2682b1fc53f4d463be27bb1b314d3c2ab28fc13aa440` |
| `research/AGENTS.md` | `69136de0b8f0fc80a2ece2c2c3137f9114fa9744e21f6f45e0ebe2449ea0b83e` |
| `docs/agent/rules.md` | `812e3234086823cfa84d1fa51ab69cf58f2d1e06e36894da446d0f8ca6eebeee` |
| `docs/agent/mathematical-contract.md` | `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5` |
| `research/coord-20260924/queue/w16/strict-residual/result.md` | `22bc4a8f53e8527ce1f03e51f457ff024066246e6080b2a30bfb592742f4fd8f` |
| `research/coord-20260924/queue/w16/two-chart-algebra-pilot/result.md` | `2cbb9272dfadf3ca7923d70f2f5c51206fcdc5785a76df0e3ec120949d24d4b2` |
| `research/jobs/W16/strict-delayed/common-root-network/result.md` | `ef71071760133d0ecb0517e8a8a8a91ffd6420959cdf7d718438dae540194a4a` |
| `research/jobs/W16/strict-source-obstructions/next-kummer-forcing/result.md` | `c95725b85c47b1b4f42b1b0b519159e7a825a0b0189d86341b3e82ea5cf93a4a` |

The applicable contract sections are source/carrier transfer and exact
computation/universalization. The arguments below, not sampled ranks or prior
review verdicts, establish the universal claims.

## 1. Same-array transport and necessary profile bounds

Use p=dh, q=dk, h,k>=2, A0=R^h, B0=R^k, z=1/t, and the same finite
A,B,G throughout. Write ell=hk-h-k to avoid confusing this integer with
the reduction operator. The source identities are

    B^h-A^k=z^D G,
    A_s(wG-zG_z)-(pA-zA_z)G_s=h*kappa*z^delta*B^(h-1),
    delta=w-d*ell-1,   D=dhk-w.

For V=(p-zA_z/A)partial_s+z(A_s/A)partial_z, direct calculation gives
V(xi)=0 for xi=z*A^(-1/p), and

    V(G*A^(-w/p))=-h*kappa*z^delta*B^(h-1)*A^(-w/p-1).

The power identity, with the branch fixed by B0, changes the A exponent to
k(h-1)/h-w/p-1=-(delta+1)/p. Also

    partial_xi(1/z)=-1/[z*xi*(1-z*A_z/(p*A))].

Dividing by V(s) therefore gives exactly the candidate's transport identity,
including its positive prefactor kappa/d. Formal inversion over K gives

    1/z=1/(T*xi)-a/p+T*((p-1)*a^2/(2*p^2)-b/p)*xi+O(xi^2).

Because the remaining power factor is 1+O(xi^D), D>=3 prevents it from
contributing through order delta+2. Thus e_(delta+2)'=(kappa/d)*L1.
All coefficients lie in K: A^(-w/p) has leading coefficient T^(-w),
and z(xi) lies in K[[xi]]. Nonzero kappa makes exactness necessary.
Holding A0,A1 fixed changes the differential by -T*Delta A2/(p*R^h) ds.
This uses E itself; no unjustified logarithmic simplification at delta=2 occurs.

The needed profile restriction can be derived independently of a complete
classification. If ds/T is exact, character projection gives a primitive
H/T with rational H satisfying H'-(R'/(dR))*H=1. A pole of order j>=1
at a root of multiplicity r has nonzero multiplier -j-r/d; poles elsewhere
also cannot occur. Hence H is polynomial, and the equation forces H to
vanish at every distinct root. For n>=2, deg H>=n>=2, so its highest
coefficient must cancel: deg H=M/d. With M<=3d this gives M=md,
m in {2,3}, n<=m. These are necessary bounds, not a claim that every such
root configuration passes first exactness.

## 2. Actual Kummer degree and the full meromorphic quotient

Write R=c*product(s-a_i)^r_i with distinct a_i, and g=gcd(d,r_1,...,r_n).
On a connected component, e=[K:C(s)]=d/g and T^e is a nonzero constant
times product(s-a_i)^(r_i/g). Here nonpower means T is not rational,
equivalently e>1; being a smaller proper power is allowed. The actual
cyclic group has order e and acts by T -> zeta_e*T. Its T-character
eigenspace is T*C(s), equally (T/R)*C(s). No degree-d connected-cover
assumption is made.

Let Acal=C[s,R^(-1)], alpha=-(d-1)/d, eta=(T/R)ds, and
 nabla(g)=g'+alpha*(R'/R)*g. At ordinary finite points, T/R is a unit
and the cover is unramified. Therefore the character-T forms with poles
only over the roots and infinity are exactly eta*Acal. If such a form
has a meromorphic primitive, projection to the actual character preserves
its derivative. A primitive cannot have a pole at another point: in
characteristic zero differentiation raises the order of a pole by one.
Consequently its projection is (T/R)*g with g in Acal, and

    d((T/R)*g)=eta*nabla(g).

This proves the first quotient, including finite residues and periods.
To reduce it polynomially, at a root of multiplicity r a pole of order
j>=2 in a coefficient f can be removed by g with pole order j-1:
the leading multiplier is -(j-1)+alpha*r<0. Such a subtraction introduces
at most simple poles at the other roots. After removing all higher poles,
choose one polynomial g with prescribed values g(a_i) so that
alpha*r_i*g(a_i) matches each remaining simple-pole coefficient.
Interpolation is valid for every distinct-root configuration. This removes
all simple poles, proving that every class has a polynomial representative.

Conversely, if nabla(g) is polynomial, a pole of g of order j>=1 at a
root has multiplier -j+alpha*r<0, so none can cancel. Thus g is polynomial;
the simple-pole coefficient alpha*r_i*g(a_i) forces g(a_i)=0. With monic
F=product(s-a_i), g=F*H and

    nabla(F*H)=F*H'+(F'+alpha*F*R'/R)*H=L(H).

This proves, as vector spaces via the induced inclusion,
Acal/nabla(Acal) = C[s]/L(C[s]). Integer local exponents, partially
unramified finite fibres, and e<d introduce no missing cancellation cases.

## 3. Dimension, resonance, and every infinity point

Put N=m(d-1)-1 and r0=m(d-1)-n. Since F is monic,

    L(s^r)=(r-r0)*s^(r+n-1)+lower terms.

At r=r0 the displayed term vanishes; this resonance must be retained.
The map L is injective: L(H)=0 implies (T/R)*F*H is constant; a nonzero
H would make T rational. Every degree above N is eliminated using the
unique monomial with r=degree-n+1>r0. Conversely a polynomial H of degree
greater than r0 has L(H) of degree greater than N, with nonzero leading
coefficient. Hence precisely

    C[s]/L(C[s]) = C[s]_(<=N)/L(C[s]_(<=r0)),
    dim = (N+1)-(r0+1)=n-1.

This argument accounts for the exceptional leading cancellation at r0;
it does not assume maximal rank on a generic parameter set.

Since M=md, a dth root of R has a Laurent expansion c_j*s^m*(1+O(1/s))
at infinity. The actual degree-e cover has e unramified infinity points,
with c_j differing by the actual character. Thus
eta=c'_j*s^(-N-1)*(1+O(1/s))ds there. For f of degree <=N,
the residue vector is its degree-N coefficient times (-c'_j)_j. This is
a nonzero one-dimensional character vector. Representatives of degree
<=N-1 have zero infinity residues, and all exact forms have zero residues.
The kernel therefore has dimension n-2. Because r0>=1 throughout the
declared profiles, L(s^(r0-1)) has degree N-1 with coefficient -1;
subtracting its multiple gives a representative of degree <=N-2.

Every preceding step depends only on positive multiplicities, distinctness,
and e>1. It holds separately on every allowed distinct-root stratum, with
no exceptional root locations. A collision is handled by recomputing the
multiplicities and n; a resulting one-root or rational-T profile is outside
the reviewed claim. Finite residue coordinates, where present, remain in
the quotient; the zero-infinity part need not consist solely of periods.

## 4. Exact membership rows force the M=3d cancellation

For the source polynomial P=sum A_i(s)*t^(p-i), substitute
s=1/u and t=u^3*c-u^2. The exact coefficient of c^j is

    H_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
                              *u^(2*ell+j)*A_(p-ell)(1/u).

The two relevant coefficients are, without omitted summands,

    H_(p-1)=u^(3p-1)*(s^2*A1-p*A0)|_(s=1/u),
    H_(p-2)=u^(3p-2)*(s^4*A2-(p-1)*s^2*A1+binom(p,2)*A0)|_(s=1/u).

Their polynomiality proves exactly the two degree bounds in the candidate.
When M=3d, deg A0=3p. Dividing the first bound by A0 gives
a=p/s^2+O(s^-3); dividing the second and using the first gives
b=binom(p,2)/s^4+O(s^-5). The leading term in
(p-1)*a^2/(2*p^2)-b/p is (p-1)/(2*s^4)-(p-1)/(2*s^4)=0.
Thus L1=O(s^-2) at every infinity point, since T=O(s^3).
In the local coordinate 1/s this means omega is regular, not just
residue-free. For n=2 its class is consequently zero in the full quotient,
so exactness follows, including every finite point and every period.

## 5. Complete finite membership lifts and the exact compatibility limit

Here I=C[s,t] intersect C[u,c]=C[t,st,s^2*t,c], c=s^3*t+s.
Each generator is polynomial in both charts: t=u^3*c-u^2,
st=u^2*c-u, and s^2*t=u*c-1. For r>=1 and a=3q+b<=3r,
0<=b<3, the proposed lift is in I: if q<r,
c^q*s^b*t^(r-q)=c^q*(s^b*t)*t^(r-q-1); if q=r then b=0
and it is c^r. In each case its t-degree is r and top coefficient s^a.
Extending linearly defines L_r(f). Distinct leading monomials cannot cancel
unless f=0, for which the lift is zero.

Take C0=L_d(R), V=L_(d-2)(S), with deg S<=3(d-2). For S nonzero,

    Delta P=h*C0^(h-1)*V,   Delta Q=k*C0^(k-1)*V

have t-degrees p-2,q-2 and top coefficients h*R^(h-1)*S,
k*R^(k-1)*S. They are finite source polynomials in I, including at the
retained source line and both chart endpoints. Addition therefore preserves
every membership row. A0,A1,B0,B1 stay fixed. The change in the order-two
coefficient of B^h-A^k is exactly

    h*R^(k*(h-1))*k*R^(k-1)*S
      - k*R^(h*(k-1))*h*R^(h-1)*S = 0.

Both terms equal hk*R^(hk-1)*S, and any product of two corrections starts
at z^4. Thus this is finite order-two compatibility, not merely tangent
compatibility. Linear terms at higher orders can already fail; the
construction need not preserve D, w, G, or any higher power/Jacobian row.

Its differential image is exactly -(1/d)*S*eta. For M=2d, n=2 and
3d-6>=N=2d-3, including d=3; hence these corrections span the entire
one-dimensional quotient. For M=3d the degree bound is N-2, exactly the
representative bound established above, so their image is the whole
zero-infinity subspace of dimension n-2. This proves surjectivity for all
the declared strata without a sampled-rank extrapolation.

## 6. Independent control interpretation

For R=s^(d+1)*(s-1)^(d-1), the actual degree is d and
s=(1-v^d)^(-1), T=s^2*v^(d-1) parametrize the connected curve. Direct
substitution gives, for S=s^(2d-3), S*eta=d*v^(-a)/(1-v^d)dv,
a=(d-1)(d-2). At v=1 its residue is -1. Replacing S by s^(2d-4)
gives d*v^(-a)dv=d(d*v^(1-a)/(1-a)); a>=2 for d>=3.
Thus the positive and negative residue controls are valid uniformly.

For d=4, R=s*(s-5)^2*(s-2)^9, U=T/(s-2)^2 satisfies
U^4=s*(s-5)^2*(s-2), of actual degree four. The first filter passes:
H=(2/15)*s*(s-5)*(s-2) satisfies H'-(R'/(4R))*H=1.
For omega_hol=U ds/[s*(s-5)*(s-2)], the finite local orders are
1+(4-1)-4=0 over s=0,2 and 1+(2-1)-2=0 at both points over s=5.
At all four infinity points the order is -1-2+3=0; elsewhere it is
regular and nonzero. Riemann-Hurwitz gives 2g-2=-8+(3+2+3)=0,
so g=1. A meromorphic primitive of this nonzero holomorphic differential
would have no poles, hence would be a constant on the complete curve,
a contradiction. This proves nonexactness without a numerical period test.

Its coefficient relative to eta is S_hol=(s-5)*(s-2)^6, of degree seven.
Here N=8 and r0=6, so L(s^5) has leading term -s^7. Consequently
S=S_hol+L(s^5) has degree <=6 and
S*eta-omega_hol=d((T/R)*F*s^5). The permitted correction realizes
-1/4 times this nonzero period class, while preserving zero infinity
residues. The reduction did not discard the genus-one contribution.

Finally, for a^2=-4/3, (C^3+(3a/2)*C)^2-(C^2+a)^3=C^2-a^3.
For C in I with t-degree d, this control satisfies full membership and
the stated exact power identity, with w=2d. Its Jacobian is identically
zero because both outputs depend on C. It is not a nonzero-kappa source.

## 7. Bounded exact oracle and disposition

Executed the frozen code once, using exactly
`timeout 120s python3 /tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-4/review-period-input/worker-7/verify.py`.
Exit code 0; observed tool duration approximately 0.601 seconds.
All six printed groups passed: d=4,5,7 rational controls; positive-genus
quotient/regular-form controls; the zero-J control; and endpoint mutation.
The code also tests the sign mutation and exact chart substitutions.
No code was altered or additional computational oracle substituted.
These checks support only their explicit instances; Sections 1-6 supply
the universal arguments and the geometric interpretation of those checks.

CONDITIONAL SUFFIX THAT SURVIVES: The candidate's full stated narrowing.
At an affine correction stage whose actual allowed direction space is V,
the class can be cancelled exactly when [-omega] lies in the image of
Delta A2 -> [-T*Delta A2/(p*R^h)ds] restricted to V. The membership
space constructed here is not proved to lie in that actual V. A nonlinear
allowed locus must be used as a locus; its tangent space cannot replace it.

UNNECESSARY DEPENDENCIES: The quotient/dimension argument needs neither
positive genus, first exactness beyond the stated degree profile, a generic
rank computation, nor an actual degree-d cover. The infinity cancellation
uses the two exact P-membership rows alone. The finite lift uses the chart
ring and degree bounds alone. The positive-genus example is a control,
not a premise of surjectivity; concurrent author-level packets are unnecessary.

NON-CLAIMS: No preservation of higher power rows or nonzero Jacobian; no
construction, exclusion, or termination theorem for a complete coefficient
array; no chart admission, q>1 transfer, literal-ring integrality, W16, or
JC2 conclusion. One-root and rational-T profiles, D<=2, and later returns
remain outside this review. Automatic exactness for M=3d,n=2 concerns
this one differential only and does not imply the whole system is solvable.

REOPENING CONDITION: To advance from this passed narrowing to a source
obstruction or existence claim, supply the exact same-array finite
compatibility locus for the higher power and Jacobian equations and prove
its image relative to the forced class, retaining all membership rows.
No source candidate, shared state, or other work was edited; no git writes,
agents, or remote-host operations were used. Only this review was written.
