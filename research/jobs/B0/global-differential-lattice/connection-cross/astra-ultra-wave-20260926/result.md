# Connection-cross: exact denominator obstruction

26 September 2026. Worker proof and scoped no-go; independent Luna review pending.
Consumer: `B0_NEW_GLOBAL_INPUT`. No parent or shared-state promotion.

## Frozen frontier

Base HEAD: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.
Archive: `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.
Input/output digests and exact archive paths are in `freeze.json`.

Mode: FALSIFY, followed by a logarithmic REPAIR test.
Terminal test: can the actual two Hamiltonians provide a finite lattice
that bounds all source/factor denominators without assuming properness?
Established: the complete literal squarefree divisor and archived common-source
adjunction identity. The finite missing defect can be positive.
First gap: closure of a localization under derivations does not bound its
denominators at omitted source-boundary primes.
Falsifier: a complete, common-pair, exact-J localized source with stable
derivations and unbounded all-puncture differential pole orders.
Forbidden transfers: neither the localized carrier below nor a stable module
over it is a polynomial plane source or a finite module over the target ring.

## 1. Actual action: every factor is transverse

Use exactly `R=C[P,Q] ⊂ S=C[x,y]`, `K=Frac R`, `L=Frac S`, and
`J(P,Q)=κ∈C*`. Normalize the Hamiltonians as lifted target derivatives:

    Dp = (Q_y ∂x − Q_x ∂y)/κ,
    Dq = (−P_y ∂x + P_x ∂y)/κ.

They preserve S, commute, and satisfy `(DpP,DpQ,DqP,DqQ)=(1,0,0,1)`.
The commutator vanishes on K and therefore on the finite separable extension
L. Also `∂x=P_x Dp+Q_x Dq` and `∂y=P_y Dp+Q_y Dq`.

For `T=Q^r−β^rP^s=∏ T_i`, with the specified complete squarefree support,

    DpT = −sβ^r P^(s−1),       DqT = rQ^(r−1).

No irreducible T_i divides P or Q: such a factor would divide both, whereas
if a polynomial divides both P and Q it divides their Jacobian. Thus both
displayed derivatives are units in the DVR `S_(T_i)`. Since
`H_i=T/T_i` is also a unit there,

    DpT_i ≡ (DpT)/H_i ≠ 0 mod T_i,
    DqT_i ≡ (DqT)/H_i ≠ 0 mod T_i.

Consequently neither Hamiltonian descends to `S/(T_i)` or its function
field by quotienting. Passing to all factors together does not cure this:
the ideal `(T)` itself is not preserved. A connection on a family of fibres
requires additional construction; it is not this quotient operation.

For every actual factor i, every m≥1, and every n≥0,

    v_i(Dp^n(T_i^(−m))) = v_i(Dq^n(T_i^(−m))) = −m−n.

Proof: write a function as `T_i^a u`, with u a DVR unit. A derivation
transverse to T_i sends it to
`a T_i^(a−1)u D(T_i)+T_i^a D(u)`; when a<0 the first term has strictly
smaller valuation. Characteristic zero prevents its coefficient from vanishing.
The same proof gives `v_i(Dp^n(1/T))=v_i(Dq^n(1/T))=−n−1` for every i.
This is an all-n obstruction, not extrapolation from a finite computation.

## 2. Finite source modules and finite target modules differ

**Proposition A.** A nonzero finite S-submodule N of L stable under Dp and
Dq is necessarily S. In particular, no such module can contain a factor
reciprocal or any rational function with a finite source pole.

Proof. N is stable under ∂x and ∂y by the displayed inverse-frame formulas.
If f∈N has a pole at an irreducible polynomial a, choose ∂x or ∂y with
`a ∤ ∂a`. Its iterates on f have valuations `v_a(f)−n`, by the preceding
DVR calculation. A finite S-module has a uniform lower valuation bound,
the minimum over finitely many generators. Contradiction. Thus every element
of N has no height-one poles, so N⊂S, since S is a UFD. It is now a nonzero
ideal stable under both partials. A nonzero element of least total degree
must be constant; otherwise a nonzero partial has smaller degree. Hence N=S.

This proposition concerns scalar modules inside L. It does not assert a
classification of higher-rank differential modules or constructed connections.

**Proposition B.** For this polynomial Keller source the following are
equivalent: (a) there exists a finite R-submodule N⊂L containing S;
(b) S is finite over R; (c) R=S. Requiring N to be stable under the two
Hamiltonians leaves the equivalence unchanged.

Proof. R is Noetherian, so the R-submodule S of a finite R-module is finite.
Conversely S itself works when it is finite, and is Hamiltonian stable.
For (b)⇒(c), the finite Keller map `C²→C²` is étale, since its Jacobian is
everywhere invertible. Analytically it is a proper local biholomorphism,
hence a covering. Its source is connected and its target C² is simply
connected, so the cover has one sheet. Thus L=K. Every element of S is
integral over the normal ring R and belongs to K, hence lies in R. This
uses finite étale-cover triviality for the affine complex plane at exactly
these hypotheses; it makes no assertion about a merely quasi-finite map.

Here is the exact missing denominator bound. Choose any K-basis
`b_1,…,b_μ` of L and put `N0=Σ R b_j`. A family F⊂L is contained in a
finite R-module iff there exists one nonzero d∈R such that `dF⊂N0`.
Necessity clears the finitely many basis-coordinate denominators of module
generators; sufficiency uses Noetherianity inside `d^(−1)N0`.
For a lattice containing the entire source algebra the required assertion is

    ∃ d≠0 ∈ R, ∀ a,b,i,j≥0:
       d Dp^a Dq^b(x^i y^j) ∈ N0.                       (DB)

Because the case a=b=0 already includes every source monomial, (DB) is
equivalent to S finite over R, hence to R=S. Differentiation preserves S,
so it supplies no additional implication toward (DB). A module containing
only x,y and their derivative orbits does not automatically contain S;
multiplicative/source reconstruction must be separately supplied.

## 3. Exact calibrations on complete carriers

**Polynomial positive calibration.** Take `P=x`, `Q=y+x²`, κ=1,
`r=2,s=3,β=1`. Then R=S and
`Dp=∂x−2x∂y`, `Dq=∂y`. The complete divisor
`T=(y+x²)²−x³` is irreducible (a polynomial automorphism carries it to the
irreducible cusp). Its normalization is
`x=t²,y=t³−t⁴`, with cusp parameter t, H=1, and `η=t^(−2)dt`.
Thus `H dt=t²η`. The finite cusp point is retained; infinity is omitted;
there is no omitted finite nonzero cusp-parameter point.
The finite R-lattice S exists, while adjoining 1/T defeats every finite
Hamiltonian-stable S-lattice: each nth derivative has T-order −n−1.
This failure occurs even for an automorphism and is not a JC obstruction.

**Complete localized negative control.** Read from archived note 49, and
retain both prime factors rather than only the h-component. In

    B=C[x,y,1/(xz)],  z=x²+1,  h=xy−1,
    P=z²,  Q=z³+h/(4x²z),  g=h+8x²z⁴,

the exact identities are

    J(P,Q)=1,       T=Q²−P³=hg/(16x⁴z²),
    Dp=(4xz)^(−1)∂x−Q_x∂y,       Dq=4xz∂y.

Both h and g are prime in B: their quotient rings are each
`C[t,t^(−1),(t²+1)^(−1)]`. They are comaximal because
`g−h=8x²z⁴` is a unit. These are all actual prime factors of T in B;
the prefactor is a unit of B, not a polynomial-source constant.
Both Hamiltonians preserve B, so B is a stable rank-one B-module.
They still do not descend separately to either factor quotient.

On h, `x=t,y=1/t,z_h=t²+1`; on g,
`x=t,y=(1−8t²(t²+1)^4)/t,z_g=−(t²+1)`.
These are the common pair's two cusp parameters, with `P=z_i²,Q=z_i³`.
On both projective normalizations all omitted points are exactly
`t=0,+i,−i,∞`; all other points are retained. At zero the cusp parameter
is respectively +1 or −1 and its ramification index is 2. At ±i the
parameter is zero, index 1; at infinity it is infinite, index 2.

For both factors `η_i=dt/t`, whereas
`H_h=(t²+1)²/(2t²)` and `H_g=−(t²+1)²/(2t²)`.
Thus `H_i dz_i=z_i²η_i` on both factors. The complete puncture orders are

| Point, on each factor | ord η_i | ord H_i | Δ |
|---|---:|---:|---:|
| 0 | −1 | −2 | +1 |
| +i and −i, each | 0 | 2 | −2 |
| ∞ | −1 | −2 | +1 |

The cover degree is μ=4: `[C(x):C((x²+1)²)]=4`, Q is transcendental over
C(x), and `y=(1+4x²z(Q−z³))/x`, so `L=C(x,Q)` and `K=C(P,Q)`.
The two omitted contacts above have positive defect without losing an
actual factor, any puncture, or the common pair's full Jacobian.

Let `f_n=Dp^n(1/x)`. It is a rational function of x alone and obeys
`f_(n+1)=(4xz)^(−1) f_n'`. Its restriction to either factor has orders

| n | at 0 | at +i and −i, each | at ∞ |
|---|---:|---:|---:|
| 0 | −1 | 0 | 1 |
| n≥1 | −(2n+1) | 1−2n | 4n+1 |

At zero the vector field coefficient has order −1, and differentiation
lowers a nonzero negative order by one, giving a decrement of two. At ±i,
the first derivative has order −1 and subsequent ones decrement by two.
At infinity, `u=1/x` changes the vector field into
`−u^5/(4(1+u²)) ∂u`, so every positive order increases by four.
None of these leading coefficients vanishes. This proves the table for all n.
The iterates introduce no other finite poles. The certificate checks n=0…6.

These restrictions are evaluations of ambient derivatives of 1/x, not an
assertion that Dp descends to the factors. B already allows arbitrary poles
at xz=0, which is why finite rank over B does not bound the table. Moreover
`P^(−1)=z^(−2)∈B`; hence B is not finite over R, since 1/P is not integral
over the normal ring R. This is not a polynomial A² Keller/RNS source.

## 4. Substantive repair and stopping point

The lead's logarithmic repair uses

    E=rP Dp+sQ Dq,       H=rQ^(r−1) Dp+sβ^rP^(s−1) Dq.

Directly, `E(T)=rsT` and `H(T)=0`. Consequently both preserve the finite
S-module `T^(−m)S` for every m≥0, with arbitrary prescribed pole order m.
The same statements hold over B in the complete negative control.
Thus this repair supplies stability automatically, including where Δ>0;
it has removed precisely the transversality that produced the obstruction.
Further logarithmic analysis belongs to the separate assigned log capsule.

Two tested versions have now failed: the full frame forbids factor poles
even in an automorphism; the logarithmic repair permits every fixed pole
order and the complete positive-defect control. A finite R-lattice containing
S would suffice, but its uniform denominator construction is the original
global problem, not a consequence of either tested stability assertion.

Surviving conditional suffix: an independently source-derived bound (DB)
would force the Keller map to be finite and then an automorphism. A truly
new higher-rank construction remains possible if its carrier, induced
connection, source reconstruction, and all-boundary pole bounds are proved.

Nonclaims: no JC2 proof, no B0 sign proof, no universal impossibility for
all differential-module methods, no promotion of the rational control to
the polynomial source, and no perfect global trace-pairing assumption.

Next distinct test: require a proposed matrix/connection construction to
produce one explicit fixed R-lattice and a source-specific estimate of its
coordinate denominators at target divisors, including missing branches.
Before iterating it, test that estimate on both complete control factors.
Do not repeat a scalar determinant/Fitting/norm balance as this estimate.
Strategic implication: retire the full-frame/fixed-pole and automatic-log
lattice shortcuts; the missing new input is a polynomial-source global
denominator theorem. Controller disposition and independent review remain open.
