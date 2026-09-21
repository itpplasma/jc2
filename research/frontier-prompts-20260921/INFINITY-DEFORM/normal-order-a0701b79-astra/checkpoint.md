# INFINITY-DEFORM checkpoint: radial-plus-high-order repair

2026-09-21. Author: GPT-6 Astra Pro. Scope: this session directory only.
**AUTHOR-PROOF; independent Luna Max review pending; JC2 OPEN.**

## Exact new result

For the actual birational parametrization p,q of degrees n<s, normalize
X=p/q=v^(s-n), write Z=1/q=z(v), and let B be the largest first separation
order of z(v) and z(zeta*v), zeta^(s-n)=1, zeta!=1. For s-n=1 put B=s.
Set D=2s-B, L_D=polynomials of degree <D (zero if D<=0),
E_inf=W_inf+L_D and E=E_inf intersect the actual finite nonnode local-algebra
space I. Theorem R in proof.md proves:

- all members q+u, u in E_inf, are birational and keep infinity delta;
- a neighborhood in the full affine E retains the exact finite profile;
- E not contained in C[p] implies the ACTUAL member complement group is Z;
- this excludes an actual degree>1 Keller source whose COMPLETE reduced
  nonproper divisor is that irreducible curve.

The trace-discriminant proof covers any number of infinity characteristic
stages. The marked parallel product, fusion and C/122 line application are
rechecked at this new scope. Formal radial maps are not global Keller changes.

A sufficient producer is delta_bad < dim E_inf-dim(E_inf intersect C[p]).
An explicit all-degree finite-ordinary producer is supplied: for c ordinary
cusps plus nodes and monic g=gcd(p',q'), take integral(g) if c<=n-2 and
B<=2s-c-2; for c=n-1 take integral(t*g) if B<=2s-n-2.

## Strict enlargement, not the old positive calibration

With g=t^5+t^2+1, p=8 integral(g(t)(t^2+1)),
q=10 integral(g(t)(t^4+2)), m=integral(g), all constants zero:
(n,s)=(8,10), infinity type (2,13), certified c_inf=12,
five ordinary cusps and exactly 25 ordinary nodes.
Old W=span(1,p), but E=span(1,p,m), dim E_inf=8. The new m is NOT in W_inf.
Thus the repair reaches an exactly verified protected-rigid example.

## Controls and remaining implication

39 exact checks passed in Python 3.13.5 / SymPy 1.14.0; py_compile passed.
The explicit finite-free mod-1009 certificate proves all 25 nodes transverse.
Allowing equality in the strict degree cutoff raises infinity delta from
6 to 7 at lambda=4/7 for direction t^7. A separate multistage infinity
control has separation orders 14,14,17 and delta 21.
The user (2,15), conductor-14 control has D=-3 and remains outside the repair.
For p=t^2,q=t^7 even E can remain shear-only after the finite cusp condition.
These are not polynomial Keller counterexamples.

FIRST OPEN IMPLICATION: the actual Keller-source conditions do not yet
force E not contained in C[p], nor the sufficient inequality, nor an
independent contradiction when E is shear-only. No universal coverage or
protected-rigidity parent is promoted. INFINITY-CORE retains direct actual
N-sheet corridor work; none of its open conclusions is assumed here.

## Provenance and execution

Initial main 2657acd48a9351cdb3c1a2cc207c6fba19f4527e.
Intermediate checkpoint commit e02e8a88e913590d9f8dde0e253f47ea50be5f7b.
Paper commit 7907ed549951217863720be9cd4718f11c849574.
Checker commit / verified freeze 04ba2bb11782e916c9bb4a82451fcfc62c5bf6e0.
Both published file blobs match the locally checked bytes.
Refresh/diff sequence additionally included 41532917, a0701b79, 1152a77b,
dcb0c686 and de646b58; concurrent R1, UNION and T123 writes were preserved.
No changed mathematical dependency was found in the final compared interval.

Read AGENTS, PLAN, target, workflow, selected graph/control/literature records,
C/122, C/201, C/243 and torsion/40, C/265--266 and TEMPLATE-REPAIR/03 relevant
proof sections, canonical parallel proof/C/290, C/298, C/301, C/304 and
actual protected-direction proofs/controls. See review-request.md for hashes.
No shared authoritative file was edited. integration.md proposes exact deltas.
No independent review, full repository gate or Lean build was performed.
