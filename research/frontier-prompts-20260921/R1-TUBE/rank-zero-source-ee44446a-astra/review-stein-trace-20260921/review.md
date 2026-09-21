# Independent proof audit: the rank-zero Stein-trace obstruction

## Freeze and review boundary

I reviewed the candidate at the requested frozen source:

```text
candidate: research/frontier-prompts-20260921/R1-TUBE/rank-zero-source-ee44446a-astra/
base:      8b4e104bf3ed96a57f30479b6194e21bf9383a4f
proof SHA: 703b90756dd90dfa718a2f7ad096c441b067ca6c404c4460eea745f105bd1a27
patch SHA: 1015dd72f235cffe5c7ac21ef3128e16e68f4cc2073f1de8a7ede77935ad714c
```

I read `AGENTS.md`, `PLAN.md`, `docs/agent/research-workflow.md`, the
candidate README/freeze/proof, the rank-one proof and its focused follow-up,
the marked-cap repair and its independent reviews, C/201--202, and the C/126
branch-separation review. The source hashes named by the candidate were
checked against the live bytes:

```text
C/201:       1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
C/202:       ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236
C/126:       6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065
marked cap:  90bee388ce6c7a95a3ffcd58817a8684f3647855c33e4059068765d9bc1b48aa
rank proof:  564f6d4bd1dd5b338175177d4fdf1de8349ffb362762d20f3f142da3c7044fb8
rank review: 5512c890f36aac5260ff4ca9de6e5b351355fe037353d04fa4fb1eb64abb45b5
```

This review audits the new source-to-trace adapter and its Floer application.
It does not promote the unrestricted JC2 problem, any source outside the
explicit H1--H2 contract, or the rank-zero polynomial control into a Keller
example.

## Verdict

**VERDICT: PASS (project status: PASS-WITH-SCOPE).**

There is no unsupported load-bearing bridge in the frozen candidate at its
stated scope. In particular, the H1--H2 smooth one-prime, residue-one,
coprime R1 sector is closed **provided H1--H2 includes the explicitly named
actual-source C/201--202/C/126 and marked-cap interfaces**. This is not a
closure of unrestricted R1: multiple missing primes, higher residue degree,
singular normalizer, reducible support, special/noncoprime infinity, and any
source not satisfying the named interfaces remain open.

The arithmetic oracle in this review is independent of the candidate checker
and is only an arithmetic/control oracle; it does not certify the topology.

## 1. Common boundary blowups give the actual B4, not only S3

The candidate uses the full reduced boundary

```text
E = B union Mbar = V minus X,
W_X = V minus int N(E),
W_Y = V minus int N(B),
Delta = Mbar intersect W_Y.
```

Under the marked-cap hypotheses, `Mbar` is a smooth `P1`, meets `B` once
transversely, and `E` is the full boundary of the literal original
`X=A2`. The C/201--202 source interface supplies exactly the same-source
projective compactification; it is not an abstract filling model.

To check the strengthening from boundary `S3` to a standard `B4`, take a
common smooth resolution of the identity on `X` between `V` and the source
`P2`. Since the birational maps are the identity on `X`, every center lies in
the full boundary. For a blowup at a smooth boundary point, keep the strict
transform and the exceptional curve in the regular neighborhood. The blowup
is a diffeomorphism outside a smaller neighborhood of that full transform;
the intervening shell is a collar and can be absorbed into the rounded
boundary. At a boundary crossing the same local statement is the plumbing
subdivision move with both strict transforms and the exceptional retained.
Thus the *complement pair*, not merely its outer boundary, is unchanged up
to oriented diffeomorphism at every step. The source line at infinity in
`P2` has complement a standard round `B4`, so `W_X` is an oriented standard
`B4`. No Schoenflies converse from an embedded `S3` is used.

The relative handle bookkeeping is also correct. For
`N_Delta=D2_t times D2_z`, the horizontal boundary
`S1_t times D2_z` lies on `partial W_Y`; the interface with `W_X` is the
vertical piece `D2_t times S1_z`, which is the attaching region
`S1_z times D2_t` after exchanging two real two-dimensional factors. Hence
`z` is the handle-core variable, `t` the cocore variable, the attaching knot
is `{t0} times S1_z`, and `Delta` is the cocore. Restoring `N_Delta` is one
ordinary smooth 2-handle, so `W_Y` is `X_n(K_cap)` for an integer framing.
The finite retained intersections with `Delta` are in this full normal
neighborhood; they do not puncture the disk or create extra handles.

## 2. Meridian, chirality, and framing

The inherited transfer relation is used in the same marked torus frame. After
the retained meridional fillings,

```text
[m_M] = (mu/(rs))[h],
lambda = m_M-h = -h/(AB),
```

because `mu/(rs)=1-1/(AB)` and `a=1`. The sign of `lambda` is not chosen
from the desired determinant. In the relative product `D2_t times D2_z`,
the outward normal of the complement along the new boundary points toward
decreasing `|z|`. With `K_cap` oriented by the positive `z` circle, the
positive knot meridian is the negative boundary of the complex `t` disk.
At the infinity corner, the finite disk coordinate is reciprocal to `u`, and
the normal frame is `w_f=u^b w`; therefore this positive meridian is exactly

```text
lambda = d0-b h0,
```

the cap slope from the marked-cap proof. This fixes the orientation shared by
the rank-one transfer relation and the new trace argument.

The source boundary after the retained fillings is `S3`, with the missing
cap solid torus having core `K_cap`. Since `a=1`, its core is a regular
Seifert fibre, oriented by `h`. In the knot exterior `H1` is generated by the
positive meridian `lambda`, so

```text
h = -AB lambda.
```

For the standard genus-one Heegaard convention, the regular-fibre push-off
of the positive torus knot `T(A,B)` has class
`ell_K+AB lambda` in the exterior, whereas the class for the mirror
`T(A,-B)` is `ell_K-AB lambda`. Hence the actual knot is
`T(A,-B)`, up to reversing its orientation. With
`h=ell_K-AB lambda` and `m_M=h+lambda`, the outgoing handle filling slope is

```text
m_M = ell_K+(1-AB)lambda,
```

so the integer trace framing is `n=1-AB`. This uses the attaching trace, not
only the diffeomorphism type of its outgoing boundary.

## 3. Stein domain and inherited Chern class

The finite map makes `f0=|P|^2+|Q|^2` proper on `Y`. Taking a sufficiently
large regular value above the compact critical locus gives a level-set core
isotopic, through the marked logarithmic collar, to `W_Y`. If a Morse
exhaustion is desired for the Stein-cobordism discussion, a generic small
strictly plurisubharmonic perturbation supplies it without changing the
domain or the almost-complex homotopy class.

An algebraic closed embedding `i:Y -> C^N` gives the proper strictly
plurisubharmonic function `psi=||i||^2`. For small positive `epsilon`, the
regular sublevel of `f0+epsilon psi` is obtained from the `f0` core by a
collar isotopy: on the interior `f0+epsilon psi` is uniformly close, and on
the collar the old transverse field remains positive. It is therefore a
compact Stein domain in the affine Stein surface `Y`, and its complex tangent
bundle is `T_Y` restricted to the core. The isotopy transports the marked
disk/torus and preserves the Chern class. No claim that the displayed smooth
2-handle is itself a Legendrian Stein handle is needed.

On `X`,

```text
dP wedge dQ = kappa dx wedge dy,
```

so the holomorphic two-form is nowhere zero there. Since `Y` is smooth and
`M` is the only omitted prime, its divisor is exactly `(e-1)M`: a nonzero
holomorphic section on a smooth surface has a pure codimension-one zero
divisor, so there is no extra isolated zero outside `M`. Thus, in ordinary
integral cohomology of `Y` (not compactly supported cohomology),

```text
K_Y = (e-1)[M],       c1(TY)=-(e-1)[M].
```

This class can be evaluated on the compact trace generator; no compact-support
ambiguity is involved. The Seifert surface in the `B4` lies in `X` and is
disjoint from `M`, while the handle core intersects the cocore `Delta=M`
transversely once. Orienting the generator `Sigma` accordingly gives

```text
[M].Sigma = 1,
|<c1(TY),Sigma>| = e-1.
```

The pairing is primitive because it is the core--cocore pairing, not an
inference from a Picard-group identity alone.

## 4. Exact Stein-trace inequality and tau convention

The primary Mark--Piccirillo--Vafaee source is arXiv:1710.08346v1,
`https://arxiv.org/html/1710.08346v1#S3`, Section 3. Theorem 3.1 states
that for the 2-handle cobordism `W_n(K):S3 -> S3_n(K)`, any spin-c structure
whose map `HFhat(S3) -> HFhat(S3_n(K))` is nonzero satisfies

```text
|<c1(s),[Sigma]>| + n <= 2 tau(K).
```

Immediately before that theorem, the authors state that the canonical
spin-c map of a Stein cobordism is nonzero when the incoming boundary is the
standard `S3`. A small ball around a minimum of a Stein exhaustion is such an
incoming standard ball; an ambient smooth isotopy moves it into the chosen
zero-handle of the trace. Therefore the inequality applies to the inherited
Stein structure on this smooth `X_n(K_cap)`, without assuming that the
particular normal-disk attachment is Legendrian.

The tau convention was checked in the primary Ozsvath--Szabo paper,
`https://msp.org/gt/2003/7-2/gt-v7-n2-p02-p.pdf`: Corollary 1.7 gives

```text
tau(T(A,B)) = (A-1)(B-1)/2       (A,B>0, gcd(A,B)=1),
```

and Lemma 3.3 gives `tau(reflection K)=-tau(K)`; the paragraph preceding
that lemma records orientation independence. Therefore

```text
g=(A-1)(B-1)/2 >= 1,
tau(T(A,-B))=-g.
```

Substitution is exact:

```text
n+|c1.Sigma| = (1-AB)+(2AB-A-B-2) = 2g-2,
2 tau(K_cap) = -2g.
```

The Stein inequality would force `2g-2 <= -2g`, i.e. `4g<=2`, contrary to
`g>=1`. The ordinary adjunction bound alone would allow equality here; the
negative mirror tau sign is the load-bearing obstruction.

## 5. Hostile controls and independent arithmetic oracle

The non-Keller rank-zero family is consistent with its stated failure
boundary. For

```text
P=x^2+y^k,  Q=x^3+(3/2)xy^k,
```

elimination gives the monic relations `x^3-3Px+2Q=0` and
`y^k=P-x^2`, hence degree `3k`; direct differentiation gives
`Jac(P,Q)=-(3k/2)y^(2k-1)`. The missing line `y=0` has normal index `2k`,
residue degree one, and rank zero at the origin. Its local length is `3k`,
the cusp `(t^2,t^3)` has delta `1`, and the rank-zero local surplus is
`2(2k-1)-3k+1=k-1`. Removing the line leaves `C times C*`, not the literal
source `A2`; the B4 and primitive-trace adapters therefore fail exactly
where claimed. This is a non-Keller control, not a counterexample.

For the affine-plane controls
`Y_k=(P1 times P1) minus Gamma_k`, `Gamma_k` of bidegree `(k,1)`, the
coordinate calculation gives

```text
dx wedge dy = u^(2k-2)/(1-z u^k)^2 du wedge dz,
K_Y=(2k-2)M,
v=F_z-kF_x,  v^2=-2k,  v.M=1.
```

Thus the trace data are `n=-2k`, `|c1.Sigma|=2k-2`, and left side `-2`;
for the unknot `2tau=0`, so the Stein inequality is satisfied. This confirms
that Steinness or a positive canonical order alone is not the contradiction.

The independent script `independent_oracle.py` checks 1,651 exact arithmetic
assertions for the end family, the rank-zero control, and the `Y_k` control
(Python 3.14.6; SHA-256
`ca61e68389c355e7ff8c4efebaf6fe4cf54d10fd0bae90e13e81e5ce4010b0a0`). The
unmutated run and the `mirror` and `drop-pairing` mutations all print `PASS`;
the mutation runs pass because they verify that the corresponding mutated
data remove the contradiction. They are controls for the arithmetic only,
not evidence for the source topology.

## Required audit fields

```text
FIRST BAD BRIDGE: none at the frozen, explicitly scoped hypotheses.

REPLACEMENT ARGUMENT: none required. The only useful exposition repairs are
to state explicitly that the horizontal boundary of N_Delta lies on partial
W_Y, that the vertical D2_t times S1_z is the 2-handle attaching region,
and that the large Stein level is chosen above the compact critical locus.

CONDITIONAL SUFFIX THAT SURVIVES: the full contradiction (4.2), conditional
on H1--H2, the actual C/201--202/C/126 interfaces, and the marked-cap/end
calculus. The rank-zero non-Keller family and Y_k controls survive unchanged.

UNNECESSARY DEPENDENCIES: no rank-one local model, no Legendrian attachment,
no abstract Seifert filling in place of the source, and no determinant-only
trace identification is used by the new obstruction.

NON-CLAIMS: no unrestricted R1 or JC2 closure; no result for multiple missing
primes, higher residue degree, singular Y, reducible support, or special
infinity; no polynomial counterexample.

REOPENING CONDITION: reopen if the common-resolution comparison is not a
pair-level diffeomorphism to the source B4, if the cap convention does not
identify lambda with the positive knot meridian in the same marked frame, or
if the Stein-domain realization does not carry the ambient c1 class to the
trace generator. Also reopen outside the exact one-prime smooth
residue-one/coprime source contract.
```
