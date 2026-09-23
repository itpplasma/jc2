# Independent Luna review: the `d=8, g=4, G=16, s=1` cell

23 September 2026. **INDEPENDENT-PASS-WITH-SCOPE** for the stated conditional
application: an original-plane Keller pair satisfying the listed degree data
is invertible. The short proof applies the previously reviewed fixed-output
degree-`<32` theorem directly. The requested Lemma S/H16 descent also checks
out. This does not eliminate other `d=8` cells, establish the chart for every
row-8c source, or prove unrestricted JC2.

## Frozen inputs and provenance

- Base: `471bded6192a30024ac9cfe607c4f0661b59c6d2`.
- Frozen worktree patch SHA256: `d00283d62e2b669a2cb60ba83296dd5a82b45e2ccc32a6a326f49b6f2e4e563f`.
- Candidate `s1-proof.md` SHA256:
  `aebe930834d3e6346608f351af3b2ca97524f532e3cdaa56b548a354a20cbe04`.
- Theorem T proof/review SHA256: `4c860ea1de5d19a4d9f1e8fe14a43714ee6f58559eb6bb6af499abadcfa00365`,
  `8395c4fc961cd7d11062bfbad3c5d9d15427636fd2be0c82587fe1c631793df3`.
- Fixed-output proof/review SHA256: `8806409f09fc1a55cd8b477dcce102234d482a373b98f4cecf23050182bd37e6`,
  `7a56a632c522c754dc943e57daac2677db876091ac9b6f6d24b8f67f55b768a8`.

I checked the frozen candidate hash against the file. The two cited dependency
reviews explicitly pass their respective results at the scopes used below.

## Theorem T transfer and direct application

At `d=8`, `g=4`, the definitions give `r=d/g=2` and `n=sg=4` when `s=1`.
Theorem T's degree-ratio conclusion is
`deg P : deg Qtilde = r : s`; with `G=gcd(deg P,deg Qtilde)=16`, this yields
`(deg P,deg Qtilde)=(rG,sG)=(32,16)`. This is the same global pair of
polynomial coordinates named in Theorem T and its reviewed pole-transfer
input. `Qtilde=Q-E(P)` is a polynomial output in `C[f,u]`, regardless of the
degree of the original `Q`; the shear changes target outputs, not the source
ring or its coordinates.

The fixed-output result says that any plane Keller pair with one output of
ordinary total degree below 32 is invertible, with no upper bound on the mate.
Apply it to `(Qtilde,-P)`: its Jacobian is the same nonzero constant as that
of `(P,Qtilde)`, and `deg Qtilde=16`. There is no hidden requirement that the
low-degree output be first or that the other degree be bounded. The target
shear `(P,Q)->(P,Q-E(P))` is a polynomial automorphism, so
`C[P,Q]=C[P,Qtilde]`; invertibility of one pair is equivalent to that of the
other. Composing its polynomial inverse with the inverse shear supplies both
two-sided composition identities for `(P,Q)`, hence all four coordinate
identities. The cited threshold proof is an ordinary-polynomial argument in
the full source ring `C[f,u]`, precisely the carrier here; no chart ring is
substituted for it.

## Independent reconstruction of the requested descent

Assume `(P,B)` noninvertible with `deg_u P=8`, `deg_u B=4`, and constant
Jacobian; write `A=lc_u(P)` and `b=lc_u(B)`. The coefficient of `u^11` in
the Jacobian gives `4A'b-8Ab'=0`, so `(A/b^2)'=0` and `A=c b^2` for
`c in C*`. Thus `R=P-cB^2` is a polynomial target shear, its `u`-degree
is below 8, its total degree is at most 32, and the Jacobian remains
nonzero constant. If `R=0`, the Jacobian of `(B,P)` vanishes. If `R` has
`u`-degree zero, then `R=R(f)` and `J(B,R)=-B_u R'(f)` cannot be a nonzero
constant: it is zero or has positive `u`-degree. Hence its degree `m` is
between 1 and 7.

When `m=4`, applying the same leading-coefficient calculation to `(B,R)`
shows `lc_u(R)=c'lc_u(B)` with `c'` constant. The further legal shear
`C=R-c'B` lowers the degree below 4. Degree zero is again impossible, so
after these shears the mate degree `j` lies in `{1,2,3,5,6,7}`. No polynomial
in `B` can lower it: positive-degree terms of such a polynomial have
`u`-degrees that are positive multiples of four and cannot cancel the
leading term of `C`. Thus the reduced-mate condition in Lemma S holds for
the pair `(B,C)` with `d=4`, and `4` does not divide `j`.

Lemma S now yields `deg C/deg B=j/4`. Since `deg B=16`, this gives
`deg C=4j`. Under the assumed counterexample, H16 requires
`16 <= gcd(16,4j)=4 gcd(4,j) <= 8`, impossible. The shears preserve the
literal generated target ring and noninvertibility, so this contradiction
applies to the original pair. This route does not reuse the marked-chart
inequality after shearing.

## Control and scope

The stated tame control is a valid positive control. Put `w=u+f^4`,
`B=w^4+f`, and `P=B^2+w`. Directly, `J(P,B)=-1`. Its inverse is
`w=P-B^2`, `f=B-w^4`, `u=w-f^4`, which verifies both compositions. The
transformed degree gcd `gcd(16,4)=4` does not trigger H16 because this is an
automorphism, not a counterexample. It must remain accepted as valid Keller
data.

The decisive inputs are specific to a complex plane polynomial ring: H16 and
the reviewed Lemma S have those hypotheses. The three-dimensional control in
`docs/control-normalization.md` is outside them, so it is not rejected or
classified by this result. The conclusion is only the exact `s=1` degree
cell, conditional on the already reviewed exact chart/Theorem T application.
No new computation is load-bearing. **First bad bridge: none found.**
