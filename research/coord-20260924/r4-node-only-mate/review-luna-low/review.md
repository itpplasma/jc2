VERDICT: PASS WITH SCOPE

REVIEWED SCOPE: Frozen `proof.md` under `freeze.json`, including the exact original-plane R4 \((\mu,f,r)=(11,2,4)\) carrier, triad-incidence reduction, smooth proper normalizer \(Z\), Orevkov equality adapter for \(E'\), the same global mate, the two-chain passport, local node orders, stable three-marked morphism, divisor pullback, and polynomial fibre-degree contradiction.

Freeze verification passed:

- `proof.md` hash: `f201afd10e…3325b921`
- prescribed patch hash: `e81c8048f9…20a478`
- all listed dependency hashes match.

FIRST BAD BRIDGE: none found in the reviewed scope.

The argument reconstructs coherently:

- \(E\) has \(u=w^4,\ v=w^6\), with its unique rank-zero point giving one node.
- Orevkov’s reviewed adapter gives smooth selected \(E'\)-branches; with \(\deg U=4\), all three critical points are simple, yielding exactly three \(E'\)-nodes.
- The Jacobian divisor is supported on \(E\cup E'\), so there are no hidden retained or polar nodes.
- The cusp node gives mate orders \((2,6)\); the \(E'\)-nodes give \((1,1)\).
- On the other chain, restricted-mate Riemann–Hurwitz gives odd pole orders, and total degree \(11\) forces \(\{1,3,7\}\).
- The stable line bundle \(L=\omega_{Z/\mathbb A^1}(P_1+P_3+P_7)\) has the asserted component degrees; the pullback formula
  \[
  \tau^*T_i=P_i+\sum(\text{terminal components marked }i)
  \]
  has coefficient one on every terminal component.
- Since \(E\) misses \(P_1\) and all mark-1 terminals, \(t|_E=h(w)\) is a nonconstant polynomial. Its zero and one fibres have degree sets
  \[
  \deg h\in\{0,1,2\},\qquad \deg(h-1)\in\{0,3,6\},
  \]
  whose only common value is \(0\), contradiction.

CONDITIONAL SUFFIX THAT SURVIVES: The exclusion is only for the passport \((a,b,s,n)=(0,2,0,4)\). The passports \((4,0,0,4)\) and \((2,1,0,4)\) remain open. No R4 or JC2 closure follows.

NON-CLAIMS: This does not establish global source existence, does not extend to the other node-only passports, and does not use or prove a three-dimensional analogue.

REOPENING CONDITION: Reopen only if a defect is found in the exact \(E'\) smooth-branch adapter, the assertion that the Jacobian support is exactly \(E\cup E'\), or the coefficient-one pullback formula for the stabilized three-marked family.