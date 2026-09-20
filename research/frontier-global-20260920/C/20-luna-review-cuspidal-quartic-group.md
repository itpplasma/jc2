# Luna review: marked two-cuspidal quartic group

**Review date:** 2026-09-20.  **Verdict:** **PASS WITH SCOPE**.

This is an independent review of C/14 and its GAP checker.  The scoped claim
is correct: the displayed affine model has the displayed marked affine group,
and the stated proper polynomial parametrization class reduces to that model
by an explicit affine change of source and target.  The result is not a claim
about arbitrary quartics having two cusps, nor about a projective complement.

## Frozen inputs

The review was frozen against research `HEAD`
`3f93fddef6a014d43f2d67fb44f349a651ebc419` (20 September 2026), with the
following uncommitted source objects unchanged on recheck:

| input | SHA-256 | git blob |
|---|---|---|
| `C/14-cuspidal-quartic-marked-group.md` | `2a0b7821343248863723f1566e5c49b1ca0e1487954a00aaceb4b380be8bf233` | `2211b27fdc732df813c0c2a0140ee1a20654c281` |
| `C/check_cuspidal_quartic_group.g` | `aaebe1ef32fc8a1d83bdd9203cb681d0c5c297c99e84ad2dcf755d88c829da91` | `c7a432dbbd2a568f93eb506e6b03e448ec92de73` |

No author file was changed.

## Reconstructed algebraic adapter

For p=t^3-3t and q=t^4-2t^2, direct exact symbolic arithmetic gives

\[
 \operatorname{Res}_t(u-p,v-q)=-u^4-(6v-2)u^2+v(v-3)^2=-F(u,v),
\]

and

\[
 \operatorname{Disc}_v(F)=-27u^2(u-2)^3(u+2)^3.
\]

The derivative/common-root calculation gives the two cusps at parameters
t=1,-1, with images (-2,-1),(2,-1), and

\[
 p''q'''-q''p'''=96
\]

at both parameters.  The difference factorizations in C/14 imply that the
only nontrivial parameter collision is t=-u, t^2=3, giving the node
(0,3); the other factor forces t=u=±1, contrary to t≠u.
Thus the singularity and discriminant statements do not rest on a
fingerprint.

For the normal-form assertion, let the two distinct ordinary cusp parameters
be sent affinely to 1,-1.  Since the cubic coordinate has these two
simple derivative roots, scaling and translating its target gives
p=t^3-3t.  The degree-four coordinate then has

\[
 q'=(t^2-1)(4At+B),\qquad
 q=At^4+(B/3)t^3-2At^2-Bt+C,
\]

with A≠0.  Scale and translate q, then apply the invertible shear
q ↦ q-(B/(3A))p; this gives q=t^4-2t^2.  Hence every curve
with exactly the explicitly stated proper (3,4) parametrization and two
ordinary cusp parameters is affinely equivalent to the model.  This is the
precise scope needed for the abstract (B_4) conclusion.

## Independent polynomial-topology replay

With Sage 10.9, I ran (90-second timeout):

```text
sage -c 'R.<p,q>=QQ[]; F=p^4+(6*q-2)*p^2-q*(q-3)^2;
 from sage.schemes.curves.zariski_vankampen import braid_monodromy,
 fundamental_group_from_braid_mon; bm=braid_monodromy(F)[0];
 G=fundamental_group_from_braid_mon(bm,simplified=False,projective=False,
 puiseux=True); print("braids=",bm); print("relations=",G.relations())'
```

It exited 0.  Output SHA-256 was
`f4cb77afd62111fe2f004ea004041a15478086e210953eb699a44a18bc71c508`, with
empty-stderr SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The braid output was exactly

```text
[(s0*s1)^2*s0^3*(s1^-1*s0^-1)^2,
 s0*(s1*s0*s1*s0^-2)^2*s0^-1, s0^3]
```

and the unsimplified relations, in the order returned, were

```text
x2^-1*x1^-1*x0*x1*x2*x1^-1*x0*x1*x2^-1*x1^-1*x0^-1*x1
x2^-1*x1^-1*x0^-1*x1*x0*x1*x2*x1^-1*x0^-1*x1^-1*x0*x1
x1*x0*x1*x0^-1*x1^-1*x0^-1
```

These are C/14's (R_1,R_2,R_3), respectively, under
(a,b,c)=(x_0,x_1,x_2).  projective=False is the affine computation and
`simplified=False` preserves the marked fiber generators.  This is an exact
arithmetic, reproducible Sage computation of the polynomial Zariski--van
Kampen data; “certified” here must not be read as a kernel/formal
verification of Sage itself.

The full `braid_monodromy(F)` replay also returned the same list together with
the routine's exact bookkeeping tuple.  The GAP checker independently checks
the braid-group product, and the exact braid relation gives

\[
 \beta_{-2}\beta_0\beta_2=(s_0s_1)^4
\]

in B_3, as claimed.  No cover enumeration or local-singularity-only
inference is used.

## Independent Tietze replay and markedness

I ran

```text
timeout 60s gap -q research/frontier-global-20260920/C/check_cuspidal_quartic_group.g
```

under GAP 4.16.1-dirty.  It exited 0 (stdout SHA-256
`6471f8fcd186526d997164ffc8cff84a06680f2e6d790e5a95eec2f3cb57279b`; the
only stderr was empty, SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).
The four printed stages end in

```text
[ c^-1*a*c*a^-1,
  b*c*b*c^-1*b^-1*c^-1,
  b*a*b*a^-1*b^-1*a^-1 ]
OK: fixed meridians a,b,c; product=(s0*s1)^4
```

Thus the final presentation is exactly

\[
 \langle a,b,c\mid ac=ca, bcb=cbc, bab=aba\rangle,
\]

the standard Artin presentation B_4, and the protected-generator
Tietze image is `[a,b,c]`.  The checker reports a package-manager info line
but has exit status 0; this is not an error.

I also attempted a separate GAP `GroupHomomorphismByImages` check in both
directions between the raw and standard presentations, using the identity on
the three named generators.  That bounded attempt exceeded the roughly
30-second tool window and was killed without a result.  It is not presented
as evidence.  It is unnecessary for the scoped conclusion because the
successful protected-generator Tietze chain is itself the reversible
isomorphism certificate; the direct Sage replay independently supplies the
raw relators.

## Review disposition

There is no first invalid bridge and no repair required.  The exact conclusion
that survives review is:

* the canonical affine model has marked group
  pi_1(C^2 minus V(F)) = <a,b,c | aba=bab, bcb=cbc, ac=ca> = B_4;
* every image in the explicit proper degree-(3,4), two-ordinary-cusp
  parametrization class is affinely equivalent to that model and therefore
  has the same abstract group;
* the named meridians are transported literally only for the canonical
  Sage fiber basis (or after an explicitly supplied affine/fiber transport
  for another exported sample).

The remaining boundary is methodological, not a mathematical gap in this
scope: Sage and GAP are external exact-computation replays rather than
kernel-checked proofs.  The note does not claim arbitrary two-cuspidal
quartics, a projective group, a centered-quartic Lefschetz theorem, or an
unwritten identification of another sample's meridian triple.
