# Independent Luna review and delta: full-cusp sign countercontrol

Consumer: `B0_NEW_GLOBAL_INPUT`  
Job: `B0/nonlinear-sign-mechanisms/sign-countercontrol`  
Review base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`  
Worktree patch SHA256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

## Frozen inputs

The reviewed result and capsule inputs are tracked at the stated base. No
uncommitted input changes were present in the assigned subtree or the shared
state files read for the capsule. Hashes:

| Input | SHA256 |
|---|---|
| `research/jobs/B0/nonlinear-sign-mechanisms/sign-countercontrol/astra-ultra-wave-20260926/result.md` | `10817aad6fb9d424f82c1520ecbbfc4d26a0b9ae555dc759a9b10d50577262c7` |
| `research/jobs/B0/nonlinear-sign-mechanisms/sign-countercontrol/astra-ultra-wave-20260926/freeze.json` | `45779aab09688b44ec3d796d61551f6b7e46de01a86248c5483b0832610d549f` |
| `docs/lane-queue.yaml` | `db113e15e84bc57aa11201bb267784fc1722792a33a46aaa972228ca3808b28a` |
| `docs/proof-graph.yaml` | `7908cecdfee8b1358a78b886de14c59c712eddce219310434205764b5ab4624a` |
| `docs/agent/rules.md` | `e06e96f35cf299c36e953818644a4273e25923c15162a2c4f2cdc2fa9e6f253a` |

The historical packet's own freeze records its earlier review base and artifact
hashes; this delta uses the explicitly assigned review base above. No worker
patch was applied or incorporated.

## Independent branch and residue reconstruction

I use the one stated pair over `Q` throughout and retain its complete
`T_n=Q_n^2-P_n^3`. Put `q=-x^3y/2`; in the boundary chart `x!=0`, this gives
`y=-2q/x^3`, and direct substitution gives

```text
f = -1 + 3x^2 - 3x^4 + (1+q^2)x^6,
A =  3 - 3x^2 + (1+q^2)x^4.
```

Writing `u=-f`, its powers have `u^j=1-3j x^2+O(x^4)`. Thus
`sum_{j=0}^n u^j=(n+1)-(3/2)n(n+1)x^2+O(x^4)`, and multiplication by `A`,
followed by subtracting 1, yields

```text
m = 3n+2,   C = -(3/2)(n+1)m,
B_n = m + Cx^2 + O(x^4).
```

Here the remainders are formal power series in `x` with coefficients in
`Q[q]`. Also `h_n=4^(n+2)x^4q^2 f^(n+1)=O(x^4)`, so
`P_n=m+Cx^2+O(x^4)` and `Q_n=q+O(x^4)`. For each `c` with `c^2=m`, the
equation `T_n=0` at `x=0` has `q=c^3`, with
`partial T_n/partial q=2c^3!=0`. The formal implicit function theorem gives
one simple branch with local parameter `x` for each sign of `c`; equivalently
choose the local square root `z^2=P_n` with `z(0)=c`, and impose
`Q_n=z^3`. Comparing coefficients gives

```text
z = c + (C/(2c))x^2 + O(x^4),
q = c^3 + q2 x^2 + O(x^4),
q2 = (3/2)cC = -(9/4)(n+1)(3n+2)c.
```

Both are branches of this same complete `T_n`, with multiplicity one. Since
`f(0,q)=-1`, it is a unit at each branch, so they lie in the complementary
factor `T_n/f`; no branch from another source has been used. Under the inverse
chart change, `y=-2c^3x^-3+O(x^-1)`, hence these are missing source-boundary
points, not affine `(x,y)` points. Finally

```text
x dy = (6q/x^3 - 2q'/x^2) dx,
Res(x dy) = 6q2 - 4q2 = 2q2
        = -(9/2)(n+1)(3n+2)c != 0.
```

The two residues are opposites because `c` changes sign. The scalar sum is
zero, while each branch residue is nonzero. Therefore `xdy` is not exact on
either normalization. This confirms the packet's first obstruction to a
single polynomial primitive on all branches. The selected-factor calculation
does not conflict with it: the polynomial primitive there is restricted to
`f=0`, while both branches just constructed lie on `T_n/f`.

## One whole-plane restriction attempted

There is a coefficientwise identity retaining the full source which follows
from a hypothetical whole-plane Keller premise. If `J(P,Q)=kappa!=0`,
polynomial integration gives `R in Q[x,y]` with
`dR=Q dP+kappa x dy`. For the same complete `T=Q^2-P^3`, wedge this identity
with `dT=2Q dQ-3P^2 dP`:

```text
J(R,T) + kappa*x*T_x = 2*kappa*Q^2
                       = 2*kappa*(T+P^3).                 (I)
```

This is an off-curve polynomial identity, so it retains all same-source
components and their transverse behavior; it is stronger data than merely
asserting zero periods on normalized branches. On `T=0`, its primitive
consequence is the common `xdy` primitive
`(R-(2/5)PQ)/kappa`. But I find no sign or conductor allocation inequality
from (I): extracting one would require a new argument relating its polynomial
coefficients and the complete boundary branches to the marked cross-factor
conductor balance. That is the first unsupported bridge. Treating (I) itself
as a sign constraint would only rename the missing implication, and applying
the identity to this exhibited non-Keller family is unavailable because its
premise `J=kappa` fails. It gives no new global sign conclusion here.

## Quantifiers, residual, and verdict

Before this review, the packet claimed for every `n>=1` a literal RNS pair
passing the selected-factor primitive and arbitrarily deep Jacobian jets, but
failing the full-cusp common-primitive condition on two complementary branches.
The derivation above independently verifies that claim and its quantifiers.
After the attempted restriction, the only additional quantified statement is:
for every polynomial pair with constant nonzero Jacobian there exists a
whole-plane polynomial `R` satisfying (I) for its full `T`. This is a necessary
certificate of the already assumed Keller premise and supplies no new
consequence for the marked sign allocation. Hence **NO NEW INFORMATION** for
`B0_NEW_GLOBAL_INPUT`; no universal obligation is removed.

Residual suffix: derive an opposite marked conductor allocation from the
remaining coefficient rows for the actual complete source, retaining every
finite and infinity branch and both polynomial eigenoutputs. Do not infer it
from selected-factor exactness, finite jets, a common all-factor primitive,
or the cancelling scalar sum of the two residues.

Falsifier: any proposed implication from those exhausted conditions to a
global sign is defeated by this same-source family: it has the selected-factor
polynomial primitive and arbitrary finite jets, while its two actual
complementary branches have opposite nonzero individual residues. Conversely,
the finite non-Keller pair `P=x^2,Q=y^2` from the result has a common polynomial
primitive on both normalized factors; therefore even all-factor period
vanishing alone cannot be treated as a Keller certificate.

Review verdict: **accept the full-cusp branch/residue derivation and its scoped
no-go**. The all-factor detector correctly rejects the specified family. The
new whole-plane identity is valid but creates no reviewed sign mechanism; the
consumer remains open, with no promotion warranted.
