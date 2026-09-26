# Independent review: two-output Jacobian coupling at an actual m=7 prime

**VERDICT: PASS (with scope).** The frozen candidate's codimension-one,
Wronskian, resolved pointwise, and aggregate identities are valid under its
actual m=7 finite-normalizer hypotheses. The first remaining gap is the
stated one: no source-valid divisor bound is supplied for the first nonzero
transverse coefficient and its singular and exceptional corrections.

## Freeze and scope

Reviewed candidate SHA-256:
c6c97355e6134f4c81ea9741f269e92df8acc9af6d008184f15e1ba67dde0bef.
Reviewed worktree patch SHA-256:
5a69630f4d38bc29201c32a635c6b66229d1f12f7338319122f66464812712ef.
The base commit 974dd77dece8c7d1638de65bab22acd3eb865cf1 exists. All 15
input pins match: most match the current bytes; the proof graph and queue
pins match their exact bytes at the frozen base commit. The review is
conditional on the actual m=7 Keller carrier, its full finite normalizer,
actual primes over the actual Γ₃, and the previously reviewed line and
cubic ledgers. It gives no unrestricted row-8c or JC2 conclusion.

## Codimension-one order and signed Wronskian

At the generic point of an actual prime B, the normal local ring is a DVR.
The target curve is smooth at its generic point, and the residue field
extension is finite separable in characteristic zero. With H a local
equation of Γ₃ and ξ a separating parameter along it, write

$$
H∘π=u^ρ C,\qquad ξ∘π=ξ_B+O(u).
$$

Since C and Dξ_B are nonzero generically, differentiating gives exact order
ρ−1 for π^*(dP∧dQ). The unit coordinate change from (P,Q) to (H,ξ)
preserves that order. Thus the asserted order does not conflate normal
ramification, residue degree, and curve-map ramification.

Writing x=u^mX and y=u^nY with units gives exactly

$$
W_B=u^{a_B-1}L_B,\quad a_B=m+n,\quad
L_B=(mX+uX_u)d_BY-(nY+uY_u)d_BX.
$$

The coefficients of L_B are regular, while the exact order of W_B is
ρ_B−1. Its first nonzero coefficient is therefore at index ρ_B−a_B,
proving ρ_B≥a_B with no sign restriction. If ω_B is nonzero, the index
is zero and ρ_B=a_B; for a_B=1, this initial form is precisely the target
u⁰ coefficient. For a_B≤0, the requisite earlier negative-order
coefficients cancel. The final candidate correctly records that higher
coefficients transform triangularly under a change of normal parameter;
the first index and vanishing of the initial form remain invariant.

The exact two-output coefficient identity has the correct wedge sign and
keeps the a_B>0, a_B=0, and a_B<0 sectors. It does not presume its
displayed leading residue form is nonzero.

## Resolution correction and divisor completeness

After resolving the target curve and the normalized base change, the strict
transform of Γ₃ is its normalization, and the strict transform of B has
the same function field, residue degree, and generic normal index. In
local coordinates at b∈Bhat, factor

$$
H∘π̃=u^{ρ_B}h(u,t).
$$

The restriction h(0,t) contains every other component of the total
transform, with order χ_{B,b}=Σ_{D≠Bhat} m_D I_b(Bhat,D).
Differentiating contributes χ from this factor, s_b−1 from the derivative
of the curve map, and s_bν from the pulled-back target-resolution
Jacobian. This proves the stated order formula
ord_b(Λ_B)=χ_{B,b}+s_b−1+s_bν. The separate composition formulas for
dQ_B and Δ_B also have the stated orders.

The total-transform sum includes every other divisor over Γ₃ through b,
including retained and missing primes and source-resolution exceptional
divisors. These terms belong in χ (or the cubic T_iB ledger where
appropriate), not the finite map's fundamental degree sum. The candidate
does not equate χ with the P-line correction κ or with a cubic
intersection. Its branch-correspondence scope note is accurate: it does
not rederive the already reviewed full divisor formula for Δ_B.

## Fundamental degree and summed ledger

For the finite map of degree μ, the cycle identity
π_*(π^*Γ₃)=μΓ₃ gives μ=Σ_{Z|Γ₃}ρ_Z f_Z over all retained and missing prime
divisors. The local inequality ρ_Z≥a_Z then implies both the signed
weighted balance and the stated positive-a_B capacity, since
f_B=δ_B and the omitted summands ρ_Z f_Z are positive.

Summing each complete missing-prime ledger first gives
Σ_B(T_iB+3I_iB)=d_i Σ_B δ_B. Adding the retained degree terms and the
missing-prime ramification excess d_i Σ_B(ρ_B−1)δ_B yields exactly
d_i μ. This is an algebraic completion of the per-prime ledgers, not a
claim that the intersection terms are disjoint across primes. It introduces
no double count: retained and exceptional intersections already inside
T_iB remain there, while the added terms complete the finite-map cycle
degree.

## Distinction, first gap, and nonclaims

The split-chart tower comes from the common (t,s) expansion of the one
polynomial pair, its t⁻⁵,t⁻⁴,t⁻³ full-Jacobian coefficients, and the two
actual primes M₀,M₁; it yields the polynomial relations and m=7/9
contact split. The present argument instead uses the DVR at each actual
prime over Γ₃. The M_i have ρ=3 and signed a=1, so they are a valid
control against asserting equality ρ=a universally, but are not primes
over Γ₃ and are not used as such.

**FIRST BAD BRIDGE:** none in the reviewed identities. **First remaining
gap:** an actual-source bound for the divisor of the first nonzero
transverse Wronskian coefficient, including all χ, target-resolution,
singular, exceptional, finite-branch, and infinity contributions. Without
that bound, the formulas do not constrain q′ at P-line roots or give a
source-independent bound on individual off-line cubic zeros or T_iB.
They also do not bound μ, prove arbitrary row-8c admission or exclusion,
or conclude JC2.

## Evidence

- The exact two-form order follows from the local DVR calculation above.
- The χ formula follows by factoring the complete local total transform
  before differentiating; no component is omitted.
- The aggregate identity follows directly from the all-prime finite cycle
  sum and the frozen complete ledger.
- The source incidence and cubic ledgers are the hash-pinned results and
  reviews named in freeze.json; their scopes are preserved here.
