# Independent audit: all-index Hamiltonian trace-average control

21 September 2026. Fresh bounded proof audit. This directory is review
evidence only; no PLAN, graph, ledger, or author packet was edited.

## Frozen input

The assignment named `main@2ae6429360acb30635bfdb20fd08759420e24c63`. During
the audit the shared checkout advanced by the PLAN-only commit
`54a8222b49354172c4bd824b9b905248294cc793`; the TA packet bytes are identical
between those two commits. I therefore freeze the live dependency context at

```text
HEAD = 54a8222b49354172c4bd824b9b905248294cc793
origin/main = 54a8222b49354172c4bd824b9b905248294cc793
```

The packet remains uncommitted. Its exact SHA-256 values are:

| input | SHA-256 |
|---|---|
| `01-hamiltonian-average-control.md` | `99dd68468155ac10f33c33eaeb60788fa8e9e070e375e9c027d3945c0e39fb96` |
| `check_hamiltonian_average.py` | `00a9eae0cce220b5ad28fb4ce5c1cf87ec4b9f30b2b82a550861ca33670e9dd1` |
| `handoff.md` | `7a60fd62ac7861d8ff6d637af426e3b52570380937aab61833a52c93a0ce384e` |
| this review's `independent_oracle.py` | `bc75aad484c71d0d4806b9592fb0418963a2d159a08ae8761f0af7f290643beb` |

The reviewed SF context is unchanged and is pinned by:

| input | Git blob | SHA-256 |
|---|---|---|
| `SF-958d25f2-astra/02-source-translation-and-target-descent.md` | `a707dd48227da593f75f647d6f9ab9c2b7675a64` | `15d132b40b44e79d610a9735240c48784a795da6dacfe2e761adb7016e16a124` |
| `SF-958d25f2-astra/review-luna-bfdf7a23/review.md` | `af93cb73a9c924f8028ade54b30c38e884535d2f` | `a67282f3dfc02f514f1d796d512f6148683be8eece61a6022d307842c0dbe8be` |

The pre-existing unrelated worktree paths were preserved and not used:
`PLAN.md`, `scripts/README.md`, `scripts/gate.py`, and
`research/r24-common-prefix/global-prefix-verification.json`.

## Verdict

**VERDICT: PASS, with scope.** In project status language this is an
independent `PASS-WITH-SCOPE` for the stated non-Keller control. The all-
`n>=2` algebra, finite-free normalization, source LND coordinates, normalized
Hamiltonian trace formula, nonnilpotence and flow countercontrol, and
logarithmic-Jacobian moment identities are correct. The author oracle's
mutation logic is sound, and a separately written exact oracle passes.

This is a falsification control only. It does not exclude a Keller source,
prove target descent, prove trace regularity, or advance unrestricted JC2.

## Reviewed scope

The claim audited is:

```text
For every n>=2, (r,s) -> (U,V)=(r^n,s^n) admits a source LND Delta
with an integral slice and invariant companion preserving its finite
normalization, but the normalized trace of its source action is the
polynomial Hamiltonian field 2n(U d_U - V d_V), which is not LND;
averaging its complete polynomial source flow does not produce a flow or
additive-group action; and the unweighted logarithmic-Jacobian moment can
vanish while a weighted moment is nonzero.
```

The example is explicitly outside the Keller hypotheses: its Jacobian has
two interior critical factors. The audit does not silently use a one-missing-
prime or source-Euler premise.

## 1. Finite free normalization and all-index trace

Set `B=C[r,s]`, `R=C[U,V]`, `U=r^n`, `V=s^n`, and
`L=C(r,s)`, `K=C(U,V)`. The presentation

```text
B = R[r,s]/(r^n-U, s^n-V)
```

has the `R`-basis `r^i s^j` for `0<=i,j<n`: division by the two monic
relations spans, and independence follows after tensoring with `K`, where
the two independent minimal polynomials have degrees `n` each. Thus `B` is
finite free of rank `n^2` over `R`. Since `B` is a UFD and finite over `R`,
it is the integral closure of `R` in `L`.

The extension is Galois with independent actions
`r -> zeta*r`, `s -> xi*s`, for `zeta^n=xi^n=1`. Consequently the normalized
field trace on every Laurent monomial is

```text
E(r^i s^j) = 0                         unless n divides i and j,
E(r^i s^j) = U^(i/n) V^(j/n)           otherwise.
```

The formula is valid for negative exponents as well, which is needed for the
logarithmic-Jacobian defect. It includes all `n^2` embeddings and uses the
normalized trace `E=Tr_{L/K}/n^2`, not an unnormalized branch sum.

The primes `(r)` and `(s)` are genuine retained critical divisors. At `(r)`,
the normal index is `n` and the residue degree over `C(V)` is `n`; the same
holds for `(s)` over `C(U)`. The source is the whole `B`, so there are no
missing primes. This is a valid finite-normalization control, not a Keller
source model.

## 2. Source coordinates, slice, invariant, and Hamiltonian trace formula

Put

```text
k=r+s,                 h=s+(r+s)^2,
Delta=(2r+2s+1) d_r - 2(r+s) d_s.
```

The coordinate Jacobian is

```text
det d(k,h)/d(r,s) = (1+2k)-2k = 1,
```

and the inverse is `r=k-h+k^2`, `s=h-k^2`. Direct differentiation gives
`Delta(k)=1` and `Delta(h)=0`; hence `Delta=d_k` in the polynomial
coordinates `(k,h)`. It is locally nilpotent on all of `B`, has the integral
slice `k`, and has the integral invariant companion `h`. In particular the
action preserves the entire finite normalization.

For the contextual Route-A formula, if `F=(P,Q)` has constant Jacobian
`J(P,Q)=kappa`, `delta=d_x`, and `y` is integral over `R=C[P,Q]`, then
`E(y)` is in `R` because it is integral over the integrally closed target
ring. The lifted target-coordinate identities are

```text
partial_Q(y) = P_x/kappa,
partial_P(y) = -Q_x/kappa.
```

Trace commutes with the lifted derivations, so the normalized trace mean

```text
D=E(delta(P)) d_U + E(delta(Q)) d_V
```

equals

```text
D = kappa*((E(y))_V d_U - (E(y))_U d_V).
```

Thus the contextual observation that the mean is polynomial Hamiltonian is
correct. It does not use the false converse that Hamiltonian polynomial means
are locally nilpotent.

## 3. All-index computation and failure of local nilpotence

Direct differentiation gives

```text
Delta(U)=2n r^n + 2n r^(n-1)s + n r^(n-1),
Delta(V)=-2n r s^(n-1) - 2n s^n.
```

The trace selector kills every mixed or lower exponent for `n>=2`, yielding

```text
E(Delta(U))=2n U,
E(Delta(V))=-2n V.
```

Therefore the averaged target derivation is

```text
D=2n U d_U - 2n V d_V.
```

For the standard target symplectic form, its Hamiltonian is `2nUV`:
`(2nUV)_V=2nU` and `-(2nUV)_U=-2nV`. On the other hand,

```text
D^j(U)=(2n)^j U != 0       (j>=1),
```

so `D` is not locally nilpotent. Also `Delta(U)` is not in `K`: the term
`n r^(n-1)(2s+1)` changes under `r -> zeta*r` for a primitive `n`th root,
while the other displayed term is invariant. Thus the source translation does
not descend even to the target fraction field in this control.

The distinction is exact: the source LND and integral slice survive, and the
averaged field is polynomial Hamiltonian, but the Keller pointwise Jacobian
condition is absent.

## 4. Complete source flow and failure of flow averaging

In `(k,h)` coordinates the source flow is `k -> k+t`, `h -> h`, hence

```text
r_t=r+(2k+1)t+t^2,
s_t=s-2kt-t^2.
```

Rewriting these as affine-linear forms in `r,s`, the degree-`n` trace selector
has only the pure `r^n`, pure `s^n`, and constant terms. Thus the coordinatewise
averages are exactly

```text
Phi_t(U)=(1+2t)^n U+(2t)^n V+(t+t^2)^n,
Phi_t(V)=(-2t)^n U+(1-2t)^n V+(-t^2)^n.
```

Their Jacobian determinant is

```text
det Jac(Phi_t)=(1-4t^2)^n-(-4t^2)^n
               =1-4n t^2+O(t^4),
```

which is not identically one for any `n>=2`. Hence these polynomial averaged
coordinates are not the formal flow of `D` (whose flow is
`(e^(2nt)U,e^(-2nt)V)`) and do not form an additive-group action. This
correctly blocks the proposed interchange of trace averaging with
exponentiation/composition. It does not assert that every possible
Keller-specific averaging construction fails.

## 5. Logarithmic-Jacobian identity and weighted moments

For a generically finite polynomial map with nonzero Jacobian `J` and a
rational source field `Delta`, let `D` be the trace mean of the pushed-forward
coordinate field. Pulling back the target volume form gives

```text
F^*(dU wedge dV)=J dx wedge dy.
```

Taking Lie derivatives along `Delta` gives

```text
div_target(F_*Delta) = div_source(Delta) + Delta(J)/J.
```

The target derivatives lift uniquely through the separable field extension
and commute with field trace. Therefore, as an identity of rational functions,

```text
div_target(D)=E(div_source(Delta)+Delta(J)/J).
```

For the control, `div_source(Delta)=0` and

```text
J_n=n^2 r^(n-1)s^(n-1),
c=Delta(J_n)/J_n
 =(n-1)(1/r+2s/r-2r/s).
```

The unweighted trace vanishes termwise, `E(c)=0`, which explains why the
averaged target field is Hamiltonian despite the nonzero pointwise source
volume defect. But the polynomial slice `k=r+s` detects it:

```text
E(r c)=n-1,       E(s c)=0,       E(k c)=n-1.
```

The all-index arithmetic is valid also for `n=2`; the negative exponents are
handled by the same Laurent trace rule. In the actual Keller case `J=kappa`
would force `c=0` pointwise, so all weighted moments vanish. The control only
shows that the zeroth moment or Hamiltonianity of the mean cannot be used as a
replacement for that pointwise condition. Conversely, in a finite separable
extension, vanishing of `E(bc)` for every `b` in the normalization forces
`c=0` by nondegeneracy of the trace pairing; no finite fixed list is claimed.

## 6. Independent execution and mutation audit

The packet oracle was replayed without importing its output:

```text
python3 -B research/route-A-20260921/TA-75738149-astra/check_hamiltonian_average.py
PASS_FINITE_HAMILTONIAN_AVERAGE_CONTROL
Python 3.14.6, SymPy 1.14.0, total 193 exact checks
```

Its matrix construction is independent of the written character-sum proof.
The five mutation predicates are meaningful exact controls for every tested
`n=2,...,7`: removing normalized trace, dropping the critical-factor terms,
forcing the weighted defect moment to zero, using the wrong Hamiltonian sign,
and identifying the averaged coordinates with a flow. Each wrong value is
nonzero by the displayed formulas, rather than merely differing in a file
comparison.

I also wrote and ran the clean-room oracle in this review directory:

```text
python3 -B review-independent-20260921-54a822/independent_oracle.py
PASS_CLEAN_ROOM_HAMILTONIAN_AVERAGE_ORACLE n=2..6 checks=75
```

It constructs the regular representation directly from the basis-index
relations at the exact specialization `(U,V)=(2,3)`, checks the source flow,
normalized trace, Hamiltonian field, nonnilpotence, full averaged flow,
logarithmic defect, weighted moments, and five wrong variants. It does not
import `check_hamiltonian_average.py` or use its character selector.
No whitespace errors were reported by `git diff --no-index --check` for the
new review oracle.

## Required output fields

VERDICT: `PASS` (project status: `PASS-WITH-SCOPE`).

REVIEWED SCOPE: the all-index non-Keller finite-free control, source
coordinates/slice/invariant, normalized Hamiltonian trace formula, failure of
local nilpotence and flow averaging, and logarithmic-Jacobian moments, with
the author and clean-room exact oracles.

FIRST BAD BRIDGE: none inside the stated control. The first Route-A producer
gap remains the Keller-specific step that forces pointwise Jacobian/source
conditions to imply target descent or trace regularity.

EVIDENCE: the exact all-`n` derivations above, the frozen packet hashes, the
193-check packet oracle, and the independent 75-check matrix oracle.

REPLACEMENT ARGUMENT: none needed for the control.

CONDITIONAL SUFFIX THAT SURVIVES: the control validly retires “polynomial
Hamiltonian trace averaging alone restores local nilpotence/descent” as a
general mechanism. A Keller-specific pointwise argument remains available.

UNNECESSARY DEPENDENCIES: no Keller exclusion, missing-prime passport,
literature theorem, or trace-regularity assertion was used.

NON-CLAIMS: this is not a Keller counterexample, not a source exclusion, not
an argument that every Hamiltonian polynomial derivation is non-LND, and not
a proof of JC2.

REOPENING CONDITION: reopen only if the intended averaging mechanism retains
the pointwise constant-Jacobian identity (rather than its trace) or changes
the source/target action in a way not represented by this finite-free control.
