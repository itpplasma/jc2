# Independent Sol review: full initial-field control

2 October 2026. PASS for the exact weakened inference; explicitly NON-KELLER.
Fresh independent derivations below. No actual-source exclusion or promotion.

## Frozen review input

Author: `research/jobs/B0/sol-global-adversarial-20261002/sol-20261002-initial-field-control.md`.
Author SHA-256 `31158e5b7089072aa7ca566dafe5e3504c5b361a369bb526772ed432623d7df5`.
Author base `a85f42fba21617d29fa86724766b9cb65f26665a`, author-time full
tracked patch empty, SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Review base is the SAME commit; review-time full `git diff --binary HEAD`
SHA-256 is `e5de5a6a42819fb57ba2a667b210a5913abbb87c391ff2d64f28d3eb3c8050c1`.
The latter patch was saved at `/tmp/jc2-initial-field-independent.patch`.
These are distinct time-stamped input states; the author hash stayed unchanged.
Read public `proof_context.py status`, lead-synthesis, controller-paths B0,
b0-path and mathematical contract before reviewing. Their hashes are below.

## Exact quantifier and independent initial-algebra proof

For EVERY integer b>=2 and EVERY 2<=n<=2b, over C set

    M=x^(b+1)y^b, P=M+x^n, Q=xy,
    R=C[P,Q], K=Frac R, L=C(x,y).

The filtration is ordinary total degree inherited from C[x,y]. Since
2b+1>n, the top of P is M. For each polynomial sum
sum_ij c_ij P^i Q^j, its summand's top monomial has exponent pair
((b+1)i+j,bi+j), and degree (2b+1)i+2j. The exponent-pair map is injective:
subtracting its two coordinates recovers i, and then j is recovered.
Thus maximal-degree terms cannot cancel, INCLUDING weighted-degree ties.
Every initial form belongs to C[M,xy], and M,xy themselves are initial
forms of P,Q. The full embedded initial algebra is therefore EXACTLY

    gr R=C[M,xy].

The same independence proves P,Q algebraically independent. Writing t=xy,
M=x t^b gives x=M/t^b and y=t^(b+1)/M in its fraction field. Hence
Frac(gr R)=L. This is h=1, p=b+1,q=b and p-q=1, not a source adapter.

## Independent generic-degree proof

L=C(t)(x) and P=x^n+t^b x. Put F=C(t). The equation
x^n=P-t^b x shows that 1,x,...,x^(n-1) span F(x) over F(P).
To prove independence, suppose sum_(i=0)^(n-1) a_i(P)x^i=0. Clearing
nonzero denominators makes all a_i polynomials in P. Expand them and
replace P by x^n+t^b x. For each nonzero coefficient indexed by (i,j),
the leading x-degree is n*j+i. These degrees are distinct because
0<=i<n. The largest degree cannot cancel. Thus every coefficient vanishes,
and the n displayed elements are independent. Consequently

    [L:K]=[F(x):F(P)]=n.

This proof is independent of the author's irreducibility argument and uses
no modular specialization, selected b,n, or computational cutoff.
Choosing n=2b gives unbounded degree with h=p-q=1 fixed.

## Independent ordinary-infinity valuation and all-root scope

Let v0=-ordinary degree on L, normalized to group Z, with residue field
C(x/y). Its restriction to K has values v0(P)=-(2b+1),v0(Q)=-2.
Their gcd is 1, so e0=1. Moreover the actual rational function

    P^2/Q^(2b+1)

has value zero and residue M^2/(xy)^(2b+1)=x/y. Thus the restricted
residue field contains the ENTIRE residue field C(x/y), giving f0=1.
This uses actual K functions and their leading residues, not replacement
of K by Frac(gr R). Therefore e0*f0=1 while [L:K]=n>1.

Over the normalized w=v0|K, the polynomial X^n+Q^b X-P has lower Newton
polygon vertices (0,-(2b+1)),(1,-2b),(n,0). Slopes are 1 and
2b/(n-1)>1. Thus one root has w-value -1, and the remaining n-1 roots
in an algebraic closure of the completed base have value -2b/(n-1).
They require additional extensions, with indices and conjugacies retained;
this is NOT a claim of n-1 distinct valuations.
Since y=Q/x, on those additional roots

    w(x)=-2b/(n-1), w(y)=-2+2b/(n-1).

For n<=b, y has positive value; for n=b+1 it has value zero. These are
mixed extensions. For n>=b+2, y has negative value, so there are additional
BOTH-polar extensions. In particular the whole quantified control family
cannot inherit a unique-both-polar premise. The author does not claim that
premise. For n>b+1 its lower x^n term also lacks a strict northeast
coordinatewise gap, although its total-degree gap is retained.

## Keller/source boundary and verdict

Independent differentiation gives

    J(P,Q)=((b+1)-b)M+n x^n=M+n x^n,

nonconstant for every allowed b,n. This is a WHOLE C^2 polynomial control,
but it is NOT Keller, NOT a literal all-Phi source, and NOT a contradiction
to a theorem retaining either of those joint hypotheses. Its Q top xy is
not silently substituted for an actual source's specified top or rectangle.

PASS: full exact initial algebra + h=1 + p-q=1 + full initial fraction
field + polynomial whole-plane map do NOT imply mu<=p-q, even with
reviewed e0=f0=1. No part of the remaining actual-source all-Phi or
constant-J producer is refuted. The first missing producer is an actual-source
bound/exclusion for ALL remaining extensions or a legal terminating reduction.
A hypothesis excluding only mixed extensions would also leave the both-polar
part of this non-Keller family untouched. Existing terminal inverse consumers
survive if their own source-faithful degree/properness premise is supplied.

## Additional read-input hashes

```
d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2  docs/agent/rules.md
9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5  docs/agent/mathematical-contract.md
ed1567e473da853c2a3f2a7238847050b8a93c730579e583b59b5881f4a505d5  research/coord-20260926/proof-paths/controller-paths.md
ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae  research/coord-20260926/proof-paths/b0-path.md
3604ef49df23f068a1067ba85ea135d8a9420d7dcef16798e6705010a70343ad  research/jobs/B0/sol-global-descent-20261002/all-valuations.md
```
