# Fresh independent audit of the repaired CI-04 packet

Review date: 21 September 2026.  This is an isolated review of the exact
current worktree packet.  I did not edit the author files, PLAN, proof graph,
route ledger, scripts, or any pre-existing review.  No promotion, commit,
full-gate run, or Lean run was performed.

## Frozen inputs

The candidate was frozen before this review directory was created at

```text
HEAD = dca22cf13728cb7b454c6df171c989a2a4c62204
```

The exact current worktree SHA-256 and Git object hashes are:

```text
02-result.md       sha256 8522a2c554ca1cb7e38a5d25aa046b5efc4db13c7ff9a9f37455a661ffb828d8
                   blob   3af8f84381c140573d30512222ec8d197d41ca70
README.md          sha256 5c93c2acc44ac58429c705548cae6febb246f41dd6e36512360de4777276709b
                   blob   d43d30a9860f560a4023b56139f40504f8bde3e1
repair-note-20260921.md
                   sha256 b6248ef9478d5e497e1f127a147f693ca2910336c1d45a5d979868baf2ddbac0
                   blob   73439507051a69c3181818fd1118079e8a214e04
```

The binary patch digest for the two tracked repaired files against `HEAD` is
`fca0eaacb72edba25c76172e90cebe0a98c8f8eac5d926f163bcb790f464b136`.  The
untracked repair note, represented as a `/dev/null` binary patch, has digest
`8f7096554b17cf423de29cba03bf6f6fe1f4bf142afdfbcecce60914eeed6e0a`.

For comparison, the committed Fable review is SHA-256
`b749ef325c0e9dd278c1e3283174c9e1889d585b001f86633137ad240a0ac24c`, Git
blob `8619dd73858f3d38662780106fd425c38089f6f0`.  The local prior Luna
review is SHA-256 `e2aa55e928d9ecb098a67074f7efdbcd8be91bc57d8c3dd056146b2aa8a6f353`,
Git object `527e8f43200341e62504e7448ebed2855fe2190f` (untracked at this
freeze).  Unrelated dirty paths were preserved and excluded from this review.

## Verdict

**VERDICT: PASS** (scoped to the repaired packet claims below; this is not a
JC2 proof or a promotion of the packet).

**REVIEWED SCOPE:** the repaired Theorem E proof and (E.1)--(E.4), the
generic-scope correction in A.4, Lemma C, the minimal-P adapter and weaker
E.2 inequality, and Proposition D(iv) for every `b,m >= 2`.  Theorem A/B and
the residual were checked only insofar as those claims are consumed by this
scope.  Literature imports remain at their recorded quoted-checked scope.

**FIRST BAD BRIDGE:** none in the repaired proof chain.  The previous
component-correspondence, bounded-root-extension, properness, and strong E.2
order bridges are repaired or explicitly weakened.  The first still-open
mission-level implication is the stated joint incompatibility of R1--R4;
the packet correctly labels that implication open.

## Reconstruction and evidence

### Theorem E: high-|Q| tube and component correspondence

After the lawful source shear, CHAU04-C2 supplies the needed D2 statement:
over a relatively compact finite P-disc `Delta`, `D` is disjoint from
`T = Delta x {|V| > R}` for some `R`.  Properness over the complement of the
complete nonproper divisor and the Keller Jacobian make
`F^{-1}(T) -> T` a finite etale covering of degree `mu`.  Since `Delta` is
simply connected, each connected covering component is the cyclic cover

```text
T_i ~= Delta x {0 < |w| < R^(-1/n_i)},   (P,Q)=(a,w^(-n_i)).
```

Put `W_R = {|v|>R} union {infinity}` and
`U = phi^(-1)(Delta) cap psi^(-1)(W_R)`.  The affine part is exactly the
covering total space.  A boundary point of `U` cannot have finite `psi`,
because its finite target value is in `D`, contradicting `D cap T = empty`.
Thus `A = U cap Delta_Xbar` is a proper closed analytic curve in every
component `U_i` of `U`.

The repaired path-avoidance argument is valid: a closed proper complex
analytic subset has real codimension at least two, so a path in the connected
complex surface `U_i` can be perturbed off `A`.  Therefore
`U_i \ A = U_i cap A^2` is connected and is one, and only one, `T_i`.  This
is the missing implication that nowhere-density alone did not provide.

### Bounded root, properness, and Stein/ZMT

The bounded holomorphic root `w = Q^(-1/n_i)` on `T_i` extends across `A` by
Riemann extension.  In the target coordinate `z=1/psi` the identity
`z=w^(n_i)` extends, so the extension vanishes on the boundary curve.  Hence
`rho=(phi,w)` is holomorphic to the indicated disc product and is biholomorphic
over `w != 0`.

The sequential properness argument is sufficient.  For compact `K` in the
target, a sequence in `rho^(-1)(K)` has a subsequence in the compact
`Xbar`.  The P-coordinate stays in `Delta`; a nonzero limiting `w` gives a
finite `psi=w^(-n_i)` with `|psi|>R`, while a zero limiting `w` gives
`psi=infinity`.  In either case the limit is in `U`; the finite boundary case
would again contradict `D cap T = empty`.  Since `U_i` is closed in `U`, the
limit lies in `U_i`, and the inverse image of `K` is closed in compact `Xbar`.
Thus `rho` is proper.

The image contains the dense punctured target and is closed by properness, so
it is surjective.  Analytic Stein factorization gives a connected-fibre map
followed by a finite map to the normal disc product.  The finite map is
birational because `rho` is an isomorphism over `w != 0`; analytic Zariski's
main theorem makes it an isomorphism.  Hence all `rho`-fibres are connected.

For generic `a`, the central fibre is finite: constant-P boundary components
occur only over finitely many values, and each dicritical meets a generic
P-fibre finitely.  It is therefore one point by connectedness.  Exactly one
dicritical boundary piece lies in `U_i`, with degree-one proper P-map to
`Delta`.  A pole-type dicritical has `psi|E = infinity`, so all its finite-P
pieces lie in such sections.  Every finite branch point is excluded.  Since
`E` is rational, `E \ phi^(-1)(infinity) -> C` is a connected finite etale
cover; simple connectivity of `C` gives `d_E=1`.

This also proves (E.1): each pole section contributes one end on every fibre,
with the same order `n_E=-lambda_E`, and the high-Q ends form a product over
each finite disc.  The proof is local in the P-line, as the repaired E.4
wording states.

### Generic A.4 and Lemma C

The A.4 heading and repaired text correctly use generic scope.  At a smooth
unramified generic point, `(P-a,t)` are coordinates and the leading normal
coefficient gives the stated pole order for a pole component and
`e_p=e_E=lambda_E` off a finite exceptional subset for a D-type component.
At a special smooth D-type point the leading coefficient may vanish, so the
local order can be larger; the text no longer incorrectly asserts a unit at
every point.  Ramified and crossing points are separately assigned their
local intersection orders.  This is exactly the scope used in the generic
Riemann--Hurwitz ledger.

For Lemma C, D2 rules out a D-type boundary point with finite P and infinite
Q.  The converse (infinite P and finite Q) needs the full transported
CHAU04-C2 branch relation, not a symmetry inferred from D2 alone.  The
repaired text makes that invocation explicit; it yields
`{psi=infinity} cap E = {phi=infinity} cap E` and the corner conclusion.

### Minimal-P leaf adapter and E.2

The degree-one result gives `P_infinity . E=1`.  In the final minimal
P-model, the unique pole point lies on one reduced polar component `E'`, so
`m_E'=1` and `E cap Lambda_infinity` is a single point.  Contracting
P-constant vertical `(-1)` curves used only to resolve Q creates no new
P-dicritical.  A branch from `E` at a finite P-value can contain neither a
polar component nor a dicritical: a dicritical would need a polar component
on its branch, while a polar component would force the branch's attachment to
have P-value infinity.  Its terminal curve would therefore be a contractible
vertical `(-1)` curve, forbidden in the minimal P-model.  Thus `E` is a leaf.

If `j` is the number of noncontracted node blow-ups at the polar attachment
after E's creation, then `E^2=-(j+1)`.  Adjunction with the sole neighbour
gives

```text
lambda_E' = -(j+1)n_E - 1.
```

Here the remaining rational Q is used through its divisorial order on the
minimal P-model; it need not be a globally resolved morphism after the
P-constant contractions.  At `E'`, `alpha=-1`.  Since `lambda_E' <= -2`, A.2
forces `beta_E'<0`; writing `n_E'=-beta_E'` gives

```text
n_E' = (j+1)n_E + rho_E' >= n_E.
```

The hostile automorphism control in the Fable review (and the replayed
checker) gives `n_E=1`, `n_E'=2`, `rho_E'=1`, so the stronger old equality and
nonresonance claims are correctly absent.  The final j=0 sentence about level
curves is only an interpretation of the local ratio criterion and is not used
by (E.1), (E.3), (E.4), or the residual; if reused, it should be read with
the actual A.2 criterion “the restricted ratio is nonconstant,” not as a new
general equality claim.

### Proposition D(iv), all `b,m >= 2`

The algebraic proof is uniform.  With `w=x^m y`,
`P=x(1+w^b)`, the generic fibre is parametrized by

```text
x=p/(1+w^b),   y=w(1+w^b)^m/p^m.
```

The Gelfand--Leray primitive is `R=-S(w)/p^m`, where
`S(w)=int_0^w(1+t^b)^(m-1)dt`, and on the plane

```text
R = -y (S(w)/w)/(1+x^(bm)y^b)^m,
       dP ^ dR = -dx ^ dy.
```

For every root `zeta^b=-1`, substitution `t=zeta u` gives

```text
S(zeta) = zeta int_0^1 (1-u^b)^(m-1)du != 0.
```

Thus no component of `1+x^(bm)y^b=0` cancels from the denominator, while R
is regular on `x=0`.  If a polynomial mate existed, irreducibility of the
generic fibre gives `Q+kappa R=h(P)` with `h in C(P)`.  A pole of `h` at
`P=0` leaves an uncancellable pole on `x=0`; no pole at zero leaves the H-pole
of R; and a pole at any other value creates a pole on a whole regular P-fibre.
Therefore no polynomial mate exists for every `b,m >= 2`.

## Targeted checks

The following read-only checks were run against the frozen packet:

```text
check_local_orders.py       53 PASS, 0 FAIL
check_graph_ledger.py       12 PASS, 0 FAIL
check_controls.py           35 PASS, 0 FAIL
review_fable_theorem_E_check_20260921.py
                             57 PASS, 0 FAIL
review-luna-20260921/independent_oracle.py
                             0 failures (exact grid 2<=b<=6, 2<=m<=5,
                             plus mutation controls)
```

The independent exact check of the closed form for
`S(zeta)/zeta`, the strict budget, and the Riemann--Hurwitz identity also
passed for every `2<=b,m<=30`.  The scripts check algebra and hostile controls;
they do not independently certify compactification topology or the analytic
theorems.

## Conditional suffix, dependencies, and reopening

The surviving suffix is precisely the packet's joint R1--R4 problem: the
pole-section/corner tree, resonance ledger, Q-bounded localization, and
source-faithful regularity of the fibrewise time.  No actual Keller source
sector is excluded and JC2 remains open.  The CHAU04-C2 use is a quoted-checked
source input, not re-proved here; the R1 missing-prime identification and the
Le--Weber minimal-model background retain their recorded scopes.

Reopen Theorem E if the full C2/D2 adapter fails, a finite-target boundary
point survives in the high-Q tube, or a genuine Keller pair exhibits a
pole-type P-dicritical of degree greater than one.  Reopen the E.2 refinement
only if the node/blow-up interpretation is changed; the retained substantive
statement is the reduced adjacent component, leaf property, and
`n_E'>=n_E`, not equality or nonresonance.

## NON-CLAIMS

This review does not promote Theorem E to a registry status, establish its
novelty, prove the R1--R4 incompatibility, prove JC2, or certify the unverified
Milnor-number aside in Proposition D.  The exact checks do not substitute for
an independent source adapter or a universal compactification proof.
