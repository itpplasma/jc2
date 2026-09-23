# Independent review: additive-potential obstruction

23 September 2026. Fresh Astra Low review, independent of the author.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.**

Frozen base: `820fd1481f4177e85b51e7c608d52599c3d0e4ff`.
The reviewed `../proof.md` has new-file binary patch SHA-256
`531cfe5d37075f902399d95f61c377730ae336bd58923c9527548529bea1fab1`,
computed with `git diff --no-index --binary /dev/null` from the repository
root. The digest was checked during review and reconfirmed before writing
this report.

## Scope and reconstruction

On `B=C[x,v,w]/(x^2w-v(v-1))`, every
`F=phi(w)+f(x)+h(2v-1)`, for arbitrary complex polynomials `phi,f,h`,
has no regular mate with nonzero constant Poisson bracket.

**FIRST BAD BRIDGE: none within this scope.**

For `deg phi<=1`, each retained-line restriction has degree at most one.
The reviewed boundary theorem applies even when high-degree `h` raises the
global normal-form `w` degree. For `deg phi>=2` and `f'(0)=0`, a root of
`phi'` supplies the stated actual critical point on `x=v=0`: the relation
gives `dv=0` in the cotangent space, while `x,w` are local coordinates.

If `deg f=1`, its weight-one top is nonzero and unique. D0 Lemma P1 applies
with surface exponent two, including arbitrary zero and negative tails.
Its finite polynomial shear descent excludes a regular mate; no critical
point conclusion is imported from it.

For `n=deg phi>=2` and `deg h<=2n`, reducing powers of `z=2v-1` via
`z^2=1+4x^2w` gives top normal-form coefficient
`L(x)=c_n+4^n h_(2n)x^(2n)` and no `v w^n` term. This coefficient is
nonzero at zero; every nonzero root is simple, since its derivative can
vanish only at zero when the second term is present. Thus Corollary VL-B
applies literally with `M=n,N=2n`. All lower coefficients are allowed by
that corollary. This branch excludes rational mates as well.

In the remaining case `m,n>=2`, `f'(0)!=0`, `d=deg h>=2n+1`, the polar
polynomial has degree `2n+m` in `x` and constant nonzero leading
coefficient. Thus `x` is integral over `C[z]` on each component. No
component is vertical over the `z` line: specialization at any constant
`z` leaves this nonzero leading coefficient. No component is lost entirely
by removing `x=0`, since `P(0,z)=-2nc_n T^n` is not identically zero.
Hence each projective normalized component has a place over `z=infinity`.

At a finite omitted place, integrality makes `x` finite, and omission from
the chart means `x=0`. The polar polynomial forces `z=+1` or `-1`.
Writing `p=ord(x)>0`, the equation
`x f'(x)=2w phi'(w)` excludes a pole of `w`. If its limit is nonzero,
that limit is a root of `phi'`, and the equation gives
`ord(phi'(w))=p`, regardless of the root multiplicity. Consequently the
second summand of `F_z` has order `-p`. If the limit is zero, with
`k=ord_0(phi')` and `r=ord(w)>0`, the same equation gives
`p=(k+1)r`, and that summand has order `-(k+2)r`. In both cases the
regular summand `h'(z)` cannot cancel the pole.

At infinity, bounded `x` would force a pole of `w` through
`z^2=1+4x^2w`, contradicting the polar equation. Thus `x` has a pole;
the polar equation then forces a pole of `w`. Their orders obey
`mp=nr` and `2q=2p+r`. These give exactly the displayed orders in the
proof, including
`lambda=((2n-1)m-2n)/(2n+m)`. For `m,n>=2`,
`0<lambda<2n-1`. The pole order of `h'(z)` is
`(d-1)q>=2nq`, so its leading term cannot cancel the other summand.

The rational function `F_z` therefore has a pole on each complete
normalized polar component, hence a zero. Every omitted place is a pole,
so such a zero maps to an actual finite complex point with `x!=0`.
Normalization singularities do not obstruct this conclusion: the rational
function is the pullback of a regular chart function, and its zero gives
`F_z=0` at the image, where the polar equation also gives `F_x=0`.
Since `(x,z)` are local coordinates on the smooth surface, this is an
actual critical point. A nonzero constant bracket mate is impossible.

## Dependency closure and applicability

I read the exact variable-leading proof and its Astra review, the D0
balanced-three-layer proof and its Luna review (including W and P1), the
boundary-line proof and its Astra review, the prior three-weight polar
proof and its Astra review, and `docs/control-normalization.md`.

The variable-leading proof SHA-256 is
`ab24b1d2492a4cdc440a15187a00669a3c9d4ddde0d37dcb0fad1f311e77e80a`;
the D0 proof SHA-256 is
`29ab76daa6b62708f3006fa6fe73a930591d41f5f8d37b99bd07022d55f7539b`.
Both match their existing independent reviews. This review preserves those
reviews and checks the present adapters at their exact hypotheses. The
boundary application uses the reviewed restriction-degree conclusion;
its classical plane-line theorem is reused through that unchanged review,
not claimed as a new primary-source audit here.

The parameter change `V=v/a,W=w/a^2` preserves the additive family and
rescales the bracket by a nonzero constant. No plane-source realization,
trace regularity, target normalization, or larger native-ring membership
is needed. The dimension-three control is unaffected: this proof uses the
particular surface relation and complete normalized polar curves, not a
dimension-free invertibility implication.

## Novelty, execution, and limits

The high-degree argument extends the earlier three-weight polar family to
arbitrary `phi,f,h`, including multiple negative and positive layers and
arbitrary roots of `phi'`. The low-degree and elementary branches reuse
existing exclusions. Historical priority and equivalence under arbitrary
surface automorphisms remain unresolved.

This is a written proof audit. No CAS or ambient checker was run by this
reviewer, and no computational result is claimed. The proof digest and
the two dependency digests above were recomputed. Only this review file
was written; no proof, checker, authoritative status, commit, or push was
changed by the reviewer.

**REPLACEMENT ARGUMENT:** none required.

**CONDITIONAL CONSUMER:** a literal additive-potential member of a proposed
regular bracket-one pair, including a nonzero constant pencil member,
excludes that pair. Producing such a member universally remains open.

**UNNECESSARY DEPENDENCIES:** source-plane decoding, field trace transfer,
and the stronger native conclusions of D0 are not used.

**NON-CLAIMS:** no critical point assertion for every additive member; no
general rational-mate exclusion; no arbitrary-pair normalization; no
unrestricted surface-pair exclusion or JC2 conclusion.

**REOPENING CONDITION:** a change to the carrier, decisive polar equation,
degree split, imported hypothesis, or source application requires renewed
scoped review. Genuinely mixed monomials outside the additive class need
new input.
