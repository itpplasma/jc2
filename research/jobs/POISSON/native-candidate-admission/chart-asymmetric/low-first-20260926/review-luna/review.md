# Independent Luna audit: sparse chart asymmetry and one critical exclusion

## Freeze and scope

Audited `/tmp/jc2-low-first-20260926/review-chart-asymmetric/{result.md,critical-control.md}` with the copied `freeze.json`. The immutable base is `8d79d4c75b1371c08145689836c485408e20c8ab`; frozen patch SHA-256 is `01fb8a621e1a78fd35ce373d9f97cee01a91c208deb3363f965faedbbee2322b`. The two file hashes in the manifest were independently recomputed and match. No candidate or shared state was changed.

**VERDICT: PASS** for both reviewed claims, each with its stated scope.

**REVIEWED SCOPE:** (i) the sparse `{-2,+1,+3}` family and its orbit under the specified Poisson shears `S_h:(q,w) -> (q,w+q^2h(q))` and reflection `R:(q,w)->(-q,1-w)`, conditional on the final image lying in the same exact-quadratic-profile class; (ii) existence of a whole-plane critical point for the single parameter choice `lambda=a=c=1`, `b=d=0`, `u=0`, `v=1`.

**FIRST BAD BRIDGE:** none in these scopes.

## Sparse family and chart moves

In the localization the family is `q^-2 H(w)+qK(w)+q^3L(w)`, with `H=lambda w^3(w-1)` and exact quadratic `K,L`. Under `w -> w+q^2h(q)`, write `h=sum h_iq^i`. Direct Taylor expansion gives coefficients at weights 0, 1, 2, 3 respectively

`H'h0`, `K+H'h1`, `H'h2+(H''/2)h0^2`, and `L+H'h3+H''h0h1+K'h0`.

Here `h_i` are scalars. Since `H'` has degree exactly three, vanishing of weight 0 forces `h0=0`; absence of weight 2 then forces `h2=0`. Exact quadratic degree at weight 1 forces `h1=0` (its cubic coefficient cannot cancel against `K`), and exact quadratic degree at weight 3 forces `h3=0`. Thus the two profiles, including their centers, are unchanged by a shear that sends this representative back into this class.

For compositions, direct calculation gives `R S_h R=S_{-h(-q)}`. Hence reflection normalizes the shear subgroup and any word reduces to one shear and at most one reflection. This justifies using the direct coefficient test even if an unreduced word's intermediate representatives leave the sparse class. Reflection sends the centers to `1-u,1-v`; consequently `(u-v)^2` is invariant. The asymmetry conclusion is therefore valid for the specified generated moves, not for arbitrary automorphisms of `B2`.

Ring membership and decoding also check directly: `q^2r=w(w-1)` under the given decoder, so `q^-2H=lambda r w^2` is native, and the displayed decoded expression is polynomial on all of `A2`.

## Exact critical-point exclusion control

For the specified point, differentiating `f=q^-2w^3(w-1)+qw^2+q^3(w-1)^2` gives the displayed `A=q^3 f_q` and `B=q^2 f_w`. I independently recomputed the exact resultant over `Z[w,q]`; it is precisely

`w^10(w-1)^2 P(w)`

with the displayed degree-13 polynomial `P`. The coefficient list agrees term for term. `P(0)=-59049` and `P(1)=4`, so the fundamental theorem of algebra supplies a root `w*` with `w*!=0,1`. At this specialization the q-degrees remain 5, with leading coefficients `3(w*-1)^2` and `2(w*-1)`, both nonzero. Thus resultant zero gives a finite common root `q*`, not merely a projective root at infinity. Also `A(0,w*)=-2(w*)^3(w*-1)!=0`, so `q*!=0`. These checks dispose of the `w=0`, `w=1`, and `q=0` division/degree strata used in the argument.

Set `r*=w*(w*-1)/(q*)^2`; this satisfies the surface equation. To lift, choose either square root `delta` of `w*` and set `x*=q*/delta`, `y*=(delta-1)delta^2/(q*)^2`. Then `D=1+x*^2y*=delta`, `q=x*D=q*`, `w=D^2=w*`, and `r=2y*+x*^2(y*)^2=r*`. In particular the lift uses no zero denominator: `delta!=0`, `q*!=0`.

As an independent behavioral check, substituting the decoder into the native polynomial gives the identity

`F(x,y)=f(q(x,y),w(x,y))`,

and direct symbolic differentiation verifies both chain-rule gradient identities. The decoder Jacobian is `det d(q,w)/d(x,y)=2x^2D^2=2q^2`, nonzero at the lifted point. Therefore `df=0` implies the decoded polynomial has a plane critical point. A polynomial map with a constant nonzero Jacobian cannot have such a point, so this one parameter point admits no such mate.

## Required output fields

**EVIDENCE:** Taylor coefficients and subgroup normalization above; independently recomputed resultant and endpoint values; exact decoder identities, lift, chain-rule gradients and nonzero Jacobian. Exact symbolic calculations used SymPy integer polynomial arithmetic; no numerical root approximation is needed.

**REPLACEMENT ARGUMENT:** none required.

**CONDITIONAL SUFFIX THAT SURVIVES:** the packet's negative conclusion for the one selected parameter point follows in full. The sparse-family asymmetry survives precisely for the recorded shear/reflection subgroup and the exact sparse-class return condition.

**UNNECESSARY DEPENDENCIES:** none of the wider JC2 route ledger or source-transfer results is used.

**NON-CLAIMS:** this does not exclude all parameters in the asymmetric family, find a mate, establish arbitrary-`Aut(B2)` orbit separation, or prove a terminal JC2 result.

**REOPENING CONDITION:** for broader orbit separation, supply a proved generator/classification statement covering arbitrary native automorphisms; for family-wide critical exclusion, prove an all-parameter resultant/common-root statement with its exceptional strata.
