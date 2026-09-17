# R16-C0 hostile terminal referee

17 September 2026. Checkpoint 16: independent audit of native moments,
fibre torsion, integral-fibre descent and the native staircase.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous controller checkpoint: `9f9f0ba34bd31e0245e363965366ad1e9b75ccc1`.

## Terminal contract

PROOF still requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`,
polynomial `A,B in C[U,V]`, and all four identities

`A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`.

COUNTEREXAMPLE still requires explicit characteristic-zero polynomial `P,Q`,
exact constant nonzero Jacobian, and independently verified noninvertibility.
No newly audited result meets either terminal contract.

Every result below receives exactly one label from
INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION,
NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Fresh provenance

Fresh authorized GitHub reads give:

- controller before this review:
  `9f9f0ba34bd31e0245e363965366ad1e9b75ccc1` (checkpoint 15);
- current `main`:
  `4e1e5422f00d780429e18deff9b9f50b976da904`;
- only other live worker:
  `worker/r17-repeated-face-global-closer-20260917`
  at `dc983f8a6ee29c74262cb96423016d841ff404ca`.

The ten requested R16/R15/one-shot producer refs are not live refs. Their
integrated mathematical pins are unchanged from checkpoint 15 and therefore
receive **DUPLICATE** for this review delta. Deleted refs do not delete their
merged mathematics.

`main` advanced from checkpoint-15's reconciled
`b0a2a84b425aea1a269a9e94a2414a60df9cf380` to `4e1e5422...`.
The new main commit corrects documentation so that the classical monic
approximate-root remainder bound is no longer listed as an open obligation and
the unresolved finite coefficient question is `E_(s-1)=0`. This is
**DUPLICATE** as mathematics relative to checkpoint 14/15, but a material
provenance clarification.

## Native weighted moment theorem

**INDEPENDENT-PASS — checkpoint-15 packet
`execution-20260917/01-native-moments-and-fibre-torsion.md`.**

Let `A=C[x,y]`, `delta=J(P,-)`, and let `gamma` be a normalized place on an
actual reduced component of `P=c`. For

`A_F(x,y)=integral_0^x F(u,y)du`,
`Lambda_gamma(F)=Res_gamma(A_F dy)`,

the literal polynomial identity

`dR = Q dP + A_(delta Q) dy`

holds for

`R=integral_0^x Q(u,y)P_x(u,y)du
   +integral_0^y Q(0,v)P_y(0,v)dv`.

Restricting to `P=c` proves
`Lambda_gamma(delta Q)=0`; because
`h(P)delta Q=delta(h(P)Q)`, also

`Lambda_gamma(h(P)delta Q)=0`

for every `h in C[T]` and every polynomial `Q`, with no mate-degree bound.
The polynomial-source transport law is also correct: under a source
automorphism of determinant `d`, the corresponding functional is multiplied
by `d^(-1)`, because the difference of the two polynomial primitives is a
closed polynomial one-form and hence polynomial-exact.

This produces an exact all-degree exclusion whenever one can construct a
place/weight with `Lambda_gamma(h(P)) != 0`. It does **not** prove that such a
witness exists for every noncoordinate Keller component.

## Moving-input law

**INDEPENDENT-PASS — same packet.**

On a simultaneous normalization stratum, differentiating the centred moment
with weight `(P-c)^m`, `m>=1`, gives the full integrand

`m(P-c)^(m-1)(Pdot-cdot)F + (P-c)^m Fdot`.

The moving endpoint vanishes only because the centred factor vanishes there;
the `Pdot-cdot` term remains. At `m=0` the endpoint term returns. Therefore
weighted moments do not justify a fixed-input induction through a moving branch
family. This is an exact transport identity, not a new divisibility theorem.

## Exact fibre torsion

**INDEPENDENT-PASS — same packet.**

For `f=P-c` and `M_P=A/delta(A)` the sequence

`0 -> ker(delta)/f ker(delta)
   -> ker(delta_bar on A/(f))
   -> M_P[f] -> 0`

is exact, with connecting map

`[G] -> [delta G/f]`.

Injectivity of the first arrow follows because
`K=fH in ker(delta)` implies `f delta(H)=0`, hence `H in ker(delta)`.
Surjectivity follows by lifting any `f`-torsion class
`fF=delta G`. For a Keller component, `P` has no critical point and the
polynomial common-generator argument gives `ker(delta)=C[P]`; if the fibre has
`n_c` smooth components, the induced nonzero derivation has constants `C` on
each component, hence

`M_P[P-c] ~= C^(n_c)/C`.

This identifies the first torsion layer only. It gives no higher torsion
exponent, coherence, finite generation, zero different or degree-one theorem.

## Integral-fibre rational primitive descent

**INDEPENDENT-PASS — independently reconstructed from checkpoint 15 and from
the separate author proof on repeated-face head
`dc983f8a6ee29c74262cb96423016d841ff404ca`.**

Assume every `P-c` is irreducible in `C[x,y]`. Then

`{R in C(x,y): delta R in C[x,y]} = C[x,y] + C(P)`,

and therefore

`delta(C(x,y)) intersect C[x,y] = delta(C[x,y])`.

The decisive pole argument is valid in the original UFD. If a rational
primitive has a pole along an irreducible `h` and `h` does not divide
`delta h`, differentiation creates an uncancellable pole of one higher order.
Thus `h | J(P,h)`, so `P` is constant on the irreducible curve `h=0`; hence
`h | P-c`. All-fibre irreducibility makes `h` associated to `P-c`.
At such a vertical prime, the leading polar coefficient is killed by the
induced nonzero curve derivation and is therefore a scalar. Subtract that
scalar multiple of `(P-c)^(-m)` and iterate. Denominator degree strictly
decreases.

The finite-extension trace adapter is also correct: an algebraic primitive in
a finite separable extension traces to a rational primitive in the original
field, after which the theorem applies.

This theorem does not create a rational primitive, does not make a formal
primitive algebraic, and does not prove compatibility between Kaliman's
all-integral-fibre representative and degree-minimal RNS. That compatibility
remains OPEN.

## Faber high-channel adapter

**INDEPENDENT-PASS — checkpoint-15 packet.**

After the legal linear source change `x=X+Y,y=Y`, put
`g=u+v`, `D=rg`, `E=sg`,
`Phi_m=(P_hat^(m/D))_+`, and `D_g=Phi_g`.
The standard triangular expansion of a polynomial mate has scalar coefficients
`c_m`; the scalar conclusion follows by taking the highest `m` with
`a_m'(X)!=0` in the expansion and comparing the unique `Y`-degree
`D-1+m` term from `-P_Y a_m' Phi_m` against
`deg_Y J(P,Phi_m)<=D-2`.

With `c_E=beta` one obtains the exact equivalence

`deg_Y(Q_hat-beta D_g^s) <= E-g`
iff
`c_m=0 for E-g < m < E`.

This is a precise finite coefficient obligation. No current proof forces those
high channels to vanish, and the statement is a projection-degree statement,
not a total-degree descent.

## Native staircase

**INDEPENDENT-PASS — repeated-face head
`dc983f8a6ee29c74262cb96423016d841ff404ca`,
`reconstruction-20260917/02-native-staircase-and-coupled-row.md`.**

For

`P=sum_(i=0)^(ru) x^(ru-i)p_i(y)`,
`Q=sum_(j=0)^(su) x^(su-j)q_j(y)`,
`p_0=a^r`, `q_0=beta a^s`,
`gcd(r,s)=1`,

and constant Jacobian (zero or nonzero), one has

`a^(r-i) | p_i` for `1<=i<r`,
`a^(s-j) | q_j` for `1<=j<s`.

The rootwise proof survives hostile reconstruction. At a root of `a` of
multiplicity `m`, assume the maximal normalized deficit `theta` exceeds `m`.
The minimum `(-theta,1)` forms have proportional negative weights, at least one
is nonmonomial, and every participating row has index `<r` or `<s`; hence both
forms are divisible by `x`. The possible initial Jacobian weight either
immediately contradicts a nonzero constant or forces the leading Jacobian to
vanish. Weighted Euler then gives a common-power pair `f=cH^r`, `g=dH^s`.
The strict `x`-order forces `H=x^u b(z)`, while weighted homogeneity forces
`b` monomial, contradicting the chosen mixed face. Thus `theta<=m`, which is
exactly the displayed divisibility.

No root is treated as a coordinate, and no finite truncation is promoted.

## First coupled approximate-root class

**INDEPENDENT-PASS — same repeated-face packet.**

The staircase makes the first formal root coefficient polynomial but not the
second. Writing

`p_1=a^(r-1)b_1`, `p_2=a^(r-2)c_2`

gives exactly

`h_2 = [c_2-(r-1)b_1^2/(2r)]/(r a)`.

Thus polynomiality of `h_2` is equivalent to the full-multiplicity quotient
condition

`c_2-(r-1)b_1^2/(2r) = 0 mod a`.

Separate staircase divisibility does not imply this coupled congruence.

**NEGATIVE-CONTROL — same packet.** The explicit
`(u,v;r,s)=(2,3;2,3)` polynomial prefix has all x-Jacobian rows through
`j=su=6` equal to zero but

`J(P,Q)=189*x^2/128`

at the later row and `h_2=3/(4y)`. It is not Keller and violates the full
source-line consequences. It correctly refutes only the inference
"staircase + rows through su imply the coupled class vanishes."

## Other controls independently replayed

**NEGATIVE-CONTROL.** `P=x^2+y^3` has every fibre irreducible and residue-only
witnesses vanish at the unique infinity place, while evaluation at its affine
critical point detects `[1]!=0`. Thus integral fibres do not make place residues
a complete obstruction family. This polynomial is not a Keller component.

**NEGATIVE-CONTROL.** The actual Keller automorphism
`H=x+y^2`, `P=H^3+y`, `Q=H` has `J(P,Q)=-1`; its square approximate-root
remainder has `Y`-degree `2` but total degree `4`. A projection-degree bound is
not a total-degree bound.

## Terminal compositions

- **OPEN — U3/U4/termination.** The new staircase and Faber compression do not
  prove universal positive-end JD, eliminate all RNS, or provide a terminating
  legal move.
- **OPEN — G1/P1.** Integral-fibre rational descent does not prove universal
  finite-end unramifiedness.
- **OPEN — D1 zero different.** The exact first torsion layer does not prove
  global normalization stability or zero/unit different.
- **OPEN — P3/P2.** No universal actual-plane contracted-attachment exclusion
  or guarded selected finite-image `c_E>=2` exhaustion is added.
- **OPEN — HC3/U4.** Composite/two-root surface regimes remain; JD is still an
  intended output, not an assumed premise.
- **OPEN — X3/X2.** No actual polynomial bracket-one pair has appeared.

The direct positive frontier is sharper: either force the coupled class
`c_2-(r-1)b_1^2/(2r)` to vanish and propagate the native staircase, force the
high Faber channels to vanish, or construct a universal nonzero relative
de-Rham/native witness. The current cross-branch proposal identifying all
rational-primitive obstruction with fibre torsion is only preregistered and is
**OPEN**.

## Executed checks

This referee independently executed:

- one generic exact symbolic check of the polynomial primitive identity;
- the D1 identity
  `J(P_e,((1+x^e y)^e-1)/e)=P_e^e` for `e=1,...,6`;
- the repeated-face prefix control
  `J(P,Q)=189*x^2/128`;
- the steep moment integral giving `Lambda(P^7)=-7`;
- the Keller approximate-root control:
  `J((x+y^2)^3+y,x+y^2)=-1`, remainder `Y`-degree 2 and total degree 4.

The producer's 226-check C0 suite and repeated-face reconstruction suite were
not replayed wholesale. No repository-wide gate, Lean build or formal proof
was run by this referee.

OPEN
