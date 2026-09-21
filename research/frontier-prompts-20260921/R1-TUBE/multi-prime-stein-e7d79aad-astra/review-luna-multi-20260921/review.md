# Independent audit: two actual missing primes and the Stein trace

21 September 2026.  Fresh independent review of the frozen Astra packet.  I
did not edit the author packet, `PLAN.md`, the proof graph, the route ledger,
or any authoritative status file.

## Freeze and reviewed scope

The candidate is
`research/frontier-prompts-20260921/R1-TUBE/multi-prime-stein-e7d79aad-astra/`
at source base
`9bd39d2f2a72c5efe857b325cf759927806ebc99`, with frozen worktree patch
digest
`befe07163582535642fc9a95145f619293efb12756467a2bfc817ce01e7b0bde`.
The four load-bearing candidate hashes agree with `freeze.md`:

| file | SHA-256 |
|---|---|
| `README.md` | `7c1d22de079d20b0a35d5660d0a58418a7f4c1631319a6a8501b502b44d68e26` |
| `affine-control.md` | `138e290c15d230bdf92bd4660e676c6a528af05f1d092368b1c17c2292cd561b` |
| `check_arithmetic.py` | `e27817075f1fb9b697d04bcac72c865f52e1608eb5203a29ee2b0660e70c73` |
| `proof.md` | `a17c1a14af30b44638d667b880ea16a223711c6b141863dca545a0409a86923e` |

I read `AGENTS.md`, the live `PLAN.md`, the BP23 research workflow, the
one-prime actual-cap proof and its reviews, the rank-zero one-prime Stein
proof/review, C/201--202, C/126, the marked-collar repair and its review, and
only T123 `actual-gluing/07-global-transfer-and-six-cap-patterns.md` at the
scoped transfer-comparison boundary.  The direct source hashes named by the
candidate were checked against the live files.  T123 source producers were
not imported as theorems.

The reviewed claim is exactly the following conditional source exclusion:

> An original polynomial Keller source with smooth actual normalization `Y`,
> complete irreducible coprime end degrees `2<=r<s`, and exactly two smooth
> residue-one missing primes is impossible.

Here `d=mu-e_1-e_2` is the retained degree, and an unramified missing prime
with `e_i=1` remains a missing boundary component.  The result is not a
claim about multiple primes beyond two, singular `Y`, higher residue degree,
reducible support, special infinity, or unrestricted JC2.

## Verdict

**VERDICT: PASS (scoped, with the named actual-source interfaces as inputs).**

**FIRST BAD BRIDGE: none at the frozen, explicitly stated scope.**

The new two-corner adapter, pair-level `B4`, signed two-handle trace, and
three cap-pattern conclusions reconstruct without an unsupported
load-bearing implication.  The inherited C/201--202/C/126 and marked-cap
statements are used only at their reviewed scopes.  The arithmetic oracle
below is independent evidence for the equations and controls only; it is not
evidence for the topology.

## 1. Retained labels and the trivial regular-fibre action

The actual-source factorization from C/201--202 is the needed one:

```text
X=A^2  ->  Y=Spec(A)  ->  A^2_target,
```

with `X` an open immersion, `Y` finite and normal, no isolated omitted
points, and the full reduced SNC boundary in a completion.  C/126's reviewed
tree argument applies because the source boundary plumbing is the actual
source `S^3`, not an abstract filling.  It gives rational boundary
components, a tree, one infinity attachment for each missing `M_i`, and no
finite intersection between distinct missing primes.  Since the packet
assumes the `M_i` smooth, their closures are disjoint `P^1`s meeting the
connected infinity subtree once each; an additional path between the two
closures would make a cycle.  The two corner neighborhoods can therefore be
chosen disjoint in one completion.

Let `R_0` be the actual retained sheet set in the generic peripheral frame.
The regular fibre `h_t` of the coprime `(r,s)` end is central in the actual
torus-knot exterior group.  The outer-exterior inclusion onto the global
complement group is the reviewed statement; it is the exterior inclusion,
not the cyclic fibre loop by itself.  Hence `z=rho(h_t)` is central in the
actual transitive sheet image.

The required set invariance is geometric and literal.  The fibre loop lies
in the same peripheral tube, so it preserves `R_0`, including its
retained/missing distinction; centrality preserves every transported branch
retained set and their common intersection in the fixed connector frame.
The local C/31 formula then makes each actual source-fibre set `n_p`
`z`-invariant.  If `o=ord(z)`, centrality and transitivity make every
`<z>`-orbit have length `o`, so `o` divides `mu`, `d=|R_0|`, and every
`n_p`.  The source Euler identity

```text
1 = mu*chi(A^2-C) + d*chi(C-Sing(C)) + sum_p n_p
```

then forces `o=1`.  This does not replace `R_0` by a meridian fixed set:
when `e_i=1`, the missing one-cycle is fixed by the meridian but is still
absent from `d` and from the retained local intersections.  Thus all `d+2`
actual end tori are retained fixed tori plus the two missing cycles of
lengths `e_1,e_2`, with the two latter cycles kept even when unramified.

## 2. One simultaneous two-corner collar and the literal caps

Use one normalized parameter on the target end.  Residue degree one for both
missing primes means that, after the same normalization of the end,

```text
Q=u_i^(-s),       P|_{M_i}=u_i^(-r) A_0(u_i),
```

at both corners.  The pulled-back target volume has divisor
`(e_1-1)M_1+(e_2-1)M_2` on `Y`.  In the corner coordinates the volume order and
adjunction on `Mbar_i` give

```text
Mbar_i^2=-b_i,       A_i^vol=e_i*b_i-2,
k_i=e_i*b_i+r+s-1,
P=u_i^(-r)(A_0(u_i)+u_i^(k_i) w_i^(e_i)),
```

with `Q=u_i^(-s)`.  Projective regularity gives `k_i+s-r>=0`, so after
shrinking both product corners the same homogeneous target exhaustion is
exactly `|Q|^2` on both full corners.

The target replacement is one isotopy, not two componentwise motions:

```text
A_t(u)=(1-t)A_0(u)+tA_0(0),
T_t(u,eta)=(u^(-r)(A_t(u)+eta),u^(-s)).
```

Root separation from `gcd(r,s)=1` gives disjoint labelled `eta` disks for
all `t`.  The compactly supported vector field with `dQ/dt=0` and
`dP/dt=u^(-r)(A_0(0)-A_0(u))` on the inner disks fixes both `Q` and the
labelled `eta`; ODE uniqueness gives the literal identity on both corners.
Consequently there is no unrecorded independent rewhiskering or normal
twist.

On the source, set `H=log(f composed with pi_bar)` and choose one plumbing
exhaustion `H_0` with the same logarithmic coefficients and with
`H_0=H=-2s log|u_i|` on both disjoint full corners.  The common positive
radial field and

```text
Z_t=-(H-H_0)V_0 / d(H_0+t(H-H_0))(V_0)
```

identify the levels.  Since `H-H_0` is identically zero on both product
corners, this one flow fixes both coordinate markings pointwise.  A common
small `eta` radius `delta` and

```text
rho_i=(delta*epsilon^(-k_i))^(1/e_i)
```

give the two actual source solid tori
`|u_i|=epsilon`, `|w_i|<=rho_i`, `eta=u_i^(k_i)w_i^(e_i)` over the same target
tube.  Properness and the separated finite end components allow one choice
of the small constant for both components and all retained components.
Because each `Mbar_i` is a one-ended `P^1`, its part outside the infinity
disk is a closed disk.  Its full normal disk bundle is therefore a genuine
cap on this same torus.  Finite retained intersections with a missing disk
remain inside the full normal neighborhood; they do not puncture the cap.

This is the needed simultaneous source construction.  It is stronger than
two independently chosen collar isotopies and does not assume a split link.

## 3. Pair-level `B4`, two handles, primitive pairings, and `c_1`

Let `E_full=B_infty union Mbar_1 union Mbar_2`.  It is the full boundary of
the literal original plane `X`.  A common smooth resolution between `V` and
the standard `P^2` compactification of `X` has all centers outside `X`.
At a smooth boundary point or a boundary crossing, retaining the full
reduced transform makes the blowup change only the interior of the plumbing
neighborhood; its complement pair is unchanged up to an oriented
diffeomorphism.  Induction therefore gives

```text
W_X=V-int(N_E_full) ~= B^4.
```

This is a pair-level statement, not the invalid converse “boundary is
`S^3`, hence `B^4`.”

The two disjoint normal disk bundles `N_Delta_i` restore `W_Y` from this same
`B^4` as two ordinary smooth 2-handles.  The attaching curves are the
positive normal circles `K_i`; no Legendrian presentation is assumed.  On
the oriented torus of `K_i`, let `m_i` be the positive normal/attaching
parallel and `d_i,h_{0,i}` the positive base and normal circles.  The local
cap calculation gives

```text
h=(k_i/e_i)h_{0,i}-d_i,
lambda_i=d_i-b_i h_{0,i}=a_i m_i-h,
a_i=(r+s-1)/e_i > 0.
```

The now-trivial fibre monodromy makes the one-turn lift close, hence
`e_i | k_i` and `a_i` is an integer.  The local outward-normal calculation
fixes `lambda_i` as the positive meridian of `K_i` in the incoming source
`S^3`; it is not a sign selected from a desired determinant.

The capped Seifert surface for `K_i` gives a closed embedded surface
`Sigma_i` in the two-handle trace.  The handle/cocore products give

```text
H_2(W_Y;Z)=Z*Sigma_1 direct-sum Z*Sigma_2,
[M_j] . Sigma_i = delta_ij.
```

Thus the basis is integral and primitive.  Since the Keller volume on smooth
`Y` has exact divisor `(e_1-1)M_1+(e_2-1)M_2`,

```text
c_i=<c_1(T_Y),Sigma_i>=1-e_i.
```

The adjunction theorem is applied to the interior of the compact Stein
domain obtained from the same core by the logarithmic level isotopy and a
small strictly plurisubharmonic algebraic perturbation.  The classes above
are nonzero already in this Stein core's `H_2`, so the homologically trivial
sphere exception does not apply.  The external statement checked here is
Forstneric, Appendix Theorem II, pp. 91--92:
<https://users.fmf.uni-lj.si/forstneric/papers/2003J.Geom.Anal.pdf>.

## 4. Oriented link, transfer, and the full matrix

Let `L=r+s`, let `A_1,...,A_t>=2` be the genuine inherited cone orders, and
let `D=product A_j`.  The base of the pulled-back Seifert fibration has
`d+2` boundary circles.  Filling the actual source boundary gives `S^3`,
so its base has genus zero and at most two genuine cones.  Existing orders
and exceptional cap orders are coprime whenever there are two.

The positive target relation and transfer in the same marked frame are

```text
[h_t]=r*s*[m_target],
sum_all_tori [m_j]=mu/(r*s)*[h].
```

After the retained meridian fillings, this is the relation for the literal
exterior of `K_1 union K_2` in the source `S^3`:

```text
[m_1]+[m_2]=mu/(r*s)*[h].
```

The integral Seifert presentation of the actual filling gives, with
`Pi=a_1*a_2*D`,

```text
E_fill=mu/(r*s)-1/a_1-1/a_2,
Pi*|E_fill|=1.
```

The orbifold Euler equation is

```text
-d-t+sum_j 1/A_j = mu*(1/r+1/s-1).
```

Using `d=mu-e_1-e_2` and `e_i*a_i=L-1` gives

```text
L*E_fill=-t+sum_j 1/A_j-1/a_1-1/a_2 < 0,
E_fill=-1/Pi,
L=Pi*(t-sum_j 1/A_j+1/a_1+1/a_2).
```

In the actual oriented link exterior write `ell=lk(K_1,K_2)`,
`[ell_1]=ell*lambda_2`, `[ell_2]=ell*lambda_1`, and
`m_i=ell_i+n_i*lambda_i`.  Substituting into
`h=a_i ell_i+(a_i n_i-1)lambda_i` and the transfer relation yields

```text
ell=-D,
n_1=(1-a_2 D)/a_1,
n_2=(1-a_1 D)/a_2.
```

Therefore the actual trace matrix and inherited Chern vector are

```text
Q = ((1-a_2 D)/a_1, -D),
    (-D, (1-a_1 D)/a_2),
c = (1-e_1,1-e_2).
```

This derivation uses the incoming source `S^3`, the same attaching link, and
the actual cap slopes.  It does not infer a four-dimensional trace from the
outgoing three-manifold and does not set the off-diagonal linking to zero.
The standard oriented action
`(z_1,z_2)->(exp(i A theta)z_1,exp(-i B theta)z_2)` confirms the signs:
regular fibres are `T(A,-B)`, two regular fibres link `-AB`, and the order-a
axis links a regular `T(a,-A)` by `-A`.

## 5. The three cap-pattern conclusions

### Both caps regular

Here `a_1=a_2=1`; `t=0,1,2` are the only possibilities.  The corresponding
degree equations are `L=2`, `L=3A-1`, and `L=4AB-A-B`.  The first is already
incompatible with `r+s>=5`.  In every regular case

```text
Q=((1-D,-D),(-D,1-D)),
c=(2-L,2-L).
```

The two oriented regular fibres cobound an embedded annulus over an arc in
the Seifert base avoiding cone points.  Push its interior into the `B^4` and
cap by the two handle cores, with opposite orientations.  This is an
embedded sphere in the primitive nonzero class `Sigma_1-Sigma_2`, and

```text
S^2=(1,-1)Q(1,-1)^T=2,
<c_1,Sigma_1-Sigma_2>=0.
```

Generalized Stein adjunction would require `2<=-2`; this is a genuine
embedded contradiction.  No genus or Floer sign is needed.

### Exactly one cap exceptional

Relabel `a_1=a>1`, `a_2=1`, and write `A` for the one inherited order, with
`A=1` when none exists.  The equations give

```text
L=2aA-a+A,
e_1=2A-1+(A-1)/a,
e_2=a*e_1,
Q_11=(1-A)/a,
c_1=1-e_1.
```

An integral source trace forces `a|(A-1)`.  The order-a axis is an unknot;
its capped disk is an embedded sphere in the primitive class `Sigma_1`, and

```text
Sigma_1^2 + |<c_1,Sigma_1>| = 2A-2.
```

This is `0` even in the unramified inherited-order-free case `A=1`, hence
always exceeds the Stein sphere bound `-2`.  The missing `e_i=1` case is
therefore retained rather than silently discarded.

### Both caps exceptional

There are no inherited genuine orders.  The equation is `L=a_1+a_2`, and

```text
Q_11=(1-a_2)/a_1,
Q_22=(1-a_1)/a_2.
```

If `a_1<=a_2`, then `Q_22` is strictly between `-1` and `0`, so it cannot be
the integral framing of a smooth 2-handle.  Equivalently, the cap equations
would require `a_2 | (a_1-1)`, impossible for `1<a_1<=a_2`.  Thus this pattern
is excluded before adjunction by the actual trace integrality.

These are exhaustive because the filled source sphere has at most two
genuine orders.  The first two rows supply the required embedded surfaces;
the third is an integral-trace contradiction, not a numerical census.

## 6. Affine control and independent oracle

The control

```text
Y={xz=y(y^2-1)},
X=Y\(M_+ union M_-),
```

is smooth affine and contains the literal plane by
`(x,t)->(x,xt,t(x^2t^2-1))`.  The compactification as the blowup of
`P^1 times P^1` at `(0,0),(0,1),(0,-1)` gives the two primitive classes
`v_+=E_0-E_+`, `v_-=E_0-E_-` and the actual matrix
`[[-2,-1],[-1,-2]]`.  The form `dx wedge dy/x` is a nowhere-zero holomorphic
two-form on `Y`, so the actual Chern vector is `(0,0)`; the three displayed
spheres have square `-2` and satisfy adjunction with equality.

The finite map through `(u,v)=(x,z)` and
`G(u,v)=(v^2+u,v^3+(3/2)uv)` has degree nine, but on the literal plane

```text
Jac(P,Q)=(3/2)*x*(3*x^2*t^2-1).
```

The retained critical divisors are exactly the lost Keller datum.  They also
invalidate treating this as the etale whole-Seifert source.  Thus the
control is hostile to false carrier/Chern/link inferences while not being a
Keller counterexample.

The independently written `independent_oracle.py` uses a different finite
calibration range (orders through 17), derives the matrix from the two
peripheral coordinate expressions, checks the compactified intersection
lattice and all polynomial identities over `Q`, and runs mutations for
dropping Chern pairings, shifting framings, splitting the link, deleting a
retained critical factor, assigning the false Keller Chern vector, and the
null-homologous sphere exception.  Its exact receipt is in
`oracle-run.txt`; the run passes 602 patterns and all eight mutations.  This
is bounded arithmetic/control evidence only and is not substituted for the
topological proof.

## Required audit fields

```text
VERDICT: PASS (scoped)
REVIEWED SCOPE: the frozen two-smooth-prime, residue-one, coprime actual-Keller
  source contract, conditional on the reviewed C/201--202, C/126, and
  marked-cap/source-boundary interfaces
FIRST BAD BRIDGE: none
EVIDENCE: one retained-deck Euler argument; one two-corner marked collar;
  pair-level B4 and two ordinary handles; signed link/framing comparison;
  primitive cocore/Chern pairings; embedded annulus and exceptional-axis
  spheres; exact affine control and independent oracle
REPLACEMENT ARGUMENT: none required
CONDITIONAL SUFFIX THAT SURVIVES: the entire two-prime obstruction at this
  exact source scope; all displayed lattice equations remain a conditional
  trace obstruction if a source adapter is later withdrawn
UNNECESSARY DEPENDENCIES: no split-link assumption, no Legendrian handle
  presentation, no outgoing-boundary-only trace inference, no T123 source
  producer, no finite arithmetic census as topology
NON-CLAIMS: no singular/higher-residue/reducible/special-infinity case, no
  more-than-two-prime theorem, no unrestricted JC2 completion or counterexample
REOPENING CONDITION: reopen if the two missing closures are not disjoint
  one-ended disks in one full source completion; if the common level flow does
  not fix both marked corners in one frame; if the common-resolution pair is
  not a `B4`; if a cap slope has the opposite relative meridian sign; if the
  cocore pairings are not primitive; or if the Stein-core realization is only
  an abstract filling rather than the actual complex `Y`.
```
