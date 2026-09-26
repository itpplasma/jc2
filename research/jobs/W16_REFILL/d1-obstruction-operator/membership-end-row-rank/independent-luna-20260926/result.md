# Independent Luna reconstruction: membership and endpoint rank

26 September 2026. **Fixed-array reduction passes; repeated-root varying-
P elimination remains blocked.** Consumer `W16_INTEGRALITY`. Scope is the
unchanged selected q=1 marked source
`I=C[s,t] intersect C[1/s,s+s^3*t]`, with `p=dh>=3`, `q=dk`,
`gcd(h,k)=1`, fixed nonzero leading data
`A0=alpha*r^h`, `B0=beta*r^k`, and the complete finite arrays. No source to
cover transfer, chart admission, q>1 claim, W16 closure, or JC2 conclusion.

## Independent reconstruction

Set `A=z^p P(s,1/z)`, `B=z^q Q(s,1/z)`,
`N=h*A*B_z-k*B*A_z`, `D=p+q-2`, and
`U=h*P*Q_t-k*P_t*Q`. Direct differentiation and `hq=kp` give
`U=-t^D*N(s,1/t)`, with `deg_z N<=D`. In `C(s)[[z]]`,

```text
V=B^h/A^k,   V(0)=lambda=beta^h/alpha^k,
V'/V=N/(A*B).
```

Both `A,B` are units there. Characteristic zero gives
`ord_z(N)>=D-1` iff `V-lambda=O(z^D)`, which coefficientwise is exactly
`deg_t(Q^h-lambda*P^k)<=w`, `w=dhk-D`. This is a polynomial identity
criterion: the fraction field is only used in the derivation and no root of
`r` is removed. The first coefficient is

```text
B0^(h-1)*[t]U = -D*A0*[t^w](Q^h-lambda*P^k).
```

Thus strictness is exactly `[t]U!=0` on the fixed leading profile.

The literal membership basis is
`E_(j,l)=c^a*s^b*t^(j-a)`, `l=3a+b`, `0<=b<=2`, `0<=l<=3j`,
where `c=s+s^3*t`. Its leading `t` coefficient is `s^l`. For any
`F in I_N`, the top chart coefficient forces `deg_s [t^N]F<=3N`;
subtracting these basis elements and descending proves spanning, while
distinct leading monomials prove independence. The degree-zero intersection
is `C`. Hence fixing `[t^q]Q=B0` leaves precisely a canonical lift plus
`I_(q-1)`, with `n=q*(3q-1)/2` free coefficients; all lower membership
rows are built into these coordinates.

For nonzero `F in I_(q-1)`, let `j=deg_t(F)` and leading coefficient
`f_j(s)`. The leading term of `U_P(F)` is
`h*(j-q)*A0*f_j*t^(p+j-1)`. Its coefficient is nonzero and its degree is
at least two since `p>=3`. Thus projection of `U_P(F)` to `t`-degrees at
least two is injective for every allowed `P`, including every repeated-root
or proper-power specialization. This proves uniqueness of a compatible Q
for fixed P, not its existence or Jacobian vanishing.

For ordinary coefficients `P=sum a_i*t^i`, `Q=sum b_i*t^i`, the full
Jacobian `K=P_s*Q_t-P_t*Q_s` satisfies
`J(P,Q^h-lambda P^k)=h*Q^(h-1)*K`. Under complete power support,
degree additivity (and cancellation in the polynomial domain if the left
side is zero) gives `deg_t K<=1`. Its actual endpoint rows are

```text
C0=a0'*b1-a1*b0',
C1=2*a0'*b2+a1'*b1-a1*b1'-2*a2*b0'.
```

Therefore the entire constant nonzero Jacobian is equivalent to
`C1=0, C0=kappa in C*`. This keeps `C0` itself when `b0=0`; the reversed
constant row `h*b0^(h-1)*C0` is not substituted for it.

With variables `v=(x,tau,kappa)`, the high-Wronskian rows, `[t]U-tau*S`,
`C1=0`, and `C0-kappa=0` form `M(P)v=b(P)`. Its homogeneous kernel is
zero at every permitted P: high rows kill x by injectivity, the tau row
kills tau since `S` is a nonzero polynomial, and the `C0` row kills
kappa. Thus every specialization has full column rank. If `Delta_I`
ranges over all maximal minors, exact feasibility with all nonzero
conditions is the union of their open patches where the augmented
`(m+1)`-minors vanish and
`Delta_I*N_tau,I*N_kappa,I*Hprofile != 0`. A zero pivot patch is covered
by another minor; neither a generic pivot nor rank alone excludes any P.

## Repeated-root extension and precise block

The patched criterion above is exact for the fixed-P all-support solve. The
additional varying-P discriminator has not been carried out. In the
repeated-root examples, the ODE/profile data specify leading and first
correction relations (for example, aligned e=2 or e=3 samples give
first-layer assignments for every resonance constant), but those are not
the polynomial coefficient ideal `E(theta)` in the full finite P-basis
variables together with its exact same-array elimination. The Euler identity
involves the first correction `Z=G1/G0-(w/p)A1/A0`; the available finite
prefixes do not eliminate this identity and all denominators into a full
P-only parameter ideal on the complete solve. Nor do they report augmented
compatibility-minor elimination with `tau`, `kappa`, and every profile open
condition retained.

Consequently there is no certified identity forcing the unique kappa
numerator to vanish on every maximal-minor patch, and no full-array point
with `tau*kappa!=0`. Existing d=2 exact controls are outside the residual
source range `d>=3`; the aligned d=3 checks through R2/J2 and top membership
rows are finite prefixes and are not points in the full-array feasibility
locus. The conclusion is a precise block, not a profile exclusion.

**Hostile falsifier / next same-source discriminator:** fix one explicit
retained profile, e.g. aligned quartic `e=2,a=0` with d>=3, and express
`P` in the complete `I_p` basis subject to `A0=alpha*(s^(2d))^h` and every
previously necessary first-correction/profile equation. Derive the exact
polynomial Euler ideal in those same variables (clear denominators only
with their nonzero factors recorded), then eliminate the augmented minors
separately on every `Delta_I!=0` patch, retaining
`tau*kappa*Hprofile!=0` and both endpoint rows. A unit certificate on the
whole open locus would exclude that profile; an exact point in it would
refute the proposed vanishing. Dropping zero-pivot strata, cancelling at a
root of `r`, or using the d=2 / finite-prefix controls as a universal
argument fails this test.

The `W16_INTEGRALITY` mechanism still missing is a source-side literal-ring
integrality producer or lawful descent. This calculation supplies neither;
it does not transfer q=1 conclusions to q>1 or source data to a cover.

## Freeze and validation limits

Task-start base after fast-forward refresh: `37388f81b2c79c3aee8eee9c73b23b2e9bc89d61`.
The shared ref advanced during this audit to `56000b69755e530d8d0edea905edad30603a469c`;
the listed mathematical input blobs were unchanged. Exact SHA-256 hashes:

```text
rules.md                         f9d62ad015b6134fb6a887e4b07017bb2426d3479b722cb34592ffe213b7926a
mathematical-contract.md         9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5
lead-continuation                70038059a69b1f5216645ed826b9b6df4c81877f1c461992cf939a2b29f3d281
euler-augmented-patch            a486dca6a6ecdc4746f4342ebe5b4e97778410821f8834798c650d2adb4ba069
lead-synthesis                   9016422de0bc17f34b3515e0216a5b7e76e7f92a72f52b11da27ef560e4bc5ec
worker-audit                     9395afaaca8ae0a5474e71a264395215a2c1eb41eead93b2888a609c91df1100
worker-audit-luna                e2984bd54c3a226524041b6a39158b9f6130b44c4f2bfa9b811385f6312570fd
frozen-Astra-result              628a14513f291a570fd2a8df3c5d18d00f9e5a4632b984689843b18b4e8f793a
frozen-Astra-verify.py           7b225897b406ab670c2026da4b8dfb6086946ba49731442ec24da088d47e8f60
frozen-Astra-freeze.json         18931685fdd53cc9dc6e759cf8f157db17f9a2a008b4494257ec5e25a6533cd8
strict-system                    7c80b8270331c9b4573b4feb77665400b50f4b26564fa9b39ce0f3c2c27ccc39
square-full-array                a89a27918ef6b9e576b020a7e1eba6ab4353903bb1853aadde8a426132b3e2cd
square-corrected-J2              352799ad3140c3868e95c5698e3579bdd44722070ae95365dfe19cb871eb2f6a
```

The frozen Astra verifier's bounded exact controls are reported as passing in
the audited evidence. No new all-patch verifier or elimination was available,
so no finite computation is offered as evidence for the varying-P claim.
