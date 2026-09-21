# Hamiltonian trace averaging still need not preserve local nilpotence

21 September 2026. AUTHOR CONTROL; independent review required.
Task base: `bc85929cf8482585ae9b80410564be15f238189d`.
Pre-write refresh: `db811329c67955a1e47393bc550149d00073836d`.
The SF/AP/AG/A0 dependencies used below did not change between these bases.

This packet does not exclude a Keller source. It closes a specific attempted
repair of the reviewed SF averaging control: requiring the averaged target
field to be polynomial and Hamiltonian still does not make it locally
nilpotent or make the original source translation descend.

## 1. Why this was the next test

In the reviewed SF single-missing/simple-pole sector, `m=a` makes the source
translation `delta=partial_x` preserve the actual finite normalization `S`.
Its invariant companion `y` is integral, and `delta|S` is locally nilpotent
without an integral slice. Target descent remains open.

There is one additional consequence of the full Keller coframe. Write
`E=Tr_(L/K)/mu` for normalized field trace and define the target derivation

    D = E(delta P) partial_U + E(delta Q) partial_V.

When `delta=partial_x`, `J(P,Q)=kappa`, and `y in S`, trace commutation with
the lifted target derivatives gives

    D = kappa * ((E y)_V partial_U - (E y)_U partial_V).       (1)

Thus `D` is a polynomial Hamiltonian field. This observation by itself
does not use `delta(S) subset S`; integral `y` supplies polynomiality of
its Hamiltonian. In the SF `m=a` sector both properties hold.

The old SF averaging control has a target field of nonzero divergence, so
it does not falsify the strengthened inference that (1), source local
nilpotence, and preservation of the finite normalization imply local
nilpotence after averaging. The following whole-plane finite family does.

## 2. An all-index finite control

Fix any integer `n>=2`. Let

    S=B=C[r,s],        R=C[U,V],
    U=r^n,            V=s^n,
    L=C(r,s),         K=C(r^n,s^n),       mu=n^2.

This is the actual finite normalization: `B` is finite free over `R` with
basis `r^i s^j`, `0<=i,j<n`, and it is normal. There are no missing primes.
Both critical primes are retained: `r=0` over `U=0`, and `s=0` over `V=0`.
Each has normal index `n` and residue degree `n`. Neither factor is omitted
from the trace or the Jacobian.

Put

    k=r+s,             h=s+(r+s)^2,
    Delta=(2r+2s+1) partial_r - 2(r+s) partial_s.              (2)

The change `(r,s)->(k,h)` has determinant one and inverse

    r=k-h+k^2,         s=h-k^2.

Consequently `Delta(k)=1`, `Delta(h)=0`, and `Delta=partial_k` in an actual
polynomial coordinate system. In particular it is locally nilpotent, has an
integral slice, preserves the entire actual normalization, and is Hamiltonian
for `dr wedge ds`. The invariant companion `h` is integral over `R`.

**Control theorem.** For every `n>=2`, the normalized trace average of (2) is

    D=2n U partial_U - 2n V partial_V.                       (3)

It is a polynomial Hamiltonian derivation, with Hamiltonian `2nUV`, but it is
not locally nilpotent. Moreover `Delta(R)` is not even contained in `K`.

**Proof.** The field extension is Galois with independent root-of-unity
actions on `r` and `s`. Its normalized trace on Laurent monomials is

    E(r^i s^j) = 0                         unless n|i and n|j;
    E(r^i s^j) = U^(i/n) V^(j/n)           otherwise.         (4)

This formula includes all `n^2` field embeddings. Direct differentiation
gives

    Delta(U)=2n r^n + 2n r^(n-1)s + n r^(n-1),
    Delta(V)=-2n r s^(n-1) - 2n s^n.

Applying (4) proves (3). Its divergence is zero, and
`D^j(U)=(2n)^j U != 0` for every `j>=1`, proving failure of local nilpotence.
Finally the nonzero term `n r^(n-1)(2s+1)` in `Delta(U)` is not invariant
under `r->zeta r`, with `zeta` a primitive `n`th root of unity. Hence
`Delta(U) notin K`. QED.

The example has stronger source translation properties than the surviving
SF sector: its slice is integral. Thus lack of a slice is not needed for
this failure. The example is explicitly NON-KELLER:

    J_n=n^2 r^(n-1)s^(n-1),                              (5)

and its two interior critical lines cannot be discarded. It does not
satisfy the original Keller hypotheses or the one-missing-prime passport.

## 3. Averaging the complete source flow does not repair it

The same source action has the polynomial flow

    r_t=r+(2k+1)t+t^2,       s_t=s-2kt-t^2.

The averaged target coordinates are polynomial in both target variables and
the action parameter:

    Phi_t(U)=(1+2t)^n U+(2t)^n V+(t+t^2)^n,
    Phi_t(V)=(-2t)^n U+(1-2t)^n V+(-t^2)^n.                 (6)

Indeed every term in the `n`th power of the displayed affine-linear source
expressions is killed by (4), except the pure `r^n`, pure `s^n`, and constant
terms. Their infinitesimal field is exactly (3), but (6) is not its flow and
is not an additive-group action. For example

    det Jac(Phi_t)=(1-4t^2)^n-(-4t^2)^n
                 =1-4n t^2+O(t^4) != 1.                 (7)

The formal flow of the divergence-free field (3) has determinant one and
sends `U` to `exp(2nt)U`; it is not a polynomial additive-group action.
Thus polynomiality of every averaged source-flow coefficient does not
license exchanging averaging with exponentiation or composition.

## 4. The source defect erased by averaging

For any generically finite polynomial plane map with nonzero Jacobian `J`
and any rational source vector field `Delta`, the corresponding trace mean
satisfies the exact rational identity

    div_target(D)=E(div_source(Delta)+Delta(J)/J).           (8)

To verify it, on the etale function-field locus express the pushforward
vector field in target coordinates. The chain rule gives

    partial_U(Delta P)+partial_V(Delta Q)
       = div_source(Delta)+Delta(J)/J

on each inverse branch. Field trace commutes with the lifted target
derivatives, so averaging gives (8). Equivalently this is the change of
volume from `dr wedge ds` to `J dr wedge ds`. It is an identity of rational
functions; it does not remove a critical divisor by localization.

For the control, `div_source(Delta)=0`, but the pointwise logarithmic
Jacobian derivative is

    c=Delta(J_n)/J_n
     =(n-1)(1/r+2s/r-2r/s) != 0.                         (9)

All its terms have zero normalized trace. This proves `E(c)=0`, explaining
why the target mean is Hamiltonian despite the nonzero source defect.
The defect is exposed by one polynomial source multiplier, which can be
taken to be the actual slice `k=r+s`:

    E(k c)=n-1 != 0.                                    (10)

For clarity, `E(r c)=n-1` and `E(s c)=0` separately; the formula uses both
critical factors even when `n=2`.

The full Keller condition would give `c=0` pointwise, hence
`E(b c)=0` for EVERY original polynomial `b`. Conversely, in this finite
normalization situation vanishing of all those weighted moments implies
`c=0`, because `S` spans `L` over `K` and the separable field trace pairing is
nondegenerate. The zeroth moment alone is strictly weaker, as (9)--(10)
show. No fixed family of scalar moments is proposed as a general Keller
criterion or a new proof of target descent.

## 5. Consumer and exact remaining implication

This control belongs beside SF/02 Section 4.2. It refutes the strengthened
averaging mechanism with ALL the following premises: a finite free map
between polynomial planes; its actual normalization; a legal source
coordinate translation preserving that normalization, with an integral
invariant companion and slice; and a polynomial Hamiltonian trace mean.
It also refutes the proposed repair by averaging the complete polynomial
source action. It does not refute an argument retaining `J=kappa` pointwise.

The Route-A producer must consume that stronger global source condition.
In particular it must not replace the pointwise logarithmic Jacobian
identities by their unweighted traces. This packet neither annihilates

    [x^(m-1)-Tr(x^(m-1))/mu]=kappa f c_m eta_D

nor proves `delta(R) subset R`, detecting-trace regularity, or a new excluded
source class. The positive attack stopped at the attempted passage from
Hamiltonian trace mean to local nilpotence/descent; (3) is an exact control
at that bridge, rather than an asserted substitute producer.

The all-index proof is elementary and imports no new literature theorem.
Novelty is unresolved. The companion finite/mutation oracle reconstructs
traces as multiplication matrices, independently of the character formula
used in the proof. Its execution is author evidence, not an independent
mathematical review or a repository gate.
