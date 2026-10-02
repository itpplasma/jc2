# Independent source audit: q=1 common root and resonant gap

2 October 2026. Public job B0/q1-whole-source-sol-20261002/coupled-adapter.
Reviewer distinct from the author of sol-source-adapter.md.
VERDICT: ACCEPT the exact source adapter, with branch-phase clarification
below. No substantive invalid bridge found. Root/controller owns promotion.
No downstream key consumer, N=1 theorem or finite-degree exclusion is invoked.

Exact reviewed author SHA256:
6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4.

## Source quantifiers and precise gain

ONE actual polynomial Keller pair with complete closed rectangles
(rgp,rg),(sgp,sg), p>=2,g>=3, coprime 1<r<s, d=rg,e=sg,
J(P,Q)=kappa!=0. After the admitted SOURCE y translation, both top-x rows
are monomials. The complete top-y rows retain A(x)^r,beta*A(x)^s,
A monic of degree gp, every root and every lower polynomial coefficient.
No monomial y-edge, proper power A, minimal cyclic degree g, common Phi,
primitive Hamiltonian or degree cutoff is assumed.

Before: the q>=2 matching proof fails at its first resonant y slot.
After: the actual source gives common rho and finite Phi with cutoff1-d,

    P=M^d*f, f in1+X*C[X,Y], M=x^p*y,
    rho=M*f^(1/d), Phi=sum_(j=1-d)^e c_j*T^j,
    delta=Phi(rho)-Q
      =X^(dp-1)*Y^(d-1)*(S0(X)+XY*G(X,Y)),
    S0(0)=-kappa/[d*(p-1)]!=0,
    c_(1-d)=b_infinity,
    S0=X^(-(dp-1))*(b_infinity*a-B_edge)/A^r.

This is a full-source q=1 adapter and genuine finite compression. Its
weaker pure-X boundary must be retained; no old strict-double-gap consumer
is thereby proved, and no inverse or missing-sheet bound follows.

## 1. Independent source residue, signs and all edge roots

Let a^g=A, choose its x-infinity branch a~x^p, and set E=C(x,a).
The finite coefficient formula B_edge in (5) is rational in x: its binomial
series has coefficient denominators only in the actual A and uses finitely
many rows of original P,Q. As rho^-1=(a*y)^-1*C0 and P_y*dy=d*rho^(d-1)
drho, its residue divided by a extracts exactly the rho exponent1-d.

Differentiate in x and subtract the y-total derivative of
Q*rho^-1*P_x. Mixed and root derivatives cancel; the remaining determinant
is Q_x*P_y-Q_y*P_x=-kappa. The coefficient of y^-1 in rho^-1 is1/a.
Therefore d*b'=-kappa/a, and using a'/a=A'/(gA) gives

    g*A*B_edge'-A'*B_edge=-(g*kappa/d)*A.

At any finite pole of B_edge, its leading multiplier is -g*h-k, h>0,
k>=0, hence cannot vanish. The polynomial conclusion is valid at every
root of A and elsewhere. At a root with multiplicity k, B_edge has a simple
zero, k!=g, and derivative -g*kappa/[d*(g-k)]. Degree comparison yields
deg B_edge<=p. Thus b=B_edge/a has a finite chosen-branch limit b_infinity.

The actual minimal cyclic degree is g/gcd(g,{root multiplicities of A}),
including degree1. Kummer irreducibility uses these multiplicities, not a
chosen generic g-sheet label. E's differential constant field is C because
it is a characteristic-zero one-variable function field over algebraically
closed C. This is sufficient for the coefficient equations; no differential
exactness claim forces a single-root A.

## 2. Common carrier is established BEFORE intersecting supports

The pure top-x row makes f=P/M^d belong to1+X*C[X,Y]. Hence the chosen
rho and ALL its integral powers belong to the actual double Laurent carrier
B=C[[X,Y]][X^-1,Y^-1]. At Y=0, its leading coefficient is exactly the
chosen a because both binomial roots have leading x^p and satisfy the same
root equation. The y-root over E((Y)) therefore equals this common rho
after the x-infinity embedding. No finite-root series evaluation is used.

The unchanged x-coordinate proof is applicable since p>=2: its nontrivial
p-character excludes the integration constant at exponent1-dp, producing
Phi_x and D_x with X-order>=dp-1 and first x-strip C*y^(1-d),
C=-kappa/[d*(p-1)]. This use does not assume the forbidden q>=2 y argument.

In the y expansion the fixed-rho derivative is
-kappa/d*rho^(1-d)*partial_rho y. All coefficients above1-d are constants
and the critical coefficient is the exact b above. The finite expression
D_y=Phi_y^>(rho)-Q is ALREADY in B, independently of its infinite y-tail.
The natural map B into C((X))((Y)) is injective. Under that map the y
expansion says every coefficient below Y-order d-1 vanishes. Therefore
D_y lies in Y^(d-1)*C[[X,Y]][X^-1]. This is legal: it transfers vanishing
of coefficients of a pre-existing joint-carrier element, rather than assuming
an iterated Laurent series has a uniform second-coordinate bound.

As an independent check, normalize z=rho/a. The coefficients of P/a^d
below y^d belong to X*C[[X]], so z=y*(1+XYformal) and its inverse has
coefficients bounded in C[[X]]. All coefficients of Q/a^e in y also belong
to C[[X]]. Substitution produces uniformly bounded normalized z coefficients,
and multiplication by a^e gives X-order>=-ep for the entire series. Thus the
source itself admits a direct uniform-carrier proof as well. The author's
short finite-D_y argument avoids needing that stronger intermediate lemma.

## 3. Independent resonance repair and exact boundary shape

A largest unmatched exponent j>=2-d has leading monomial M^j strictly
inside BOTH bounds X^(dp-1),Y^(d-1). Smaller powers and normalized unit
corrections cannot cancel it. The critical scalar rho^(1-d) already has
Y-order d-1. Thus every coefficient strictly above1-d matches.

The first y-strip of D_x is then (c_(1-d)-b)*a^(1-d). From the exact ODE,

    b=b_infinity+kappa/[d*(p-1)]*x^(1-p)+O(x^-p).

If c_(1-d)!=b_infinity, this strip has X-order dp-p, strictly smaller than
dp-1 because p>=2. The existing source X-support forbids it. This repairs
the resonant equality slot without claiming the old strict-interior test
works there. The critical coefficient is exactly b_infinity.

Now D_x also has Y-order>=d-1, so the two actual support spaces intersect.
Normalize by X^(dp-1)*Y^(d-1). Its X=0 boundary is C, and its Y=0 boundary
is the stated S0(X), with S0(0)=C. Subtracting S0 vanishes on both axes
and hence is divisible by XY. This proves the full displayed shape,
retaining its generally nonconstant S0 and every source coefficient.

## 4. Branch clarification, controls and first remaining gap

The minimal edge Galois group has order m_A, not g or d. Its characters
correctly force constant coefficients above1-d to vanish unless m_A divides
j. They do NOT force the chosen branch limit b_infinity to vanish: taking
an infinity expansion depends on the selected embedding.

For a general root phase eta^d=1, rho_eta=eta*rho and
Phi_eta(T)=Phi(eta^-1*T) preserve the SAME discrepancy. The transformed
edge coefficient is eta*a, satisfying (eta*a)^d=A^r. It satisfies the
particular equation (eta*a)^g=A ONLY if eta^g=1; otherwise it belongs to
a different phase factor of that d-th-root edge equation. This is a scope
clarification, not a failure of the covariance formula: the critical
constant scales by eta^-1, B_edge is invariant, and a^d=A^r keeps the
first strip unchanged. No minimal mu_d action or altered mu is inferred.

The supplied A=x*(x-1)^5, B_edge=kappa*x*(x-1)/(2r), g3,p2 control
satisfies the exact ODE and retains two edge roots. It tests the false
single-power inference only; it is not a full polynomial Keller pair.
The actual source proof does not depend on that control.

No substantive invalid bridge is found in the frozen adapter. The first
unsupported downstream step would replace S0 by C, erase pure-X support,
or invoke the q>=2 consumer without its missing q=1 support adapter.
Marked conductor allocation, legal descent and all four original inverse
identities remain open. No downstream consumer is reviewed or admitted here.

## Frozen inputs

```json
{
  "base": "a85f42fba21617d29fa86724766b9cb65f26665a",
  "captured_utc": "2026-10-02T17:04:55.432596+00:00",
  "author_sha256": "6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4",
  "author_frozen_copy": "/tmp/jc2-q1-source-audit-mjatzd8t/author-candidate.md",
  "patch_path": "/tmp/jc2-q1-source-audit-mjatzd8t/tracked-worktree.patch",
  "patch_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "inputs": {
    "docs/agent/mathematical-contract.md": "9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5",
    "docs/agent/rules.md": "d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2",
    "research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md": "6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/leading-edge-residue-20261001/result.md": "0e8704f84501851d876f32a3ca4340647865282150ee9730f06eb6a759124dfb",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/leading-edge-residue-20261001/review.md": "e9a8df25fe283f1ef30a3344c19bc11d8a584b1d2edbef0350f3df8b58bc6481",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/coupled-gap-primitive-root-20261002/two-infinity-gap.md": "ef3e8842dc56f4fa86f1ac02497413e3a9dc2093ff262fba4bf76d1a6f52e522",
    "/tmp/jc2-q1-source-adapter-sol-20261002/freeze.json": "457802043e090b238c3281ff89a2468af192647dded6282d6f7348cfd9c484e4",
    "/tmp/jc2-q1-source-adapter-sol-20261002/job-input.yaml": "e0bc7a66ecbc27d41d054cf917f8a5871ba5acf480039ac399839722dd07d482",
    "/tmp/jc2-q1-source-adapter-sol-20261002/candidate.patch": "c1f481f8bdb0b7e88a7b5659a0db85614dbaec9d3a73dbdf88d876aebf72fa51"
  },
  "untracked_input_copies": {
    "research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md": "/tmp/jc2-q1-source-audit-mjatzd8t/input-02-sol-source-adapter.md"
  },
  "external_uncommitted_input_copies": {
    "/tmp/jc2-q1-source-adapter-sol-20261002/freeze.json": "/tmp/jc2-q1-source-audit-mjatzd8t/input-06-freeze.json",
    "/tmp/jc2-q1-source-adapter-sol-20261002/job-input.yaml": "/tmp/jc2-q1-source-audit-mjatzd8t/input-07-job-input.yaml",
    "/tmp/jc2-q1-source-adapter-sol-20261002/candidate.patch": "/tmp/jc2-q1-source-audit-mjatzd8t/input-08-candidate.patch"
  }
}
```
