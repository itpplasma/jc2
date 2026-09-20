# Independent Luna review: D0 balanced three-layer no-mate packet

20 September 2026. **PASS, with the explicit B_n scope below.** This is a
fresh proof audit of `02-balanced-three-layer-no-mate.md`, its D0/01
halfspace/decoder context, and the directly cited original-plane decoder
review. It does not edit `PLAN.md`, `docs/proof-graph.yaml`, or
`docs/route-ledger.md`, and it makes no universal Keller or JC2 claim.

## Frozen inputs

The worktree was clean at the freeze. The exact synchronized base was

    origin/main = main@33a38cdbc37166321b371a668c277231a94923b1

The reviewed packet and its mathematical/decoder context have these
SHA-256 hashes:

| input | SHA-256 |
|---|---|
| `research/frontier-parallel-20260920/D0/02-balanced-three-layer-no-mate.md` | `29ab76daa6b62708f3006fa6fe73a930591d41f5f8d37b99bd07022d55f7539b` |
| `research/frontier-parallel-20260920/D0/01-two-layer-critical-algebra.md` | `d41beb8a191f20aded136b50f5756bfc48ee2e1e728e5371c7fc36a1976dc5af` |
| `research/frontier-parallel-20260920/D0/02-two-layer-critical-algebra-luna-review.md` | `e69db1972ffb4cc38f7291adbf98febf720ba3adad31aefe77a61840ef3ca2fb` |
| `research/general-pq-carry-20260911/r14/c0-terminal-contract/review-late-constructors.md` | `35a7f5bef0df8a9331be682414a506d59e535a3b58ef27480d5a6b4c27e5df83` |
| `research/frontier-parallel-20260920/D0/04-maximal-native-ring-and-pseudoplane-lift.md` (decoder-scope context only) | `da14d9c7dd9c79e67a54eb7f2514bdd0d6d8524804106244645221822c8a9f61` |
| `research/frontier-parallel-20260920/D0/05-integration-and-review-contract.md` (scope context only) | `9c2bc1c7f449aff1a4a0a2b6fb0dd8133ee7e0e680334b9227c6a4066bedca92` |
| `docs/proof-graph.yaml` (scope read only) | `3c846319fbf3162aff43df08a9ded785689eb5a246c6e90d57b73b88baf8141a` |

The packet names no executable checker. I ran an ephemeral exact SymPy
replay (Python 3.14.6, SymPy 1.14.0), without writing a checker artifact:

    python3 - <<'PY'
    import sympy as s
    x,y,w,zeta=s.symbols('x y w zeta')
    for n in range(2,7):
        D=1+x**n*y; q=x*D; W=D**n
        R=sum(s.binomial(n,j)*x**(n*(j-1))*y**j for j in range(1,n+1))
        J=lambda A,B:s.det(s.Matrix([[s.diff(A,x),s.diff(A,y)],
                                      [s.diff(B,x),s.diff(B,y)]]))
        assert s.expand(q**n*R-W*(W-1))==0
        assert s.expand(J(q,W)-n*q**n)==0
        assert s.expand(J(q,R)-n*(2*W-1))==0
        assert s.expand(J(W,R)-n**2*R*q**(n-1))==0
    H=w**2*(w-1)**6; K=w**5+2
    Lam=s.expand((24*w-6)*K+20*w**5*(w-1))
    assert s.gcd(Lam,H*K)==1 and s.degree(Lam,w)==6
    f=w*(w-1)**3; zp=s.diff(f,w)/(2*zeta)
    E=-2*w*(w-1)/zeta
    num=s.together(s.diff(E,w)+s.diff(E,zeta)*zp-1/zeta).as_numer_denom()[0]
    assert s.rem(s.Poly(s.expand(num),zeta),
                 s.Poly(zeta**2-f,zeta)).as_expr()==0
    print('decoder n=2..6: PASS')
    print('Lambda=',Lam,'gcd=1 degree=',s.degree(Lam,w))
    print('endpoint derivative remainder=0')
    PY

The exact results were

    n=2,3,4,5,6: decoder relation and all three Jacobians PASS
    sample Lambda = 44*w^6 - 26*w^5 + 48*w - 12
    gcd(Lambda, H*K) = 1; degree Lambda = 6
    endpoint-primitive derivative remainder = 0

These finite checks verify displayed identities only; they are not evidence
for the quantified theorem or for an unrestricted source adapter.

## Literal hypotheses and scope

The audited ring is exactly

    B_n = C[q,w,r]/(q^n*r-w*(w-1)),       n >= 2,

with weights `wt(q)=1`, `wt(w)=0`, `wt(r)=-n` and bracket

    {q,w}=q^n,  {q,r}=2*w-1,  {w,r}=n*r*q^(n-1).

The balanced family is, literally,

    F = q^(-a)*H(w) + C(w) + q^b*K(w),

where `a,b>=1`, `H,K` are nonzero polynomials, `C` is arbitrary, and
`T^ceil(a/n)` divides `H`, with `T=w*(w-1)`. The packet's no-mate theorem
for the three-layer family is proved by a two-layer theorem plus the two
boundary-origin branches; its stronger eliminant theorem has additional
congruence hypotheses (5). The notation `q^(-a)*H` is a B_n element, not a
localized candidate.

This scope is narrower than the maximal native source ring in D0/04. In
particular, the native polynomial `u=x^n=q^n/w` is not regular on B_n, and
the B_n exclusion cannot be copied to `R_n` without a new proof.

## 1. Weight membership and the halfspace lemma

In `B_n[q^(-1)]=C[q,q^(-1),w]`, one has `r=q^(-n)T`. The free
`C[T]`-basis `1,w` of `C[w]` gives, for every integer weight `k`,

    q^k*A(w) in B_n  iff  T^max(0,ceil(-k/n)) divides A(w).

Indeed a monomial `q^i*r^j*w^epsilon` has localized form
`q^(i-n*j)*T^j*w^epsilon`; the least possible `j` is
`max(0,ceil(-k/n))`, and the `1,w` basis prevents cancellation of that
factor. Thus the negative layer in the theorem is genuinely polynomial.

The packet's Lemma W is valid. If a nonconstant coordinate `F` of a pair
with `{F,G}=kappa!=0` has only nonnegative weights, remove its scalar part
and let `k` be its least weight. A mate cannot also have only nonnegative
weights: every nonzero lowest bracket row then has positive weight. If the
mate has least weight `ell<0`, its coefficient `K` is divisible by `T` and
has degree at least two. The unique lowest row is

    k*H*K' - ell*H'*K.

For `k>0` its leading multiplier is
`k*deg(K)-ell*deg(H)>0`; for `k=0` it is `-ell*H'*K`. Both are nonzero,
and the row cannot be a nonzero constant bracket at its nonzero weight.

The nonpositive half is also correct. If both coordinates have only
nonpositive weights, evaluate at `p_0=(0,0,0)`: the only nonzero Poisson
entry there is `{q,r}=-1`, but a nonpositive-weight polynomial has no
q-linear term with nonzero value at `p_0`, so the bracket vanishes. If the
mate has a positive highest weight `ell`, while `F` has highest weight
`k<=0`, the unique highest row is

    k*H*K' - ell*H'*K.

For `k<0`, membership gives `deg(H)>=2` and the leading multiplier is
strictly negative; for `k=0`, `-ell*H'*K` is nonzero at strictly positive
weight (it may be constant as a polynomial, which does not affect the
weight contradiction). Hence no halfspace coordinate is possible. This
reconstructs W without ordering complex coefficients.

## 2. The finite end descents P1 and NS

For maximum positive weight exactly one, let the top terms be `q*K` and
`q^d*L`, where Lemma W gives `d>=1`. The top bracket row has weight `d+n`
and therefore must vanish:

    K*L' - d*K'*L = 0.

Thus `(L/K^d)'=0`, so `L=lambda*K^d`. The global polynomial shear
`G -> G-lambda*F^d` preserves the bracket and strictly lowers the positive
integer maximum weight of `G`. Lemma W prevents the process from ending at
nonpositive maximum weight, so finite integer descent proves P1. No formal
inverse or non-polynomial target change is used.

For minimum weight `-a`, with `a>=n-1`, and a root of the bottom coefficient
`H` of multiplicity `h` satisfying `gcd(a,h)=1`, let the mate have bottom
depth `c`. The lowest bracket weight

    n-1-a-c < 0

has coefficient

    -a*H*E' + c*H'*E = 0.

At the selected root, the order equation is `a*ord(E)=c*h`; hence `a|c`.
Writing `c=m*a` gives `(E/H^m)'=0`, so `E=lambda*H^m`. The polynomial
shear `G -> G-lambda*F^m` strictly decreases the positive bottom depth.
The same guard `a>=n-1` remains true because `F` is unchanged, and Lemma W
prevents termination. This proves NS, including the simple-root case used
in BT. The coprime-root condition is genuinely needed; a proper-power
bottom is not silently put into this lemma.

## 3. BT and the two boundary origins

If `b=1`, P1 applies directly. Assume `b>=2` and use the two points

    p_e=(q,w,r)=(0,e,0),  e=0,1.

They are smooth points, and the relation has `dw=0` in the cotangent space
there because `2e-1` is nonzero. At either point, a first jet can come only
from a weight-one `q` term or a weight-`-n` `r` term. The `C(w)` term has
zero first jet, and `q^b*K` has zero first jet for `b>=2`.

If `a!=n`, the negative layer has neither of those two weights, so `dF=0`
at both origins. A surface critical point forces `{F,G}=0` for every
polynomial `G`, excluding a nonzero constant. If `a=n`, the negative layer
is `r*H/T`; its `r`-coefficient at `p_e` is `(H/T)(e)`. A zero value at
either origin again gives a critical point. If both values are nonzero,
then `H` has simple roots at `0` and `1`, and NS applies with `a=n`.
This exhausts the literal `a=n`/`a!=n` split, including all repeated,
shared, degree-drop, and constant-profile cases allowed by the hypotheses.

The proof is a B_n proof. In the native decoder, `p_1` is the image of
`(x,y)=(0,0)`, but `p_0` is not in the image; the packet correctly does not
use `p_0` alone as a native witness. Its stronger off-`HK` eliminant branch
uses points with `w!=0,1`, so that distinction causes no gap there.

## 4. Stronger eliminant/congruence branch

On `q*H*K!=0`, put `c=C'` and

    W=b*K*H' + a*H*K'.

The critical equations are exactly

    q^(a+b) = a*H/(b*K),
    W + b*K*c*q^a = 0.

Let `g=gcd(a,b)`, `alpha=a/g`, `beta=b/g`, and `s=alpha+beta`. Eliminating
`q` gives the reduced-exponent polynomial

    R = W^s - (-1)^s*a^alpha*b^beta*H^alpha*K^beta*c^s.

The exponent `s`, rather than `a+b`, is correct. Conversely, at a root
outside `HK`, if `c` and `W` are nonzero, the two equations for
`z=q^g`, `z^s=U`, `z^alpha=V`, are compatible exactly when
`U^alpha=V^s`; `gcd(alpha,s)=1` then supplies `z`, followed by a `g`th root
for `q`. If `c=0` at such a root, `R=0` forces `W=0`, and the second critical
equation already holds. Thus no zero stratum was divided out.

Let `h_i,k_i` be the multiplicities of a distinct root of `HK`, and let
`M=deg(H), N=deg(K), t=#roots(HK)`. At that root,

    ord(W)=h_i+k_i-1,

because the leading multiplier is `b*h_i+a*k_i`, a nonzero positive
integer. Cancellation in `R` at that root would require

    beta*h_i + alpha*k_i = s*(1+ord_i(c)),

which modulo `s` is equivalent to `h_i=k_i (mod s)`. Hypothesis (5)
excludes it, so `ord_i(R)<=s*(h_i+k_i-1)`. At infinity,
`deg(W)=M+N-1` with nonzero leading multiplier `bM+aN`; cancellation would
require `M=N (mod s)`, excluded by (5). Hence

    deg(R)>=s*(M+N-1),
    sum_i ord_i(R)<=s*(M+N-t).

The difference forces at least `s*(t-1)>0` zeros away from `HK`. If `c` is
identically zero, `R=W^s` and the same degree/order conclusion is direct.
Each off-`HK` zero gives an actual critical point by the compatibility
argument. Common roots and repeated roots are retained whenever they satisfy
the stated congruences; no squarefreeness is being smuggled in.

For the displayed `(n,a,b)=(2,4,3)` example, `t=s=7`, the root differences
are `2,6,-1,-1,-1,-1,-1`, and `M-N=3`; all congruences hold. The lower
bound is therefore `7*(7-1)=42`, for arbitrary `C`, not a finite-degree
sample.

## 5. Native decoder and exact scope of the stronger conclusion

The directly reviewed decoder is

    D=1+x^n*y,  q=x*D,  w=D^n,
    r=sum_(j=1)^n binom(n,j)*x^(n*(j-1))*y^j.

The polynomial identities and Jacobians in the frozen decoder review give

    J_xy(A(phi_n)/n,B(phi_n))={A,B}(phi_n).

For an eliminant critical point `(q_0,w_0,T(w_0)/q_0^n)` with
`q_0*H(w_0)*K(w_0)!=0`, choose `D_0^n=w_0` and set

    x_0=q_0/D_0,
    y_0=(D_0-1)*D_0^n/q_0^n.

Since `w_0!=0,1`, all denominators are nonzero; these are genuine finite
native points and there are `n` distinct choices of `D_0`. Moreover
`J_xy(q,w)=n*q^n!=0` there, so `(q,w)` are local coordinates and
`d(F(phi_n)/n)=0`. Consequently `J_xy(P,Q)=0` for every polynomial native
`Q`, whether or not `Q` descends from B_n. This establishes the packet's
stronger native exclusion on the congruence subfamily.

The endpoint identity in the sample is only an endpoint exactness control;
it is not used to prove the no-mate theorem. The B_n conclusion itself is
also stronger than a descended-mate conclusion in the critical branches,
but outside those branches the theorem does not silently rule out native
mates unless the explicit lift is available.

## Verdict and proof boundary

`VERDICT: PASS` **within the quantified B_n theorem and the separately
hypothesized eliminant/native subfamily.** No unsupported load-bearing
bridge remains inside those statements.

`REVIEWED SCOPE:` exact B_n membership; Lemma W; P1 and NS with their
guards; both boundary-origin first jets; the full arbitrary-profile BT
theorem; the reduced-gcd eliminant and congruence/count argument; the
displayed sample; and the finite native decoder lift for off-`HK` critical
points.

`FIRST BAD BRIDGE:` the first unsupported implication toward a universal
Keller/JC2 conclusion is a legal adapter from an arbitrary polynomial Keller
source (or arbitrary minimal RNS coordinate) to this particular B_n decoder
and to the one-negative/one-positive family. No such factorization or normal
form is proved. The larger native ring `R_n` in D0/04 makes this boundary
explicit rather than repairing it.

`CONDITIONAL SUFFIX THAT SURVIVES:` every literal balanced B_n coordinate
`q^(-a)H+C+q^bK` satisfying the stated divisibility has no polynomial
constant-bracket mate; under (5), its native pullback has no polynomial
Jacobian mate of any degree; and every nonzero constant linear combination
of a hypothetical B_n bracket-one pair must leave this family.

`UNNECESSARY DEPENDENCIES:` no literature theorem, R_n result, or universal
source classification is needed for the audited B_n algebra. The D0/01
review and decoder review are context/identity provenance, not a license to
transfer the conclusion to a larger ring.

`NON-CLAIMS:` no exclusion of two-negative/one-positive or
one-negative/two-positive profiles; no exclusion of arbitrary three-layer
families outside the displayed profile; no exclusion in `R_n`; no rational-
mate obstruction; no arbitrary-source adapter; no polynomial inverse,
Poisson counterexample, or JC2 conclusion.

`REOPENING CONDITION:` prove a source-preserving adapter/normal form covering
the omitted weight profiles, or supply a separate no-mate mechanism in the
larger native ring. Any such extension must retain the exact source
polynomiality and all boundary strata; increasing only the degrees of `H`,
`K`, or `C` does not reopen this packet.

No PLAN, proof-graph, or route-ledger file was edited.
