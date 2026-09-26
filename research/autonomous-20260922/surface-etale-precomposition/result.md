# Étale precomposition: exact leading-guard obstruction

22 September 2026. Astra Low first attempt. AUTHOR-PROOF, not independently
reviewed; no authoritative status change. Base observed before writing:
`c0543bc10febd93180a422ae7bdc968cfc4346c0`. Shared changes preserved.

## Carrier and checkpoint

Test whether self-maps of S={x²y=z²−1} normalize an arbitrary hypothetical
regular constant-bracket pair into the reviewed VL-B or AS classes. This
is precisely F's carrier under x=P,z=1+27v/2,y=729W/4. The unknown pair
has no equivariance assumption. The consumer is the reviewed exclusion,
not a claim that a self-map constructs a plane map. The first checkpoint
is the action on the actual normal form and retained lines.

Sources: Dubouloz–Palka, arXiv:1701.01425v2, Example 4.3 (printed pp.20–21),
equation (5.9), Proposition 5.5, and formulas (5.2),(5.6),(5.10)
(printed pp.22–23), read in the primary PDF
https://arxiv.org/pdf/1701.01425v2 . The review-variable-astra and
review-affine-separated-astra packets in the sibling
`danielewski-all-degree-time-obstruction` directory supply the exact consumers.
This note derives the following conclusions independently of the paper's
classification proof. No completeness claim for all étale self-maps is made.

## Lawful operation and retained lines

Let d>=1 and λ!=0. Write T=T_d and U=U_(d−1), the Chebyshev polynomials.
The cited explicit self-map is

    E(x,y,z)=(x U(z)/λ, λ² y, T(z)).

The identities T²−1=(z²−1)U² and T'=dU prove that it preserves the
surface relation and, for the global nowhere-zero form ω=dx∧dz/x²,

    E*ω=λ d ω.

The form extends across x=0: where z!=0 it equals dx∧dy/(2z).
Consequently E is étale, and for the bracket dual to ω,

    {E*F,E*G}=λd E*{F,G}.

Rescaling one output restores bracket one. The same multiplier holds
for the original bracket, which differs only by a constant normalization.
On L_ε={x=0,z=ε}, ε=±1, E sends y to λ²y and z to ε^d.
Odd d preserves the two labels; even d sends both lines to L_+.
Restriction degrees therefore persist or are copied from L_+, respectively.

The paper also gives the automorphisms

    Θ_h(x,y,z)=(x,y+2zh(x)+x²h(x)²,z+x²h(x)), h in C[x].

They preserve ω and act by y↦y+2εh(0) on L_ε. Their inverses are Θ_(-h).
Scaling x and y inversely and changing the sign of z preserve the relevant
leading guards as well. No assertion about an unverified full automorphism
group classification is needed below.

## Exact leading formula, including noncancellation

Use the unique normal form F=Σ c_(i,ε,j)x^i z^ε y^j, i,j>=0, ε in {0,1}.
Let M be its largest j. On D(x), substitute y=(z²−1)/x². Under E, one
normal monomial has highest Laurent z-degree and its accompanying x power

    n=i(d−1)+εd+2j,       e=i−2j.

Its top coefficient is nonzero. Distinct normal monomials cannot have both
the same n and e: those equations fix i+ε; if ε changed by one, i would
change by one, but e would require j to change by a half-integer.
Thus the maximal n=N survives, and its Laurent coefficient is a nonzero
sum of distinct x monomials. Reduction using z²=1+x²y shows that the
new maximal normal layer is M'=floor(N/2). Its cleared leading coefficient
L' is obtained by multiplying the top Laurent coefficient by x^(2M').
Each contributing monomial has x exponent

    2floor(N/2)+e = d(i+ε)−(N mod 2).                 (*)

For d>=2 this exponent is zero exactly when i=ε=0 (then N=2j).
Therefore L'(0)!=0 holds exactly when a pure y^j monomial achieves the
maximum weight N. There is at most one such monomial.

## Failure stratum preserved

For M>=1 let L be the cleared leading coefficient used in reviewed VL-B:
if the top z-linear coefficient is nonzero use it, otherwise use the top
z-constant coefficient. Affine change between z and v changes L by a
nonzero scalar, so the guard is identical.

If L(0)=0 and the top z-linear coefficient is nonzero, some monomial
x^i z y^M has weight >=2M+d>2M, the maximum possible pure-y weight.
If instead the top coefficient is z-constant with zero constant term,
some x^i y^M with i>=1 has weight >2M. In either case (*) forces L'(0)=0.

More strongly, if L has any nonconstant top coefficient (including a
nonzero root of multiplicity greater than the reviewed bound), a top
monomial with i>0 forces the same conclusion, unless the z-linear case
has already done so. Thus every positive-layer function failing VL-B's
two leading guards is sent to another failing function by every d>=2.
For d=1 the map is a scaling and the guards are unchanged.

On the Laurent chart Θ_h substitutes z+x²h(x) for z, preserving both
z-degree and its leading Laurent coefficient. It therefore preserves M
and L exactly. The stated scaling/sign automorphisms preserve the guard
and nonzero-root multiplicities. Consequently every finite composition
of these operations preserves VL-B failure for positive-layer inputs.
This is a function-level obstruction and does not assume mate existence.
It proves that this semigroup cannot supply the proposed VL-B reduction
of a surviving hypothetical pair, even if both members are tried.

## The deformed families in the paper

For the quotient π:S→S(2,2,1), the paper writes its deformed self-maps as
π∘Θ_h∘j, where the undeformed map is π∘j and j∘π is its explicit
Chebyshev lift E. A lift of the deformed map is therefore Θ_h∘E, since
π∘(Θ_h∘j∘π)=(π∘Θ_h∘j)∘π. Thus these lifted deformation families are
included in the proved semigroup obstruction. This observation does not
classify every self-map of the simply connected surface.

## Affine separation remains a different checkpoint

Failure of the leading guard does not imply failure of AS. In fact E can
turn a mixed function into a separated function. For d=2, λ=1, put

    F=y²[(z+1)²+x²(z+1)].

Then E*F=4 y² z⁴(1+2x²), which becomes
4x^(-4)(z²−1)²z⁴(1+2x²), an affine-separated expression.
The original F is not affine-separated: its two nonconstant z-polynomials
(z²−1)²(z+1)² and (z²−1)²(z+1), with distinct x exponents -4 and -2,
are independent even modulo constants (their degrees are six and five).
However F restricts constantly to L_- and already fails the reviewed
retained-line requirement. It is no counterexample to that theorem and
no evidence for arbitrary bracket-pair normalization.

PRECISE MAX BRIDGE: determine whether a word in E and Θ_h can place an
actual regular bracket-one output with both retained-line degrees >=2
in AS, or prove that AS-entry under such a word forces an already excluded
input property. The leading-guard invariant does not settle this. General
target automorphisms interspersed with these words are also not covered
by the function-level invariant. No universal normalization, arbitrary
surface-pair exclusion, source-plane adapter, or JC2 proof is asserted.

The argument is a surface normal-form calculation, not a dimension-free
inversion theorem; it supplies no invertibility claim for the C3 control.
