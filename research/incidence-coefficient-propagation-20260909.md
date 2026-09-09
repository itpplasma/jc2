# Missing roots in coefficient-prime propagation

9 September 2026. Bounded prove-or-refute return; author derivation,
independent review pending. Input `jc2@c9727d4c1714da117e5f64c14a059907d8ea294d`.
Only this scratch evidence file is written. The controller owns promotion.

**Result:** the proposed global weakened lemma is neither proved nor
refuted here. Its first local coefficient-propagation implication fails:
regularity of both inverse derivatives at every retained prime over an
irreducible divisor of the leading coefficient does not force that divisor
to divide another coefficient. The exact obstruction is a missing infinite
root, whose normal derivative necessarily has a pole. Polynomiality on the
source plane permits that boundary pole.

## 1. Hypotheses and identities, without assuming Keller

Let `P,Q∈S=C[t,z]` be generically finite, with

    J=P_t Q_z-P_z Q_t != 0,
    K=C(P,Q),       L=C(t,z)=K(t),       μ=[L:K].

Let

    H(T;r,s)=sum_(i=0)^μ h_i(r,s) T^i

be the primitive irreducible equation of `t`, with coefficients in
`R=C[r,s]` and `h_μ!=0`. The proposed lemma assumes

    (h_0,...,h_μ)=R,
    a=P_z/J∈S,       b=Q_z/J∈S,

and seeks `h_μ∈C*`. No constant-Jacobian hypothesis is added here.
Differentiation in the finite separable extension gives exactly

    ∂_r t=b,           ∂_s t=-a,
    H_r(t;P,Q)=-b H_T(t;P,Q),
    H_s(t;P,Q)= a H_T(t;P,Q).                       (1)

Thus, for each prime divisor `g` of the ORIGINAL source plane,

    v_g(H_r(t;P,Q))>=v_g(H_T(t;P,Q)),
    v_g(H_s(t;P,Q))>=v_g(H_T(t;P,Q)).               (2)

These are justified divisibilities in `S`. They do not themselves state
divisibility of individual coefficients in `R`.

## 2. Exact leading-coefficient valuation, including missing roots

Fix an irreducible `d∈R`, with target DVR valuation `v_d`. In the full
normalization of that DVR in `L`, let `q` range over EVERY prime. Write

    e_q=v_q(d),       f_q=[κ(q):κ(d)],
    m_q=max(-v_q(t),0).

Then

    v_d(h_μ)=sum_(q|d) f_q m_q.                     (3)

To prove this, factor the monic minimal polynomial `H/h_μ` after completing
and passing to an algebraic closure. A prime `q` contributes `e_q f_q`
roots, each with target-normalized valuation `v_q(t)/e_q`. The Gauss
valuation of a product of monic linear factors is the sum of the minima
of zero and their root valuations. Hence the least coefficient valuation
of `H/h_μ` is

    sum_q f_q min(v_q(t),0)=-sum_q f_q m_q.

Primitivity gives `min_i v_d(h_i)=0`, which proves (3). This argument
retains residue degrees and does not count one geometric root per prime.

Every prime having its center in the original source has `v_q(t)>=0`.
Consequently the ENTIRE positive valuation of `h_μ` in (3) is supplied
by primes where the polynomial source coordinate `t` has a pole, hence
by primes missing from that source chart. Regular finite roots contribute
zero. At codimension one the stronger coefficient-ideal hypothesis gives
no additional content statement beyond primitivity: both already give
`min_i v_d(h_i)=0`. Its extra restriction concerns common zeros in
codimension two.

There is also an exact derivative order at a missing prime with `m_q>0`:

    min(v_q(∂_r t),v_q(∂_s t))=-m_q-e_q.            (4)

Indeed choose a tangential target parameter `w` and, after an unramified
coefficient extension, a normal parameter `u` with `d=u^e`. If
`t=u^(-m)c(w)+higher terms`, its normal derivative has leading term

    ∂_d t=-(m/e)c(w) u^(-m-e).

Tangential differentiation has valuation at least `-m`. At the generic
point of the reduced characteristic-zero curve `d=0`, at least one of
`d_r,d_s` is a unit. Expressing the two original target derivatives in
the `(d,w)` frame proves (4); the strictly different orders preclude
cancellation of the normal leading term.

Under the proposed hypotheses, (4) reads

    min(v_q(a),v_q(b))=-m_q-e_q<0.                   (5)

There is no contradiction: `a,b∈S` need not be regular at a missing
normalization prime. Replacing membership in `S` by regularity there is
exactly the unsupported bridge. Nothing in (1)-(3) makes that replacement.

## 3. An exact failure of the localized propagation implication

Consider the actual polynomial pair

    P=z,       Q=t²z+t,       J=-(2tz+1).

Here `t` is primitive since `z=P∈K`, and its equation is

    H(T;r,s)=rT²+T-s.                               (6)

The discriminant `1+4rs` is not a square in `C(r,s)`, so `μ=2` and (6)
is irreducible. Its coefficient ideal is the unit ideal because `h_1=1`.
Its homogeneous binary form is nonzero over every target point, so the
projective incidence is finite over the target.

Take `d=r`, which divides `h_2`. The only retained source prime above it
is `z=0`, with residue degree and ramification index both one. The
denominator `2tz+1` is a unit in `S_(z)`. Thus BOTH inverse derivatives

    ∂_r t=-t²/(2tz+1),       ∂_s t=1/(2tz+1)

are regular at every retained generic point above `d`. The reduced
finite equation at `r=0` is `T-s=0`, with simple root `T=s`.
Nevertheless `r` does not divide `h_1=1`.

The other projective root is visible in the chart `w=1/T`:

    r+w-sw²=0,        r=-w+sw².

At its generic point `v(r)=1`, `v(t)=-1`, and `f=1`. Thus (3) gives
`v_r(h_2)=1` exactly. On this branch

    T=-1/r-s+O(r),

and `∂_r t` has valuation `-2`, as (4) predicts. No finite root or
retained sheet has been discarded.

This IS NOT a counterexample to the full proposed lemma. Its inverse
derivatives are not global polynomials: `1/(2tz+1)` has a pole on the
actual source critical curve `2tz+1=0`. It is a counterexample precisely
to attempting the coefficient propagation prime by prime using the
hypotheses only after localization at the selected leading-coefficient
prime. Global polynomiality would need an additional argument connecting
the other source primes to the missing infinite root.

The incidence substitution and the two identities in (1) for this pair
were replayed exactly in Sage. The universal assertions (3)-(4) have the
valuation proofs above; they are not inferred from that replay.

## 4. The actual Keller adapter checks

The adapter supplied by the full-normalization ruling is valid. Let
`π:X→Y` be the actual finite normalization, with `U=A²` its original open
plane. Choose a ruling direction for which `τ:X→P¹` extends `t` and
`τ^(-1)(A¹)=U`, as established in `docs/full-normalization-ruling.md`.
The morphism `(π,τ):X→Y×P¹` is finite: its graph into `X×P¹` is closed,
and `X×P¹→Y×P¹` is the base change of finite `π`.

Its reduced closed image `Γ` is proper over `Y`, and each target fiber
has finite support since it is the image of the finite corresponding
fiber of `X`. Therefore `Γ→Y` is finite. Its generic affine equation is
the primitive minimal equation `H`; its closure is the irreducible
homogeneous divisor `H^h=0` in `Y×P¹`. If every `h_i` vanished at a
target point, that entire projective line would be contained in `Γ`,
contradicting finiteness. The Nullstellensatz yields `(h_i)=R`.

The primitive-direction assertion also has a finite exact argument.
Let `σ_1,...,σ_μ` be the distinct embeddings of the separable extension
`C(x,y)/C(P,Q)` into a normal closure. For each pair `i!=j`, the two
differences `σ_i(x)-σ_j(x)` and `σ_i(y)-σ_j(y)` are not both zero.
The equation

    a(σ_i(x)-σ_j(x))+b(σ_i(y)-σ_j(y))=0

excludes at most one constant projective direction `[a:b]`. Avoiding
these finitely many directions makes `t=ax+by` have `μ` distinct
conjugates, hence makes it primitive. This finite avoidance can be
intersected with the nonempty ruling-direction open set; two independent
directions can be chosen there. No unproved genericity or torsor adapter
is needed for these assertions.

## Endpoint

The global weakened lemma remains OPEN in this bounded attempt. The
first failed local implication and its exact polynomial witness are
Section 3. The leading-coefficient valuation is entirely accounted for
by missing roots in (3), and their derivatives have the exact pole
orders (4). The valid Keller adapter does not eliminate those poles.

No external theorem beyond standard finite-morphism, DVR, and separable
field facts is imported as a new premise. The local equations and proof
text are independently derived. No historical novelty, global falsifier,
integrality of `t`, or JC2 conclusion is claimed; no repository edit,
promotion, commit, push, or further delegation was performed.
