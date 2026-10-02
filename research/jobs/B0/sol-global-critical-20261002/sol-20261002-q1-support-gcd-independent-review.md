# Independent q=1 support-gcd narrowing

2 October 2026. Independent worker proof from the accepted source adapter;
controller owns strategy and promotion. Verdict: ACCEPT the scoped narrowing
below. No full-pair finite-support candidate was frozen for this review.

## Exact source and frozen inputs

ONE actual arbitrary polynomial Keller pair in the complete closed q=1
rectangles `(rgp,rg),(sgp,sg)`, with `p>=2,g>=3`, coprime `1<r<s`,
`d=rg,e=sg`, and nonzero constant Jacobian `kappa`. After the admitted
y translation, retain the complete monic edge polynomial `A`, degree `gp`,
every finite root, the chosen x-infinity branch `a^g=A, a~x^p`, and the
repaired pure-X boundary. No minimal cyclic-degree assumption is added.

Freeze base `a85f42fba21617d29fa86724766b9cb65f26665a`.
Full staged plus unstaged binary HEAD diff SHA256:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Exact copied inputs and the patch are preserved at
`/var/folders/l3/rxm2y4_d3gq1p8kqg20nlz340000gn/T/jc2-q1-finite-independent-_55oakw0/`.
The manifest is `freeze.json`; the public job output is `job.txt`.

Input hashes:

- Untracked `sol-source-adapter.md`:
  `6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4`.
- Untracked `sol-source-audit.md`:
  `d8014f429b44ec7b6b3e8d570d5c90f05b775355b357a570ad83dfa5557e3152`.
- `docs/agent/rules.md`:
  `d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2`.
- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- Public job `B0/q1-whole-source-sol-20261002/coupled-adapter`:
  `e0bc7a66ecbc27d41d054cf917f8a5871ba5acf480039ac399839722dd07d482`.

The adapter supplies the actual polynomial `B=B_edge` and ONE finite
constant Laurent polynomial

    Phi(T)=sum_(j=1-d)^e c_j*T^j,
    g*A*B'-A'*B=-(g*kappa/d)*A,
    c_(1-d)=b_infinity=lim_(x->infinity) B/a.           (1)

The pure-X boundary is not replaced by its constant value.

## Independent root and degree proof

**Claim.** If A has at least two distinct finite roots, then

    deg B=p, b_infinity!=0, c_(1-d)!=0,
    gcd(d,{j in Z : c_j!=0})=1.                        (2)

Fix EVERY root alpha of A and let its multiplicity be k>=1. Write
`t=x-alpha`, `A=t^k*u` with `u(0)!=0`. If B did not vanish there, the
left side of (1) would have a nonzero term of order k-1, whereas its
right side has order k. Thus B vanishes. If its order were m>1, the
left side would have order at least k+m-1>k, again impossible. Hence
B has a simple zero at alpha. The coefficient of order k is

    (g-k)*u(0)*B'(alpha)=-(g*kappa/d)*u(0).

Therefore k!=g and `B'(alpha)=-g*kappa/[d*(g-k)]`. This verifies the
root constraint at each root without deleting any branch or root.

Two distinct A-roots give two distinct B-roots, so n=deg B>=2.
Since A is monic of degree gp and B has leading coefficient lambda!=0,
the prospective highest term of the left side of (1) is

    g*(n-p)*lambda*x^(gp+n-1).

If n!=p this is nonzero and its degree exceeds gp, the degree of the
right side. Thus n=p. At the chosen infinity branch `a~x^p`, (1) gives
`b_infinity=lambda!=0`. The actual-source critical coefficient is then
nonzero. Any common divisor of d and ALL exponents in Phi's support
divides 1-d as well, so it divides `d+(1-d)=1`. This proves (2).

The conclusion is invariant under allowed root phases: the critical
constant is multiplied by a nonzero scalar. It does not identify the
minimal edge extension degree `g/gcd(g,{k_alpha})` with g or with mu.

## Single-root boundary and explicit control

The multi-root hypothesis is necessary for this proof. If
`A=(x-alpha)^(gp)`, direct solution of (1) gives exactly

    B=lambda*(x-alpha)^p
       + kappa/[d*(p-1)]*(x-alpha).

The first term may be absent, giving deg B=1 and b_infinity=0. Thus
the edge ODE alone does not force a nonzero critical constant there.
This is an edge-row statement, not a construction of a Keller pair.

Conversely the retained multi-root control
`g=3,p=2,A=x*(x-1)^5,B=kappa*x*(x-1)/(2r)` satisfies (1) with d=3r,
has deg B=p and b_infinity=kappa/(2r)!=0. It validates the scope
boundary; it is not used to infer existence of an actual source.

## Independent full finite-row identity and exact residual

For any actual polynomial pair write every row, including its constant
row, as

    P=sum_(i=0)^d A_i(x)*y^(d-i),
    Q=sum_(j=0)^e B_j(x)*y^(e-j).

Equating the coefficient of `y^(d+e-k-1)` in `J(P,Q)=kappa` gives,
for EVERY k=0,...,d+e-1,

    sum_(i+j=k) [(e-j)*A_i'*B_j-(d-i)*A_i*B_j']
       =kappa*delta_(k,d+e-1),                         (3)

where `0<=i<=d,0<=j<=e`. The formal possible k=d+e term is zero
because both derivative multipliers vanish. Equation (3) follows
directly by differentiating the original polynomial pair and therefore
is an independent oracle for any later finite-row recurrence.
Its lowest endpoint is

    A_d'*B_(e-1)-A_(d-1)*B_e'=kappa.                  (4)

No finite closure, incompatibility, or sufficiency of first-strip rows
has been proved. Those require the not-yet-frozen full-pair candidate.
The accepted gain is exactly (2): the multi-root branch forces the
formal support gcd to be one. It does NOT imply mu=1, properness,
Hamiltonian N=1, absence of missing primes, or the B0 conductor sign.
The first unsupported bridge would be any implication from this
formal support gcd alone to the original polynomial field degree.

No child, shared-state edit, commit, push, host, cluster, or external
literature operation occurred. The author of this review differs from
the source-adapter author; no final finite-support candidate is reviewed.
