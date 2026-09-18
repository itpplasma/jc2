# R29 note 20 — `[3,3]` coupling on the `B=0` stratum

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_3_3_Bzero_coupling.py`.

This note treats only the fixed packet-13 `q=3, ell=0, r=2` opposite-face
partition `[3,3]` on the stratum where the global quadratic first band is
identically zero. It does not close the nonzero-`B` allocations, the other
partitions, or unrestricted JC2.

## Literal position-honest family

Let the two actual triple roots be `u=a` and `u=c=a+h`, with `h!=0`, and set

```text
A0(u)=(u-a)^3(u-c)^3,
B0(u)=0,
D0(u)=lambda,        lambda!=0.
```

The packet-13 `C0(u)` and `E0(u)` are reconstructed from the global
coefficient relations. At either root, `F=Psi_v` has a smooth local branch
after the local coordinate `v=u-root`; no source translation is used.

The reviewed triple-root local bundle supplies the branch-complete bound
`I_root<=14`. It also gives: nonzero local `C0` implies contribution `4`;
no finite common tangent implies `6`; and a simple common tangent contributes
`6+nu`, with the first Hensel coefficient `k1` identically zero. Because
`lambda!=0`, the projective tangent at infinity is absent here.

## Necessary conditions for both roots to exceed 8

At `a`, write `w` for the finite common tangent. The local cofactor is
`v^3(v-h)^3`, so its constant term is `f=-h^3`. For `B=0`, the common-tangent
equations are

```text
C1(a)=3h^3/w^2,
lambda=-2h^3/w^3.                                  (1)
```

At `c`, write the tangent as `rho*w`. The corresponding equations are

```text
C1(c)=-3h^3/(rho^2 w^2),
lambda=2h^3/(rho^3 w^3),
rho^3+1=0.                                          (2)
```

If both local contributions exceed `8`, both local `C0` jets vanish, both
finite tangent conditions (1)--(2) hold, and both second Hensel coefficients
`k2` vanish.

## Exact shared-jet certificate

Impose `C(a)=C(c)=0` and solve for the two global low coefficients of `C`.
Writing `c2` for the remaining global quadratic coefficient, the exact local
derivatives are

```text
C'(a)=h(38a^3+56a^2h+22ah^2-c2+2h^3),
C'(c)=-h(38a^3+58a^2h+24ah^2-c2+2h^3).              (3)
```

The first equation in (1) solves for `c2` because `w!=0`. Substitution of the
second equation in (2) leaves

```text
E=2a(a+h)rho^2 w^2+3h(rho^2-1).                    (4)
```

Substitute these jets into the literal local Hensel coefficient `k2` at both
roots and reduce the second equation modulo `rho^3+1`. The exact
characteristic-zero ideal in `Q[rho,w,a,h]` has Groebner consequences

```text
h^5 w^2,
h^4(rho+1),
(2a^2w^2+2ahw^2+3h rho+3h)/2,
(rho+1)(rho^2-rho+1).                               (5)
```

Since `h!=0` and `w!=0`, (5) is impossible. Thus both roots cannot have
contributions exceeding `8` on the `B=0` stratum. Combining this obstruction
with the reviewed bound `I<=14`, at least one root contributes at most `8`
and the other at most `14`:

```text
I_a+I_c <= 8+14=22 < 24.                             (6)
```

This closes the `B=0` stratum of `[3,3]` at the stated exact-computation
scope. The nonzero-`B` strata still require their own shared-band allocation
analysis.

## Evidence status and nonclaims

The local alternatives and the implication from simultaneous `k2=0` to the
finite system are AUTHOR-PROOF, using the reviewed local bundle. The jet
identities and Groebner certificate are EXACT-COMPUTATION-SCOPED over `Q`.
No finite-field inference or generic dimension count is used.

Not established here: nonzero quadratic `B` allocations for `[3,3]`,
`[3,2,1]`, other partitions, other q=3 cells, `r>2`, `ell=1`, the immersed
endpoint, or unrestricted JC2.

Run:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_3_3_Bzero_coupling.py
```
