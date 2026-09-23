# Independent Luna review — R5 two singular missing primes

23 September 2026. Fresh review of the frozen author packet. No authority edits.

## Freeze

Reviewed the requested packet at base `b38da7b72875627e20d5d9d277517b6ae9035146`.

- `proof.md` SHA256: `8ddefe706de2ab02de62770d109028569651023304c5586b30f70c0977acb384`
- frozen candidate patch SHA256: `577e9d1328d653a25d18aa2bb3474204e6e0708d0f8a18eb9e41d8b7baa26632`
- Every source/dependency digest recorded in `freeze.json` matches the checkout.
- I read the two-prime/one-singular Luna review, the BB1 multiprime singular proof and scoped review, Theorem R and its Opus review, and the cited Ozsvath--Szabo and Bogomolov--de Oliveira primary papers. The latter's Theorem 1.4 states that all symplectic fillings of an L-space have `b2+=0`; BdO Theorem (2') gives a Stein small deformation for a relatively compact strictly pseudoconvex minimal surface, and Proposition (2) supplies the `C-infinity` trivialization.

## Verdict

**VERDICT: PASS. First bad bridge: none found within the stated scope.**

**REVIEWED SCOPE:** The proof excludes an actual plane Keller source with an irreducible, non-special coprime `(r,s)` marked end, exactly two missing primes, each residue degree one and each singular at its unique cyclic quotient point, with all other hypotheses stated in the packet. It places no degree, quotient-order, ramification, or Seifert-pattern bound. It does not close `h_M>=3`, special or reducible ends, other R5 sectors, or unrestricted JC2.

## Reconstruction of the actual-source adapter

Theorem R applies to this coprime irreducible marked end and gives residue degree one and trivial action of the same positive regular outer fibre `h` on every source sheet. Its reviewed corner calculation therefore applies separately at both missing-prime tori: `e_i | k_i`, `h=(k_i/e_i)m_i-d0_i`, and `Delta(m_i,h)=1`. Because the collar isotopy fixes the marked target coordinate and the corner patches are disjoint, there is no extra longitude twist between the two applications.

Each finite quotient point is disjoint from the outer collars and has one cyclic chart `1/g_i(1,-e_i)`. The quotient-link coordinate-torus split supplies the complementary solid torus `P_i` with core `K_i` in the *same* original-source boundary `S3`. The two disjoint missing-prime collars give `S3=V0 union P1 union P2`; filling the two normal meridians instead gives the outer normalizer boundary `V0(m1,m2)`. The quotient points are interior to that normalizer core, so resolving them does not add boundary components or change this filling slope. This is the genuine two-prime adapter; it does not infer a common source trace from two separate one-prime traces.

At each corner, the different in Q-adjunction and the corner Jacobian order give `a_i e_i=g_i(r+s)-1` and the actual cap meridian `beta_i=a_i m_i-g_i h`, with positive integral `a_i`. These are exactly the per-prime signed quotient-cap equations of the reviewed Lemma S, applied at the two disjoint quotient points. Filling `S3` along both `beta_i` gives `t+[a1>1]+[a2>1]<=2`. Filling `V0` along both `m_i` adds only regular fibres, so its Seifert boundary has at most the original two cone points. The fiber-degree-one Euler pullback gives nonzero `E_Y=mu/(rs)`; its rational homology order rules out `S1 x S2`. Thus the *whole* boundary is a lens space (including `S3`), in its inherited orientation.

The simultaneous trace calculation is internally consistent. The common source transfer is `m1+m2=(mu/(rs))*h` after retained meridians die. Since `beta_i/a_i=m_i-(g_i/a_i)h`, the source Euler expression is `E_source=mu/(rs)-g1/a1-g2/a2`; the `S3` filling gives `E_source=-1/Pi`. Therefore `sum beta_i/a_i=E_source*h` and `h=-Pi*(beta1/a1+beta2/a2)` in the complement of the two actual core knots. Substitution into `m_i=(beta_i+g_i h)/a_i` gives the actual cable framings and mutual linking, hence

```text
Q = diag(g1/a1,g2/a2) - Pi*v*v^T,   v=(g1/a1,g2/a2).
```

This uses the second quotient cap in the transfer and linking calculation; it is not the sum of two individual Floer inequalities. For the integral vector `(g2*a1,-g1*a2)`, the rank-one term vanishes and its square is `g1*g2^2*a1+g2*g1^2*a2>0`. The cycles are embedded compact cycles in the regular locus of the same core, so this is an actual positive class. If that class were zero in absolute homology, its self-intersection would be zero. No homology-injectivity assumption about the two-handle subtrace is needed.

## Whole-boundary Stein and filling steps

The normalizer core can be taken as a strictly pseudoconvex normal domain with a collar in the regular outer end. In a slightly larger domain, every compact analytic curve maps to a compact analytic subset of affine `C2`, hence to a point; it is exceptional. The two minimal cyclic quotient resolutions are disjoint chains with no `(-1)` component, so the larger resolved surface is smooth and minimal in the BdO sense. Theorem (2') applies. Proposition (2)'s differentiably trivial deformation transports the *entire inner core and its collar*, not just the handles, to a relatively compact strictly pseudoconvex domain in a Stein surface. This inner domain is Stein and has boundary diffeomorphic with orientation to `V0(m1,m2)`. Its cycles and their intersection numbers survive the trivialization. Thus the positive class lies in a Stein filling of the lens boundary; an indefinite subtrace embedded in an unrelated Stein surface is not being used as the filling.

The induced contact boundary is positive and strongly fillable by this Stein domain. Ozsvath--Szabo Theorem 1.4 applies to any symplectic filling of an L-space and gives `b2+=0`. All lens spaces, in either orientation, are L-spaces. This contradicts the positive class in the same filling. The primary theorem's hypotheses require no choice of standard lens contact structure, so the induced contact structure causes no gap.

## Evidence boundaries

No finite computation supports this theorem. The result is conditional on the previously reviewed actual-normalizer/BGV quotient charts, Theorem R, and the marked common-collar and source-transfer inputs at their stated scopes; this review checks their composition for two disjoint singular caps. If one of those actual-source inputs is withheld, the signed two-cable lattice calculation remains a conditional obstruction, not an unconditional exclusion.

**CONDITIONAL SUFFIX THAT SURVIVES:** Equations (4)--(11) and the L-space contradiction apply whenever the displayed simultaneous source decomposition, marked meridian slopes, transfer identity, and whole-boundary Stein deformation hold on one normalizer core.

**NON-CLAIMS:** No result is claimed for three or more missing primes, special or reducible ends, or unrestricted JC2. The local quotient charts alone are not promoted to actual Keller sources.

**REOPENING CONDITION:** Reopen this pass if a frozen source dependency changes, the two corner collars cannot be realized simultaneously in the original source boundary, the transfer/linking identity does not hold for both quotient caps on that same source, or the whole inner normalizer core cannot be transported into the BdO Stein deformation with a collar margin.
