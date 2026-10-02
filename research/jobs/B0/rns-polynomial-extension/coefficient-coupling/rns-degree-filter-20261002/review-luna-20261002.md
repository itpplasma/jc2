# Independent Luna review: literal RNS degree filter

2 October 2026. Frozen review; no candidate, queue, or proof-graph edits.

VERDICT: PASS

REVIEWED SCOPE:
The exact claim in `result.md`: for an actual pair `P,Q in C[x,y]` with
constant nonzero Jacobian and supports contained in the stated closed rectangles,
nonzero northeast corner coefficients, positive `p,q,g`, `gcd(p,q)=1`, and
coprime `1<r<s`, `g=1` or `2` implies a polynomial inverse. This establishes
that any noninverse literal RNS source satisfying these hypotheses has `g>=3`.
It is a same-source theorem application; no W16 cover or field transfer is used.

FROZEN INPUTS:
Base `70ba71815804c3649a44be6be37e56e8fcd9eea0`; tracked worktree patch SHA256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The candidate, verifier, inherited W16 review, rectangle source, and rectangle
review hashes match `review-input-freeze.json`. The exact v2 primary PDF was
opened at https://arxiv.org/pdf/1810.08202v2 and saved at
`literature/moskowicz-2018-variation-on-magnus-v2.pdf`; its SHA256 is
`4790578517ab09c7b36ce408271489c21fd8b1a6b2a64ee0dd5cb643236227e9`, matching
the inherited W16 review. I checked Theorem 1.1 (printed p. 1), Notation 1.3,
and Theorems 2.6-2.7 (printed p. 5). The inherited W16 review is useful
confirmation of the theorem statements and its own q=1 profile arithmetic; it
does not itself certify this RNS adapter.

FIRST BAD BRIDGE: none.

EVIDENCE — DIRECT ADAPTER:
Write `nP=deg_y(P)=rgq`, `uP=deg_x(lc_y(P))=rgp`, and analogously
`nQ=sgq`, `uQ=sgp`. The corner coefficients and closed rectangles give these
equalities even when lower terms occur on the top or right edges. Since
`gcd(p,q)=gcd(r,s)=1`, Moskowicz's parameters are

    A=gcd(nP,uP)=rg,  C=gcd(nQ,uQ)=sg,
    nP/A=nQ/C=q,  uP/A=uQ/C=p,  gcd(A,C)=g.

Theorem 2.6 applies: `uP*uQ>0`, the two reduced ratios agree, and its
`gcd(A,C) in {1,2}` clause holds for `g=1,2`. This proves the claimed inverse
cases directly on the actual source polynomials. For `q=1`, the partial degrees
are still positive (`rg` and `sg`); no edge or zero-degree exception appears.

EVIDENCE — SOURCE SHEAR:
Choose `ell>1` with `t=p+ell*q` prime, using Dirichlet and `gcd(p,q)=1`.
For `sigma(x,y)=(x,y+x^ell)`, write `F=(P,Q)` and let `F_sigma=F ∘ sigma`.
Every supported monomial `x^i y^j` has top total degree `i+ell*j` after
substitution. On either closed rectangle this
linear form is uniquely maximized at the nonzero northeast corner, including
when other supported terms lie along either upper edge. Thus
`deg(P_sigma)=rg*t` and `deg(Q_sigma)=sg*t`, without cancellation at top
degree. The shear has Jacobian one and a polynomial inverse. The transformed
pair has constant nonzero Jacobian and total-degree gcd `g*t`, which is prime
for `g=1` and twice a prime for `g=2`; Theorem 1.1 makes it an automorphism,
and `F=F_sigma ∘ sigma^{-1}` gives an inverse for the original pair. This
also works at `q=1`. The shear can raise degree; no descent is asserted.

CONDITIONAL SUFFIX THAT SURVIVES:
For `g>=3`, this filter leaves a residual, not a source-existence claim. In the
constructed family `A=rg` and `C=sg` are composite and at least 6, so the
Theorem 2.7 and Theorem 2.6 alternatives `1`, `4`, or prime do not apply; the reduced ratios
are equal, so Theorem 2.4's unequal-ratio hypothesis does not apply; and
Theorem 2.6's gcd clause fails. For the hostile tuple `(p,q,r,s,g)=(5,2,2,3,3)`,
`A=6`, `C=9`, and `gcd(A,C)=3`. The total-degree-gcd criterion in Theorem 1.1
does not enlarge this residual: the shear gives `g*t`, with prime
`t=p+ell*q>=3`, outside `{1,8} union Primes union 2*Primes` when `g>=3`.

The integer `g` here is `gcd(rg,sg)=gcd(u,v)` for the source exponent scale
`u=gp,v=gq`. It is not the generic field degree
`mu=[C(x,y):C(P,Q)]`, nor the Hamiltonian leading exponent `N`. The candidate's
formal slot `d=6,e=9,Phi(T)=beta*T^9+c*T^-5` has `N=d-5=1` and `g=3`; as
stated, this is only a parameter-separation example, not an actual source.

REPLACEMENT ARGUMENT: none needed.

UNNECESSARY DEPENDENCIES:
The direct Theorem 2.6 adapter alone proves the filter. The separate shear
derivation is a valid independent check and uses only Theorem 1.1, Dirichlet,
and the explicit source automorphism.

NON-CLAIMS:
No inverse theorem for a general pair without the literal rectangle and
corner hypotheses; no exclusion or realization of the `g>=3` residual; no
claim about `mu`, Hamiltonian `N`, or JC2 as a whole. The 571 checks in
`verify.py` pass, but are finite regression controls rather than proof of the
unbounded claim.

REOPENING CONDITION:
Any broader exclusion needs a fresh theorem under the exact actual-source
hypotheses that covers part or all of `g>=3`; a formal parameter tuple or a
cover-field analogy alone does not change this review's scope.
