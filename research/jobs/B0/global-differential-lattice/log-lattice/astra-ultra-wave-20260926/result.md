# Complete cusp-log lattice: affine splitting and boundary obstruction

2026-09-26. **SCOPED NO-GO / genuine narrowing; author result, fresh independent review required.**
Capsule `B0/global-differential-lattice/log-lattice`; consumer `B0_NEW_GLOBAL_INPUT`.
Base HEAD: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.

The entire affine logarithmic module is forced by the common Keller pair.
Distinct global factors have no affine intersections. Thus a new cross-factor
condition must use their common source boundary, not an affine extension class.
The natural repair by ordinary logarithmic extension to a resolution fails
even for the identity Keller map. A complete two-factor localized control
retains the whole affine module and has positive finite defect on both factors.
These statements do not construct the required polynomial-source boundary input.

## 1. Carrier and exact affine lattice

Use `R=C[P,Q] ⊂ S=C[x,y]`, `K=Frac(R)`, `L=Frac(S)`, and `J(P,Q)=κ≠0`.
Write `F(u,v)=v^r−β^r u^s`, `T=F(P,Q)`, with `β≠0`, `gcd(r,s)=1`, `1<r<s`.
The map `f:Spec S→Spec R=A²` is étale by its invertible Jacobian;
neither this statement nor anything below assumes that `S/R` is finite.
All irreducible factors of the squarefree `T=∏T_i` are retained.

The dual coordinate derivations are

    D_P=(Q_y ∂_x−Q_x ∂_y)/κ,
    D_Q=(−P_y ∂_x+P_x ∂_y)/κ.

Define

    E=rP D_P+sQ D_Q,
    H=rQ^(r−1) D_P+sβ^r P^(s−1) D_Q.

Then `E(T)=rsT`, `H(T)=0`, and

    Der_S(−log T)=S E ⊕ S H,
    det_(∂x,∂y)(E,H)=−rsT/κ.                         (1)

Proof of generation: for `D(T)=cT`, subtract `(c/rs)E`.
The remaining coordinate coefficients `(a,b)` satisfy
`−sβ^r P^(s−1)a+rQ^(r−1)b=0`.
The polynomials `P,Q` are relatively prime: a common irreducible divisor
would force `J(P,Q)` to vanish on its generic point. Unique factorization
therefore gives `(a,b)=g(rQ^(r−1),sβ^r P^(s−1))`.
Linear independence follows from the displayed determinant.

With the definition `Ω¹_S(log T)={α:Tα and T dα are regular}`, its exact dual basis is

    θ_E=dT/(rsT),
    θ_H=(sQ dP−rP dQ)/(rsT),
    Ω¹_S(log T)=S θ_E ⊕ S θ_H.                       (2)

Here `θ_E(E)=θ_H(H)=1` and the other two pairings vanish. For a direct
generation check, write `α=(A dP+B dQ)/T`. The logarithmic condition says
`T | rQ^(r−1)A+sβ^rP^(s−1)B`. Multiplication by `P`, reduction modulo `T`,
and `gcd(T,Q)=1` show `T | rPA+sQB`. These are precisely the two integral
coefficients in the dual basis. Conversely the two displayed forms satisfy
the definition (in particular `dθ_H=(rs−r−s)dP∧dQ/(rsT)`).

Equations (1)–(2) are the explicit étale pullback of the target cusp lattice,
including both generators and their embedding in rational differentials.
The wedge is `θ_E∧θ_H=−κ dx∧dy/(rsT)`; this is only the known determinant.

## 2. No affine cross-factor gluing

At every closed source point, étaleness identifies completed local rings
with those at its target point, carrying `T` to `F`. Away from the target
origin the cusp is smooth; at the origin `v^r−β^r u^s` is analytically
irreducible because `gcd(r,s)=1`. Consequently the completed germ of `T`
is irreducible at every point of its support. Two distinct global factors
cannot both vanish at one affine source point. By the Nullstellensatz,

    (T_i,T_j)=S (i≠j),    H_i=T/T_i is a unit in S/(T_i),
    S/(T) ≅ ∏_i S/(T_i).                              (3)

Thus any `S/(T)`-module, in particular `Ω¹_S(log T)/Ω¹_S`, splits by its
complete factor support. Extensions between different factor summands vanish
in this product category. This does NOT eliminate a conductor or nontrivial
residue module within one cuspidal factor. It does NOT separate closures at
infinity. No node surrogate is used in (3).

## 3. First repair fails on an actual source

Candidate repair: pull (2) to a log resolution and require its image to lie
in `Ω¹_W(log D_red)`, with `D_red` the reduced complete total divisor.
This containment is false even for `P=x,Q=y,κ=1,r=2,s=3,β=1`.

Take the birational toric chart

    x=t²v,    y=t³v;    t=y/x, v=x³/y².

It occurs on a toric resolution containing the primitive cusp ray `(2,3)`;
the adjacent ray `(1,1)` has determinant `−1`. At the generic point of
the exceptional divisor `t=0`, with `v≠0,1`, direct substitution gives

    T=t^6 v²(1−v),
    θ_H=(3y dx−2x dy)/(6T)=dv/[6t v(1−v)].           (4)

The local logarithmic frame is `(dt/t,dv)`. The second coefficient in (4)
has order `−1`, so (4) is not logarithmic there. It has zero `dt` coefficient,
so the transverse pole cannot be absorbed into `dt/t`.
This is an actual degree-one Keller source, used only to refute a universal
extension claim; it is not a nonbirational literal-RNS counterexample.

A repaired boundary lattice must allow these forced cusp-exceptional poles
and keep its complete embedding in `Ω¹_L`. Defining such a meromorphic
lattice or allowing a sufficient twist supplies existence automatically;
it does not supply a sign at missing finite-valued branches.

## 4. Complete two-factor, full-J falsifier for the remaining inference

Use the archived localized control, with every factor and omitted point:

    B=C[x,y,1/(xz)], z=x²+1, h=xy−1,
    P=z², Q=z³+h/(4x²z), J(P,Q)=1,
    T=Q²−P³=h g/(16x^4 z²), g=h+8x²z^4.             (5)

The denominator is a unit of `B`. Both `h,g` are prime: solving for `y`
identifies each quotient with `C[x,1/(x(x²+1))]`. They are comaximal since
`g−h=8x²z^4` is a unit. Thus (5) retains the complete reduced divisor,
the affine factor splitting, both full logarithmic basis generators, and
the exact Jacobian. The common polynomial-source hypothesis is absent:
`Q` is not regular on the original entire `A²_(x,y)`.

Use prime equations `h,g` and keep the global unit explicitly. Set
`H_h=T/h`, `H_g=T/g`; these obey the same chain-rule adjunction identity.
On their projective normalizations, both equal to `P¹_x`, one has

    h=0: y=1/x,             z_h=z,  η_h=dx/x, H_h=z²/(2x²),
    g=0: y=1/x−8xz^4,       z_g=−z, η_g=dx/x, H_g=−z²/(2x²).

Here `P=z_i²,Q=z_i³` on each factor. In both cases
`H_i dz_i=z_i² η_i` holds exactly. Rescaling a prime equation by a unit
rescales both `η_i,H_i` by its inverse, leaving the defect invariant.

All missing normalization points and their orders are:

| point on each factor | `ord η_i` | `ord H_i` | defect | stratum |
|---|---:|---:|---:|---|
| `x=0` | −1 | −2 | +1 | finite nonzero `z_i=±1`, ramification 2 |
| `x=+i` | 0 | 2 | −2 | `z_i=0`, unramified |
| `x=−i` | 0 | 2 | −2 | `z_i=0`, unramified |
| `x=∞` | −1 | −2 | +1 | `z_i=∞`, ramification 2 |

Hence the whole affine cusp-log lattice, full J, and complete factor support
coexist with positive finite defect. This is a scoped localized falsifier,
not a polynomial Keller source or a literal RNS support construction.

## 5. Disposition, conditional suffix, and next distinct test

**First gap:** convert simultaneous polynomial extension of the common pair
over all `A²_(x,y)` into a restriction on the embedded meromorphic cusp-log
lattice at the complete marked boundary that excludes the positive defects.
Affine freeness, splitting, and ordinary log-resolution extension do not do so.
The first two are automatic; the third is false already in (4).

**Conditional suffix:** if a separately proved source-boundary theorem gives
`ord_p η_i≤ord_p H_i` at every relevant clean finite missing branch, the
archived identity `Δ=e/gcd(e,I)−1` makes all those ramification contributions
zero, contradicting the reviewed positive lower bound in its exact scope.
No such theorem is proved here, and no A/R or S/R trace-perfectness is assumed.

**Next distinct test:** on one common compactification of an actual source,
remove only the explicitly forced cusp-exceptional pole contributions, retain
the full two-generator transition matrices and every boundary mark, then seek
a polynomial-extension condition that the two-factor control (5) violates.
An additional determinant, Fitting ideal, norm degree, or mere lattice
existence test is not that condition. Retire only the automatic affine-module
and untwisted-log-extension mechanisms pending such an input.

`certificate.py` checks the exact finite controls by direct differentiation,
substitution, factorization, and rational valuations, including a deliberately
nonconstant-J mutation. It is not a universal-proof oracle. `certificate.json`
records its output; `freeze.json` records exact inputs and output hashes.
No shared state was edited, no claim was promoted, and no commit or push made.
