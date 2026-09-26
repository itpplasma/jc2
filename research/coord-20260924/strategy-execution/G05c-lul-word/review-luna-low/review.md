# Independent Luna Low review: G05c `L U L`

**VERDICT: PASS WITH SCOPE.** The successive factorizations and D0 order
obstruction are correct for every `m,n,r>=2` and `abc!=0` in the literal
marked chart. The result is a local marking calculation for this one
three-factor word. It is not an actual Keller-source construction or a
full-stabilizer theorem.

## Frozen packet and inputs

The freeze names base commit
`de4c2a107186eeec260021c83740fa3a409a2290`, candidate SHA-256
`fd47be22f6cbd96785195757877ea6f31bb464a4f7ee4d490d17d0ac07a0997c`,
and patch SHA-256
`f9150ad73875ffb456e3d5d4ea6413dc3469863f618a09d41f21854cabfa1e28`.
The base resolves in Git and both packet hashes match. All 11 source hashes
listed in the freeze match: frontier, PLAN, mathematical contract, G05 result,
review and freeze, G05b result, review and freeze, plus the marked-shear
proof and review. `proof_context.py --frontier --tree` returns the live
frontier tree; G05/G05b/G05c are local coordination packets not named graph
nodes, so a node query is not an independent evidence source. The exact
candidate, both prior proofs and reviews, original marked-shear theorem and
review, and triggered source-transfer/computation contract were read.

## Independent reconstruction

Work in the D0 completed local field with `B=B0+O(t)`, `B0!=0`; hence `B`
is a unit. For the lower shear `L_r`,

```text
x1 = B t^-2,
y1 = t^3/B + c B^r t^-2r
   = c B^r t^-2r (1+alpha),
alpha = t^(2r+3)/(c B^(r+1)).
```

Thus `ord(alpha)=2r+3>0` and `1+alpha` has residue one. For
`U_n` set

```text
gamma = B^(1-rn) t^(2rn-2)/(a c^n),
D = (1+alpha)^n + gamma.
```
Factoring `a y1^n` from `x2=x1+a y1^n` gives exactly

```text
x2 = a c^n B^(rn) t^(-2rn) D,
y2 = y1 = c B^r t^(-2r)(1+alpha).
```
Indeed `x1/(a y1^n)=gamma/(1+alpha)^n`. Now
`ord(gamma)=2rn-2>0`, so `D` also has residue one. This yields
`ord(x2)=-2rn` and `ord(y2)=-2r`, with nonzero leading coefficients.

For the last lower shear, factor `b x2^m` out of
`Y=y2+b x2^m`. The exact remaining factor is

```text
lambda = B^(r(1-mn)) t^(2r(mn-1)) /
         (a^m b c^(mn-1)),
F = D^m + lambda*(1+alpha),
X = x2 = a c^n B^(rn) t^(-2rn) D,
Y = b a^m c^(mn) B^(rmn) t^(-2rmn) F.
```
Here `ord(lambda)=2r(mn-1)>0`; hence `F` has residue one, and
`ord(Y)=-2rmn`. All leading coefficients are nonzero monomials in
`a,b,c,B0`, so there is no parameter choice under the hypotheses that
cancels any leading coordinate term.

Multiplying the final coordinates gives

```text
t' = a^(m+1) b c^(n(m+1)) B^(rn(m+1))
     t^(-2rn(m+1)) D F,
B' = a^(2m+3) b^2 c^(n(2m+3)) B^(rn(2m+3))
     t^(-2rn(2m+3)) D^3 F^2.
```
Both unit products have residue one. Therefore

```text
ord_D0(t') = -2rn(m+1),
ord_D0(B') = -2rn(2m+3).
```
The first is strictly negative, not the required marked order `1`. Since
the leading coefficient of `t'` is
`a^(m+1)b c^(n(m+1))B0^(rn(m+1)) != 0`, cancellation is impossible.
D0 suffices; E/M is not needed. The computation is an exact Laurent
substitution, not a finite test or a source-transfer argument.

## Scope and surviving classes

Combining only the reviewed scopes: G05 excludes the nonlinear `U L U`
three-factor family; G05b excludes nonlinear `U L` and `L U` two-factor
families; this packet adds nonlinear `L U L`. Thus those four displayed
families fail this D0 marking. The original marked-shear result still
establishes only its high-tail upper-shear subgroup (and the separate
residue-only affine scope in its cited controls).

There is no bad bridge inside G05c. The first unsupported bridge is from
these individual word calculations to arbitrary reduced Jung words. In
particular, length four, affine factors and their interactions with
nonlinear factors remain open; no general cancellation/monotonicity
principle has been established. The first untested nonlinear reduced-word
length is four (both alternating orientations and their allowable endpoint
patterns need separate treatment); affine-only cases with exponent one are
also outside the three packets. No surviving untested word is thereby
shown to preserve the marking.

No source adapter transfers this local calculation to an actual Keller
source, and no JC2 consequence follows. The result correctly states those
limits.
