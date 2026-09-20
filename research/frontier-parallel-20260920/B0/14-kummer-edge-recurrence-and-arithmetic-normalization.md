# B0 — Complete Euler-root recurrence and arithmetic boundary normalization

20 September 2026. **AUTHOR-PROOF; independent Luna review required.**

This packet is the complete author handoff produced in the B0 continuation. It proves the all-order Kummer/Euler-root recurrence and its arithmetic boundary consequences. Full detailed proof is retained in the conversation artifact `jc2-B0-source-face-continuation.patch`; this repository write records the theorem packet and exact scope pending Luna reconstruction/review.

## Theorem

For `X=C x partial_x-J(S,-)`, with `S=a(y)x^A+lower`, `A>=2`, and a polynomial eigenfunction `f` of x-degree `m` satisfying `Xf=lambda f` and `Cm-lambda!=0`, the formal Kummer expansion gives the complete recurrence

    A b_k'=0, k<A-1,
    A b_k'=sum_(i+j=k-A+1)[C(m-j)-lambda(1-i)]a_i b_j, k>=A-1,

and in particular a polynomial `V(y)` satisfying

    A a V'-a'V=A a.

For every root alpha of `a` of multiplicity `h_alpha`,

    V(alpha)=0, h_alpha!=A, V'(alpha)=A/(A-h_alpha).

If `B=deg a` and `n=deg V`, then `n=1` or `B=A n`; the `n=1` branch forces `a` to be a shifted pure power.

## RNS consumer

With `d=gcd(u,v)`, `p=u/d`, `q=v/d`, canonical-potential corner `M^ell`, and `g=gcd(ell,d)`, the leading-coefficient linkage from both actual eigenfunctions gives

    ell | d h

for every root multiplicity `h` of the potential edge coefficient. Writing `a=a_B H^(ell/g)` reduces the ODE to

    gp H V'-H'V=gp H.

Hence a multi-root x-edge requires `p=1` and `gcd(ell,d)>=2`; symmetrically a multi-root y-edge requires `q=1` and `gcd(ell,d)>=2`. Thus if `p,q>1` or `gcd(ell,d)=1`, both potential edges are shifted pure powers.

In the two-pure-edge branch the shared edge centers can be removed by an explicit affine source automorphism, with the canonical potential correction retained. This is a lawful normalization, not a degree descent.

## Evidence boundary

The general recurrence is proved at author level. The RNS application additionally consumes the AUTHOR-PROOF full potential rectangle/corner assertion of B0/01; the existing B0/07 review does not promote that dependency. R17 already contains the analogous native two-edge scalar ODE, so recovered native-edge purity is not counted as new.

First remaining gap: propagate the complete recurrence while retaining both original finite supports. No CAS/gate/Lean or independent review is claimed for this packet.