# Higher Fittings: inherited cusp data and a coherent boundary test

26 September 2026. Author scoped no-go and narrowing; independent review required.
Job `B0/global-differential-lattice/fitting-global`; consumer `B0_NEW_GLOBAL_INPUT`.
Frozen initial HEAD: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
Archive: `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.

Mode: FALSIFY, then one boundary REPAIR. Terminal test: does a genuinely
higher/nonprincipal Fitting ideal of a complete source differential module
exclude the positive clean finite missing defects? Two specific candidates
are tested below. Neither does. This is not a no-go for all boundary modules.

## 1. The affine module has a real higher ideal, but it is inherited

Use the single canonical pair `R=C[P,Q] ⊂ S=C[x,y]`, `J(P,Q)=κ≠0`,
`L=Frac S`, and complete `T=Q^r−β^rP^s`, with `1<r<s`, coprime `r,s`.
The dual lifted coordinate derivations are `Dp,Dq`. The established cusp-log
frame and its dual are

    E=rP Dp+sQ Dq,  H=rQ^(r−1) Dp+sβ^rP^(s−1) Dq,
    θE=dT/(rsT),    θH=(sQ dP−rP dQ)/(rsT).

In particular `Ω¹_S(log T)=S θE ⊕ S θH`. No finiteness of `S/R`,
trace-perfectness, or normalization identification is used. Since `dP,dQ`
is also a basis of `Ω¹_S`, the COMPLETE quotient

    Clog=Ω¹_S(log T)/Ω¹_S

has exact presentation `S² --M--> S² --> Clog --> 0`, where

    M = [[rP,          sQ],
         [rQ^(r−1),   sβ^rP^(s−1)]].

The columns follow by evaluating `dP,dQ` on `E,H`. Direct minors give

    Fitt₀(Clog)=(T),  Fitt₁(Clog)=(P,Q),  Fitt_j(Clog)=S  (j≥2).       (1)

Thus the higher ideal is meaningful and usually NONPRINCIPAL. Its scheme
is exactly the inverse image of the target cusp origin. It is not a
cross-factor boundary restriction. This calculation is valid before any
factor is selected. Distinct actual affine factors are comaximal by the
étale/unibranch argument; their entire quotient modules split accordingly.

The second natural affine object, with `C=S/(T)`, has presentation

    C --(-sβ^rP^(s−1), rQ^(r−1))ᵗ--> C² --> Ω¹_C --> 0.

Its rank-one Fittings are `Fitt₀=0`,
`Fitt₁=(P^(s−1),Q^(r−1))C`, and `Fitt_j=C` for `j≥2`. This thicker
nonprincipal cusp ideal is also inherited. More generally, a finitely
presented module explicitly obtained by base change from the target has
Fittings obtained by the same base change: minors of its presentation
commute with ring homomorphisms. This statement does not classify arbitrary
source modules, pushforwards, or boundary lattices.

For the identity polynomial source `P=x,Q=y,r=2,s=3,β=1`, (1) gives
`Fitt₁=(x,y)`. The ideal therefore cannot universally be required to be
the unit ideal even for an automorphism. The triangular source
`P=x,Q=y+x²` gives `(x,y+x²)=(x,y)` and the same retained cusp calibration.

## 2. Complete exact-J controls, including retained cusp fibres

The original complete control is

    B=C[x,y,1/(xz)],  z=x²+1,  h=xy−1,
    P=z², Q=z³+h/(4x²z), J_(x,y)(P,Q)=1,
    T=Q²−P³=hg/(16x⁴z²),  g=h+8x²z⁴.

Both prime factors `h,g` are retained. Each quotient is
`C[x,1/(x(x²+1))]`, and `g−h=8x²z⁴` is a unit, so they are comaximal.
On their projective normalizations `P¹_x`, `z_i=±z`,
`η_i=dx/x`, `H_i=±z²/(2x²)`. Both have ALL missing points
`x=0,+i,−i,∞`; their defects are respectively `+1,−2,−2,+1`.
Here (1) has unit higher ideal because P is a unit of B. This does not
justify treating an empty retained cusp fibre as a source obstruction.

To test that distinction, keep EXACTLY this B and P,Q and translate only
the cusp centre. Write `U=P−2` and

    T*=Q²−U³,  a=(x²+1)²−2,  t²=a,  Q=t³,
    y=1/x+4xz(t³−z³).                                             (2)

The polynomial `a=x⁴+2x²−1` is squarefree and not a square in C(x).
Thus `q²−a³` is irreducible over C(x), hence over
`C[x,1/(xz)][q]`; T* is one actual prime in B. Its complete normalization
is the smooth genus-one curve `t²=a`, with the indicated missing points.
Indeed its double cover of `P¹_x` has four simple branch points, so
Riemann--Hurwitz gives `2g−2=2(−2)+4=0`.
The four roots of a give four RETAINED cusp points `t=0`; none has `xz=0`.
The higher ideal is now the proper ideal `(P−2,Q)B`, with all four cusp
points present. The quotient by it is reduced of length four, since a is
squarefree. Thus proper nonprincipal cusp data coexist with the defects.

With prime generator T* itself, `H=1`, and exact differentiation gives

    η=dx/(T*)_y=2xz dx/t³=dt/t²,   dt=2xz dx/t.

There are two missing points over EACH of `x=0,+i,−i`, six in total.
At these, t is finite and nonzero, `ord(dt)=1`, and `Δ=ord η=+1`.
There are also TWO missing infinity points, where t has pole order two
and `ord η=+1`. All four retained `t=0` points have `ord η=−2`.
The complete divisor degree is `8−2·4=0`, as required in genus one.
No other points are missing. The generic cusp fibre has degree four.
Rescaling T* by the unit `16x⁴z²` changes both η and H by the inverse
unit and preserves every defect. These are localized controls, never
polynomial-plane Keller sources or literal universal-RNS counterexamples.

## 3. Coherent boundary repair: the complete rank-two ramification module

Ordinary untwisted log extension is already false on the identity cusp
resolution. Instead test a different well-defined coherent boundary object.
For a smooth common compactification `fbar:W→Z` extending the morphism,
set

    N=coker(fbar* Ω¹_Z → Ω¹_W).                                  (3)

Its affine restriction to the actual Keller source is zero. It is the
full rank-two boundary differential comparison, with Fitt₁ measuring
corank at least two. This repair uses no questionable log containment.
For a rational map, a resolution is needed before (3) is defined; its
existence alone supplies no source-specific Fitting condition.

The complete control admits an explicit common compactification:

    B=C[x,1/(xz),q], q=Q,
    W=P¹_x × P¹_q,  Z=P¹_p × P¹_q,
    fbar(x,q)=((x²+1)²,q).

The actual open source is the complement of the FOUR vertical divisors
`x=0,+i,−i,∞` and the horizontal divisor `q=∞`. Keep exactly those
missing marks. Both original factors close as `q=±(x²+1)³`; the translated
cusp closes as (2). Thus all factors and every listed boundary branch live
in the SAME compactification. None is silently dropped or relabelled.

In any product-coordinate charts, the differential matrix of fbar is
equivalent to `diag(dp/dx,1)`, with the corresponding local coordinates
at infinity. The q direction remains an identity everywhere. Consequently

    Fitt₁(N)=O_W,  Fitt_j(N)=O_W (j≥1),
    Fitt₀(N)=O_W(−Ram(fbar)).                                    (4)

The vertical ramification multiplicities at `x=0,+i,−i,∞` are `1,1,1,3`.
For instance near infinity, `u=1/x`, `v=1/p` give
`v=u⁴/(1+u²)²` and `dv/du=4u³/(1+u²)³`. These are all critical fibres;
the horizontal `q=∞` adds none. Formula (4) remains true at their
intersections with all cusp closures, regardless of curve singularities.
The module is defined on the smooth ambient surfaces without resolving
those curves, and includes their full closures and separate branch marks.

Thus all genuinely higher Fittings of this coherent boundary module are
trivial while the original two-factor control AND the retained-cusp
translated control have positive finite missing defects. Its determinant
does record ramification, exactly the scalar information already available.
This defeats the proposed higher-Fitting repair, not every possible
resolution-dependent logarithmic or filtered construction.

An identity/triangular polynomial calibration extends using its own target
coordinates to an isomorphism `W→Z`; then N=0. A deliberate non-Keller
mutation `(u,v)↦(u²,v²)` has matrix `diag(2u,2v)` and
`Fitt₁=(u,v)`: the higher-Fitting test really detects simultaneous loss of
both directions. Corank-one missing ramification in the complete control
does not cause that event.

## 4. A pushforward cannot silently supply a finite presentation

On `Spec R`, the affine pushforward of `Ω¹_S(log T)` has module `S²`,
using its explicit frame. This module is finite over R iff S is finite
over R: a direct summand of a finite module is finite, and conversely.
The same is true of `Ω¹_S` in its dP,dQ frame. Therefore coherence of
these pushforwards is an additional global assertion, not an automatic
prerequisite for computing finite-presentation Fittings on the target.

In the exact control it is demonstrably false: `1/P=1/z²∈B`. If B were
finite over R, this element of `Frac R` would be integral over the normal
ring R and hence belong to R, which it does not. Thus the pushforward B²
is not coherent. The proper compactification module (3) is coherent, so
its failure is distinct from this noncoherence issue. A hypothetical
polynomial source is not asserted to be nonfinite here.

## 5. Stopping point and surviving consumer

Two substantive variants have failed: (i) the full affine quotient with
its actual nonprincipal higher Fitting ideal; (ii) the coherent complete
boundary rank-two ramification quotient. No third cosmetic determinant,
norm, direct-sum, or shifted-centre reformulation is proposed as progress.

**First gap:** derive a source-specific restriction on a new coherent
boundary module from simultaneous polynomial extension of the common P,Q
over the entire original A², and prove that this restriction excludes
positive clean finite missing defect. Neither inherited cusp singularity
ideals nor higher corank loci of (3) provide it. In particular, pushing an
affine free module to the target without proving its coherence hides the gap.

**Conditional suffix:** if such an independently constructed module forces
`ord_p η_i≤ord_p H_i` at every relevant clean finite missing branch, then
the archived exact equality `Δ=e/gcd(e,I)−1` forces those contributions
to vanish and contradicts the reviewed positive RNS lower bound in its
stated scope. The Fitting calculations do not construct that implication.

**Nonclaims:** no B0 sign theorem, no JC2 proof, no theorem excluding all
Fitting methods, no finite S/R assumption, no perfect trace pairing, and
no assertion that the controls satisfy the missing whole-plane hypothesis.
The control compactification is not being transferred to an arbitrary
polynomial Keller source. Its purpose is an exact falsifier of the two
specified module conditions, with all source marks preserved.

**Next distinct test:** provide an intrinsic choice of a filtered boundary
lattice tied to the original x,y polynomial extension, retaining the full
embedding and transition matrices, and a theorem restricting its extension
class beyond its Fittings. First compute it on the complete common surface
W above, including the translated retained-cusp control. An arbitrary
compactification choice or another scalar divisor is not that adapter.

**Strategic implication:** retire these two higher-Fitting shortcuts; the
new-input consumer remains open. This packet supplies exact negative tests
and identifies where a genuinely different source-boundary theorem must
enter. Controller disposition and fresh independent Luna review remain open.

`certificate.py` checks the finite identities, valuations, control marks,
and a deliberate corank-two mutation with exact arithmetic. It is not a
universal-proof oracle. `certificate.json` contains the bounded output.
`freeze.json` records exact inputs, HEADs, and output digests; the exact
scoped uncommitted patch is retained in `candidate.patch`. No shared state
was edited, no claim promoted, and no staging, commit, or push performed.
