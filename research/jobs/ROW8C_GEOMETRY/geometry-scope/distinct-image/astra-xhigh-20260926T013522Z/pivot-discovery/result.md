# Rational infinity ends exclude unbounded elliptic and Heisenberg controls

26 September 2026. **AUTHOR-LEVEL; independent fresh Astra audit required.**
Consumer `ROW8C_GEOM_CONSUMPTION`; lead-6 child-7 discovery continuation.
Base `8d79d4c75b1371c08145689836c485408e20c8ab`. No status promotion.

**Result:** a whole-plane admission condition excludes every rational
elliptic multiplication `[n]` field map with `n>=4`, even after arbitrary
birational source reparametrization. The same condition excludes the odd
Heisenberg family for `n>=5`, and affine translations of its end action do
not repair it when both nodal meridians have fixed sheets. These are scoped
family exclusions, not an all-source m=9 theorem or JC2 proof.

The handoff's degree-27 survivor is stale: worker-4 now rejects it by the
retained-divisor-filling condition, **conditional on descent**. This packet
does not reproduce that argument. The new obstruction is rationality of
individual infinity-end curves, not another aggregate capacity inequality.

## 1. The whole-plane input and a birational obstruction

**Pole-valuation lemma.** Let `L=C(u,v)` and `P,Q in L`. If some polynomial
ring `S'=C[u',v']` has fraction field L and contains P,Q, every divisorial
valuation w with `w(P)<0` or `w(Q)<0` has residue field `C(z)`.

Proof: w cannot have its centre in `Spec(S')`. Realize it on a smooth
projective model dominating `P2_{u',v'}`. Its centre is on the infinity
line; the divisor is either that line's transform or a point-blowup
exceptional divisor. Both are rational. The surface factorization used is
[Stacks Lemma 54.17.1](https://stacks.math.columbia.edu/tag/0C5R), read at
statement/proof level on 26 September 2026; its hypotheses apply to the
proper birational morphism of smooth complex surfaces. Thus a positive-genus
pole valuation cannot be hidden at infinity by changing plane coordinates.
No Jacobian assumption is needed for this lemma.

**End-cover gate (E).** Now keep the original polynomial Keller map from
A2, its same field extension L/K, and the complete nonproper set D.
Normalize the compactified cubic pencil in L. Write I for its infinity
section and `B=A1_t minus {0,-4/27}`, using `g=y^2-x(x-1)^2`.
Every connected component of the reduced inverse image of I over B has
smooth projective normalization P1. It is a finite unramified cover of B.

Here is the source adapter, including the provisional input used. Each
nonconstant polynomial normalization `A1 -> D_i` makes `g|D_i` finite;
hence its image is closed in the projective pencil over A1 and misses I.
A constant component is a rational cubic fibre, so lies at one of the two
nodal values. This is exactly worker-5's complete-support input; no extra
component is discarded. Near I over B the finite normal cover is therefore
locally `(a,t) -> (a^e,t)`. Its reduced inverse image of I is unramified
over B. Each component is a pole valuation of P,Q, and the lemma supplies
its rationality. Complete its finite base map to P1. It can branch only
over `0,-4/27,infinity`. This reuses only worker-5's near-I argument, not
its stronger assertion about the entire scalar atypical set.

Equivalently let sigma be the sheet permutation of the **actual meridian
at target infinity**. Its cycles are the ends. Transport around the two
nodal values induces permutations b0,b1 of those cycles. For each orbit O
of `<b0,b1>`, with `d=|O|` and c counting cycles on that orbit, (E) requires

`c(b0)+c(b1)+c((b0 b1)^(-1)) = d+2`.                     (E)

This is genus zero of each actual boundary curve. It puts no genus bound
on the generic source fibre. For extra deleted curves use the complete
meridian word; never replace it by `[a,b]` unless their action is trivial
or the required descent has been established. Additional finite atypical
values can affect other boundary pieces, but not these near-I end covers.

## 2. A uniform obstruction for the torsion end action

Use the reviewed common target-frame matrices
`T0(x,y)=(x-y,y)` and `T1(x,y)=(x,x+y)`. On `(Z/n)^2` the primitive vectors
form one orbit V_n because these elementary matrices generate SL2(Z/n).
Put `d_n=n^2 product_{p|n}(1-p^(-2))` and
`C_n=sum_{a|n} phi(a) phi(n/a)`.
Each transvection has C_n cycles on V_n. This can be counted at a prime
power and multiplied by CRT:

`C_(p^r)=2 phi(p^r)+(r-1)p^(r-2)(p-1)^2`.

For n>3, T0T1 has only length-six cycles on V_n: its cube is -I, its square
has fixed vectors only of order dividing three, and it has no nonzero fixed
vector. Consequently the smooth complete end curve belonging to V_n has

`genus(V_n)=1+5 d_n/12-C_n >= 1`, for every n>=4.          (G)

For completeness, the last inequality is uniform, not a finite search.
The multiplicative ratio `C_n/d_n` has prime-power factor
`[2p+(r-1)(p-1)]/[p^r(p+1)]`. Each factor decreases with r. For n>=4 the
ratio is at most 5/12: equality is attained at n=4; a prime >=5 gives at
most 1/3, a 3-power of exponent >=2 at most 2/9, and a number divisible
by both 2 and 3 at most 1/3. This exhausts n>=4.
Thus an actual end action containing this primitive orbit violates (E).

## 3. Which controls are actually excluded

**Elliptic multiplication.** In the lead's rational map `[n]` on
`E_t: y^2=x(x-1)^2+t`, the exact-order-n torsion points form an irreducible
horizontal divisor with normalization genus (G). They map to the infinity
origin; generically P_n,Q_n have respective valuation -2,-3 there because
[n] is unramified on the smooth elliptic curve. The pole-valuation lemma
therefore excludes any polynomial A2 realization in the same field for
every n>=4. This conclusion does not rely on worker-5's theorem.

For n=2,3 the primitive torsion curves are rational and pass this test.
For n=3 the genuine denominator is
`D3=(x-1)^2(3x-1)^2-4(3x-2)y^2`, with normalization
`x=(u^2+2)/3, y=(u^4-1)/(6u)`.
Thus no positive-genus claim is made for tripling. Its two affine nodes
also do not automatically give a boundary-loop obstruction: blowing them
up gives valuations `(v(P3),v(Q3))=(0,1)`, not poles. In the specific
marked d=0 source scope, the earlier provisional `mu>=12` floor separately
rejects n=2,3 since their field degrees are 4,9. Thus, after those inputs
are audited, **no member of this multiplication family is a realization
of that marked polynomial source**. None was asserted to possess its marks.

**Heisenberg controls, without assuming genus-one source fibres.** For odd
n let `N_n=(Z/n)^2 x Z/n`, with product
`(v,z)(w,s)=(v+w,z+s+det(v,w)/2)`.
Take a,b as left translations by `(e1,1/2),(e2,-1/2)` and let the two
nodal generators act by `(v,z)->(T_i v,z)`. These satisfy the four reviewed
semidirect relations: `T0(b)=ba^(-1)` and `T1(a)=ab`, while fixing a and b
respectively. They define a connected n^3-sheet target-group control;
each nodal generator has fixed sheets. All other puncture meridians are
identity. The infinity meridian is `[a,b]` up to inversion, translating z
by one. Its n^2 cycles are indexed by v, with end actions T0,T1.
Consequently every odd n>=5 violates (E). For n=3 the end orbits are a
singleton and the rational eight-point orbit; it passes (E), while the
separate worker-4 filling certificate rejects it under descent. No actual
prime identification or higher-n marked-root adapter is claimed here.

**Affine repairs fail uniformly.** Suppose the complete end set is
`(Z/n)^2` and its nodal actions are affine lifts of T0,T1. If each has a
fixed point, its translations must be `(alpha,0)` and `(0,beta)`.
One common translation by `(beta,-alpha)` conjugates both to their linear
parts. Thus the same obstruction holds for n>=4. For a whole descended
source action, fixed nodal sheets give fixed end cycles: the chosen
boundary-framed generators preserve the infinity meridian. Polynomiality
and étaleness supply retained preimages of each irreducible nodal curve,
hence fixed sheets. This implication uses the actual based actions; it
does not manufacture descent or identify arbitrary fixed sheets as retained.

## 4. Checks and scope of evidence

The scratch oracle `pivot-discovery/torsion_probe.py` reconstructs doubling
and tripling over Q(x,y), confirms the exact D3 normalization and exceptional
valuations, and enumerates the torsion cycles for 2<=n<=12. Genera are
`0,0,1,3,3,9,9,15,15,31,21`; the uniform proof is above, not this list.
An independent n=4 algebraic check uses `X=x([2]p), d=x(p)-X`:
`d^2=3X^2-4X+1`, `m^2=3X+2d-2`, `y(p)=md`.
The first equation is a rational conic. The second is a double cover with
two simple zeros (X=0,4/3) and two simple poles, independently giving genus
one. The rational n=3 normalization is the negative control against an
incorrect all-n claim. Identity is the positive polynomial control.
Affine-shift checks at n=4,5,9 calibrate the symbolic simultaneous conjugacy.

Read inputs were the preceding child-7 packet; current worker-4, worker-5,
and lead isogeny packets; the reviewed target monodromy presentation; and
only the relevant beginnings of the other live results for overlap.
No conductor budget, source-coordinate eliminant, or Liouville-period
derivation was repeated. Freeze metadata names exact input and scratch
hashes. All new claims remain AUTHOR-LEVEL.

## 5. Four executable refill proposals, all same existing consumer

These are proposals to the controller, not adopted lanes or queue edits.
Every job below uses `ROW8C_GEOM_CONSUMPTION` and retains the original
complete source; no new consumer is needed.

1. **Audit the end-rationality bridge.** Input: this frozen proof, the actual
   same-field near-I normalizer, and the reviewed two twists. Consequence:
   certify or break (E), (G), and the two family exclusions. Hostile controls:
   rational [3], positive-genus [4], and degree-27 Heisenberg (which passes
   E). Falsifier: a genuine polynomial plane model of a positive-genus pole
   valuation, or a missing branch value in the near-I cover. First checkpoint
   (one bounded review): independently reconstruct the n=4 conic cover and
   trace every source-to-normalizer map before touching the general formula.

2. **Peripheral transport without whole-cover descent.** Input: the complete
   nonproper complement and its actual infinity tube, with every finite
   puncture retained. Consequence: express the actual sigma and two end
   permutations in one based frame even when extra sheet inertia is nontrivial.
   Hostile control: extra meridians can join the 216-control's fibre blocks;
   they must not be deleted from the sheet action. Falsifier: two valid
   transport choices give nonconjugate end covers, or the proposed peripheral
   word omits a puncture. First checkpoint (one presentation calculation):
   derive the infinity word in the known three-component complement, transport
   it under both twists, and compare its cycle action before/after filling
   Gamma3. Stop at the exact additional based-path input if not determined.

3. **Uniform regular class-two quotient reduction.** Input: a finite
   class-two quotient N of the punctured-elliptic fibre group, acting regularly,
   admitting the two Nielsen automorphisms, plus fixed nodal sheets and the
   actual marked d=0 degree floor. Consequence sought: reduce every admissible
   quotient to the n<=3 cases, then identify the remaining case precisely
   with the audited filling obstruction. Hostile controls: Heisenberg n=3,
   abelian n=3, and exponent-nine alternatives; do not assume exponent three.
   Falsifier: such a quotient with rational ends and degree>=12 that escapes
   both the classified small groups and the existing filling certificate.
   First checkpoint (symbolic, no census): prove that the SL2-invariant
   abelianization lattice is n Z^2 and that end cycles are N/[N,N]; then
   derive the low-n central-power relations before naming any group.

4. **Remove regularity of the fibre action.** Input: an actual descended
   action on cosets N/H of a finite class-two fibre quotient, including the
   based nodal transports of H. Consequence sought: classify its end orbits
   via the images of H and [N,N], then apply E without replacing the source
   by a regular/Galois cover. Hostile control: a subgroup can collapse a
   forbidden primitive orbit; trivial/cyclic actions must remain admissible
   until the original marked hypotheses exclude them. Falsifier: a connected
   coset action with fixed nodal sheets, all rational end orbits, mu>=12, and
   no reduction to the regular small residual. First checkpoint (one exact
   group derivation): establish the double-coset formula for infinity cycles
   and its transport under T0,T1, then analyze H's abelian image using CRT.

**Strongest missing implication:** the actual complete source action has
not been forced into an affine torsion end action or a class-two fibre
quotient, nor has whole-cover descent been proved. End rationality is a
necessary admission condition. It cannot exclude arbitrary actions with
rational end covers, and passing it does not construct a polynomial source.
The next progress must be this actual-action adapter or an exact new hostile
control satisfying both end rationality and the source-filling test.
