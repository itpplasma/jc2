# The non-proper value set, and a degree-ratio obstruction that does not need a simple root

17 September 2026. Imported statements: QUOTED-CHECKED, read in the primary
text. The derived corollary and the programme in section 4: AUTHOR-PROOF,
independent review required. Terminal verdict: OPEN.

## 1. What the literature gives for free

For a plane Keller pair, write `A_f` for the non-proper value set - the points
`b` with a sequence `a_i -> infinity` and `f(a_i) -> b`. Four imported facts,
all read in the primary text and recorded in `docs/literature-statements.yaml`:

- **CHAU07-EQ.** `f` has a polynomial inverse iff `f` has no singularity and
  `A_f` is empty. For a Keller pair, **JC2 is equivalent to `A_f = empty`**.
- **JEL93-T15.** `A_f` is empty or a uniruled hypersurface of degree at most
  `(deg P * deg Q - mu)/min(deg P, deg Q)`; in the plane, a curve all of whose
  components are rational, of degree at most `(r s g^2 - mu)/(r g)`.
- **CHAU04-T1.** Every irreducible component of `A_f` is parameterized by a
  polynomial map `xi -> (A xi^{m r} + lower, B xi^{m s} + lower)`, one integer
  `m >= 1` per component, with `(r,s)` the reduced degree pair of `(P,Q)`.
- **CHAU04-C1/C2.** `A_f = {R_0 = 0}` where `Res_y(P-u, Q-v) = R_0 x^N + ...`,
  and the equation-(2)-consistent weighted leading factor is
  `R_0 = C(B^r u^s - A^s v^r)^M + sum_{ir+js < M r s} c_ij u^i v^j`;
  `A_f` has exactly **one point at infinity**, with branch slope `r/s` and,
  for `u=c v^{r/s}`, `c^s=A^s/B^r`. The printed pp. 204 Corollaries 1–2
  reverse the coefficient direction/powers; retain them only as quotations,
  not as mathematical inputs. The corrected forms follow by substituting
  Chau's Theorem 1 equation (2).

This is a **finite, global, non-weight-homogeneous** object with an explicit
normal form and one integer `M` bounded through Jelonek's degree bound. It is
exactly the kind of invariant the RNS row algebra cannot produce, because every
row identity there is weight-homogeneous and `kappa` enters only at one
endpoint.

## 2. A corollary we can use immediately

**Claim (DERIVED-NOGRAPH).** For a Keller counterexample with `gcd(r,s)=1` and
`r,s > 1`, no irreducible component of `A_f` is the graph of a polynomial over
either coordinate.

*Argument.* A component that is the graph `{(t, h(t))}` has the proper
polynomial parameterization `xi -> (xi, h(xi))`, whose coordinate degrees are
`(1, deg h)`. A polynomial parameterization of a rational curve with one place
at infinity is unique up to `xi -> a xi + b`, so degrees are invariants of the
component. CHAU04-T1 forces them to be `(m r, m s)`. Then `m r = 1` with
`r >= 2` is impossible. QED, modulo writing out the uniqueness step.

## 3. Why this matters for the R17 frontier

R17 note 12 excludes a **simple** nonzero root of the first mixed Newton face
by constructing, for every fibre value `p`, an escaping arc with target limit
`(p, q_0(p))`, `q_0` polynomial, and then contradicting the pinned U2 line-
component input. The closed graph it constructs is exactly the object section 2
forbids. So:

- the exclusion follows from CHAU04-T1 alone, with **no simple-root
  hypothesis** and no line-component theorem;
- the simple root was only used to make the branch, and hence `q_0`, single
  valued.

**CORRECTED 17 September, by the R20 dicritical worker.** The guess above -
that a branch of multiplicity `k` gives a limit curve parameterized as
`xi -> (xi^k, q(xi))`, forcing `k = m r` - is WRONG. It conflates the SOURCE
ramification `k` with the IMAGE curve's own parameterization degree. `P` is
held exactly equal to `p` along the branch, so sweeping `p` sweeps the graph
`{(p,q_0(p))}`, which is properly parameterized by `xi -> (xi, q_0(xi))` with
degrees `(1, deg q_0)` **independent of `k`**.

The divisibility `r | k` is nevertheless true, and trivially so: the shared
face is `G = C^r`, so a root of `C` of multiplicity `mu` gives `k = r mu`
directly, with no branch construction at all. It is therefore not a new
constraint and carries no exclusion power.

What the correction gives instead is stronger. The image is a GRAPH, and
DERIVED-NOGRAPH forbids graphs outright for `r >= 2`. So the mechanism applies
at repeated roots exactly as it does at simple ones - see
`research/r20-dicritical/`, which carries it out under one explicit hypothesis
and names the gap.

## 4. The programme this opens

1. Prove the uniqueness step of section 2 and register DERIVED-NOGRAPH.
2. Redo the escaping-branch construction of R17 note 12 at a **repeated** face:
   identify the limit curve, prove it is one-dimensional, compute its proper
   parameterization degrees in terms of the face multiplicity `k` and the
   corrected data.
3. Compare with `k = m r`: every face multiplicity not divisible by `r`
   is then excluded outright.
4. Independently, bound `M` of CHAU04-C1 through JEL93-T15 and ask whether the
   RNS rows determine `M`.

**Falsifiers to run first.** The standing rational control `P = C^r`,
`Q = C^s + Z/(r C^(r-1))` is not polynomial, so it has no `A_f` in this sense -
it cannot test this route; a new control is needed. The identity map has
`A_f = empty` and must remain consistent at every step. Any step that would
also apply when `r = 1` is wrong, since `r = 1` is the divisible case where
counterexamples are classically excluded by elementary reduction.

## 5. What is NOT claimed

No theorem here excludes the RNS survivor. Section 2 is an argument, not yet
reviewed; section 3 is a programme with its first gap named - the limit curve
at a repeated face has not been constructed. Chau's Theorem 1 is stated in a
frame with `deg = deg_y`; its invariance under right automorphisms is asserted
by the source and must be carried explicitly when it is applied to the RNS
monomial leading form.

OPEN
