# Independent Luna Max review: marked shears and subgroup normal form

**VERDICT: PASS-WITH-SCOPE.** I found no unsupported bridge in the three
algebraic claims made by the frozen proof. The source-coordinate theorem is
conditional where it refers to an actual Keller source. It proves no source
existence, full-stabilizer classification, or JC2 conclusion.

## Frozen candidate

- Base commit: `de4c2a107186eeec260021c83740fa3a409a2290`.
- Candidate: `research/connector-20260924/marked-shear-normal-form/proof.md`.
- Candidate SHA-256: `604d7458464c9153faccfdf975bd80f1d80b74c9e517991b41db908f552224ec`.
- The candidate bytes and base match the assignment. This review applies to
  that proof only; T06 is a separate downstream scope check.

## Reviewed scope and first bridge

I checked (i) source automorphism and full-J transport; (ii) the literal
`t=xy`, `B=x^(m+1)y^m`, `B=c+ts`, `s=ell+tw` chart; (iii) extension from
monomials to all finite polynomials in `y^N0 C[y]`; (iv) the support-width
formulas and the subgroup-coset normal form; and (v) the stated limits on
global source application and the full stabilizer.

**First bad bridge: none within those claims.** The decisive calculations
below support the stated scopes. The conditional phrase “actual polynomial
Keller pair” is essential: composition supplies a new actual pair if one
already exists, but the proof constructs none.

## Independently reconstructed equations

For `phi_h(x,y)=(x+h(y),y)`, the inverse is `phi_{-h}` and
`det Dphi_h=1`. Thus

`J(F o phi_h)=(JF o phi_h) det Dphi_h = kappa`.

Because `phi_h` is a bijection of the source and the target coordinates do
not change, image, target nonproperness set, generic field degree, and
injectivity are preserved. The induced source-field isomorphism over the
same target identifies the finite normalizers; it does not identify
unverified auxiliary markings by itself.

Set `epsilon=h(y)/x`. In the literal chart, `x=B/t^m` and
`y=t^(m+1)/B`, so for `h=sum_{n>=N0} a_n y^n`,

`epsilon = sum a_n t^((m+1)n+m)/B^(n+1)`.

At `B=c+ts`, `c!=0`, `B` is a unit and
`ord_t(epsilon)>=L0=(m+1)N0+m`. Direct substitution gives

`t'=t(1+epsilon)`, `B'=B(1+epsilon)^(m+1)`,

`s'-s = [B((1+epsilon)^(m+1)-1)-t*s*epsilon]/[t(1+epsilon)]`,

and therefore `s'-s=O(t^(L0-1))`. With `s=ell+tw`,

`w'-w = ((s'-s)/t - w*epsilon)/(1+epsilon)`,

so `w'-w=O(t^(L0-2))`. Also `t'/t=1+O(t^L0)` and
`B'-B=O(t^L0)`. These orders preserve the specified residue coordinates
and any fixed finite jet after raising `N0` enough. For functions with fixed
poles the cutoff must include the pole order, as the proof says. These are
local chart statements; they do not transport an unverified global
NQ/TD/T identification, minimal-degree condition, or unrelated Q54 marking.

For width, each monomial expands as

`x^i y^j -> sum_k binom(i,k) x^k y^(N(i-k)+j)`,

with diagonal exponent
`(i-j)-(N+1)(i-k)`. The unshifted terms retain the old maximum
`n_plus(P)`, and shifted terms cannot exceed their originating exponent.
If `d=deg_x P>0`, `r=deg_y a_d`, then for sufficiently large `N` the
unique top pure-y degree is `Nd+r`, while every x-containing term has
larger diagonal exponent than its corresponding pure-y term. Hence

`n_plus(P_N)=n_plus(P)`, `n_minus(P_N)=-(Nd+r)`,
`W(P_N)=n_plus(P)+Nd+r`.

The axis degrees are `deg P_N(0,y)=Nd+r` and
`deg P_N(x,0)=deg P(x,0)`. Thus the stated capacity is eventually
`C(P_N)=n_plus(P)-deg P(x,0)`: it is constant along this sufficiently-high
shear tail, but need not equal the original capacity. This conclusion
requires `deg_x P>0` and does not by itself transport a separate strict
capacity hypothesis through an arbitrary normalizing shear.

For the subgroup normal form, under `x -> x+h(y)` the leading coefficient
`a_d` stays fixed and the next coefficient becomes
`a_(d-1)+d*a_d*h`. Its Euclidean quotient by `d*a_d` changes from `q` to
`q+h`, with the same remainder. Since every allowed `h` lies in
`y^N0 C[y]`, its low-degree part is zero. Removing the quotient terms of
degree at least `N0` therefore gives a canonical pair in each coset: from
the sheared representative the normalization is `-q_high-h`, and the
total source shear is the same `-q_high`. No division by a nonunit is used
as a coordinate change. This proves uniqueness for this additive subgroup
only.

## Exact replay

I ran an independent SymPy replay with a multi-term `h` and a separate
polynomial support example. It is a finite calibration, not the proof of
the all-degree statements.

- Command: `timeout 120 python3 research/coord-20260924/marked-shear-normal-form/review-luna-max/check_review.py`
- Exit: `0` (under one second).
- Checker SHA-256: `e40ced2801e2b4a2d6d3d362145ddfd72444bf44eb38aa942392f5a3fa089c4f`.
- Output SHA-256: `a99758fbee565e61aa1748772edb171e8d40260ce47dee30caa3784ff5676399`.
- Saved output: `research/coord-20260924/marked-shear-normal-form/review-luna-max/check_review.out`.

The replay reports `ord(epsilon)=11`, `ord(s'-s)=10`, and
`ord(w'-w)=9` for `m=3,N0=2`; it also verifies `n_plus: 3->3`,
`n_minus: -5->-33` for `d=4,r=1,N=8`, and invariance of the normalized
pair under another allowed shear.

## Nearby controls, nonclaims, and recommendation

The independently reviewed S17 packet is the narrower actual-source
control: `research/coord-20260924/row8c-shear-width-control/proof.md`
(SHA-256 `ce02e79f8cbcd2ad43083d25ac640d625bf162036217aa4e8dea75780b926812`)
and `review-luna-low.md` (SHA-256
`962d2756c26f18b706e40e2f870f1e095175d50fc98dc47d9505c7295d4f87bb`).
Its fixed split chart has `m=2,c=1`, poles `(2,3)`, the stated leading face
and complete active-projection premise. That review supports full-J source
composition, exact selected-prime transport, and unbounded width conditional
on such a source; it does not construct one or refute a reduced-coordinate
bound. The separate S18 review,
`research/coord-20260924/row8c-width-orbit/review-luna-low/review.md`
(SHA-256 `e3566faa199dbb0ad565594a85b71bbf524548ecad7aff58792fd021c2757951`,
candidate-patch SHA-256
`4e540b04ae05a0ffb7c94acc7451eb4d5fefb5e03c27f2949011de9831c42ed1`),
is only an affine stabilizer calculation. It leaves nonlinear polynomial
composites and the full marked stabilizer open. Neither control replaces
this proof's own calculation, and neither licenses a full-stabilizer
conclusion here.

The proof does not establish a full polynomial-stabilizer normal form,
termination of alternating Jung–van der Kulk normalizations, a numerical
minimum-width bound, preservation of the S16 strict-capacity margin by the
chosen normalizing shear, an actual row-8c source, or a JC2 proof or
counterexample. In particular, the finite-width polar consumer still
requires its global width and capacity hypotheses on the transformed whole
pair.

**Downstream recommendation:** accept this as a scoped algebraic
source-shear and subgroup-coset normal-form result. Any consumer may use the
high-shear orbit to rule out a coordinate-free width cap on a nonempty
shear-stable carrier. A reduced-coordinate or polar consumer must separately
prove preservation of every required marking and recompute the complete
output supports and capacity. Do not infer that the full marked stabilizer
is the upper-shear subgroup.
