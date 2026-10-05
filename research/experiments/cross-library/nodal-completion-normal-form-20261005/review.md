# Independent audit of the nodal completion packet

2026-10-05. Independent reconstruction preceded inspection of `verify.py`.

VERDICT: PASS

REVIEWED SCOPE:
The rational localized completion and its full finite normalization; the
all-order normal form in `C[t][[s]]`; cubic irreducibility for every
whole-plane polynomial pair with nonzero constant Jacobian; and the exact
polynomial negative and positive controls. No global polynomial completion
or JC2 conclusion is included in this verdict.

Frozen inputs:

- Exact base: `5db784d8a6fe12232fb4f5dfb0a0d60d6f49de09`.
- Candidate patch SHA-256:
  `6eefe310a262784f027564a060a3f89b90bd3e50ee5b7fb98cc5844226def56e`.
- Manifest SHA-256:
  `d9578cd6c7ca29ca9bc7617d711abd665b7495c32bbacdd95666b51e4c914df1`.
- All three candidate-file hashes and four source hashes match. The four
  source files also agree byte-for-byte with the exact base. The prescribed
  concatenated no-index patch reproduces the candidate digest.

FIRST BAD BRIDGE: none within the stated scope.

EVIDENCE:

1. **Rational control and source adapter.** Direct differentiation gives
   `J_(s,t)(P,Q)=1`; `h(0)=1` makes both outputs regular along every point
   of the central line. The node preimages are `t=1,-1`, with transverse
   image tangents. Multiplying by `h^2,h^3` and restricting to `h=0` leaves
   the nonzero generic residues `t^2,t^3`, proving genuine divisorial pole
   orders two and three. This is a map on `D(h)`, not on the original plane.
   The symplectic substitution in (4) satisfies `1+3u=h^2` and reconstructs
   (2) with the square-root branch having constant term one.

   The presentation
   `C[p,q,w]/(w^3-(3p-2)w+2q) = C[A,w]`
   follows by substituting `A=1+3(w^2-p)/2` in both directions. The monic
   cubic gives a free module of rank three. Its coefficient of `q` is the
   nonzero constant 2, so it is irreducible in `C[p,q,w]` and, by Gauss,
   over `C(p,q)`. The normal polynomial ring `C[A,w]` is integral over
   `C[p,q]` and therefore is its full integral closure in `C(A,w)`.
   This verifies the entire normalizer, not a chosen sheet or local germ.

   In the direction `(A,w) -> (s,t)`, the volume determinant is `2A/3`,
   exactly the target determinant in (6); division gives Jacobian one on
   `A!=0`. The omitted source divisor is exactly `A=0`, with image the
   stated cusp. This does not assert that the open source omits every
   target point of that cusp. Nonconstant units become available only
   after localization, which is precisely why the polynomial-source
   contradiction below cannot apply to this control.

2. **All formal corrections, uniqueness and continuous inversion.** For
   any pair with the prescribed slice, the cubic at `W=t` has zero residue
   and derivative exactly 2 in `C[t]`. At order `s^n`, the unknown coefficient
   occurs as `2W_n`; every other term involves earlier coefficients and
   polynomial coefficients of `P,Q`. Recursion therefore gives a unique
   root in the actual ring `C[t][[s]]`, with no bound on the degrees in `t`.
   This is uniqueness of the root reducing to `t`, not of all cubic roots.

   Define `A,v,u` by (11). The cubic yields `Q=v^3-Av`; the definition of
   `A` yields `P=v^2+2(1-A)/3`. Since `A=1 mod s`, the unique formal square
   root of `1+3u` with constant term one is `A`. Conversely any expression
   (8) produces that same cubic root, so `v,A,u` are uniquely determined.
   The determinant identity is
   `J(P,Q)=(2A/3)J(A,v)=J(u,v)`, with the stated `(s,t)` orientation.

   For Jacobian one, reduction modulo `s` gives `u_s=1`, hence
   `u=s+O(s^2)` and `v=t+O(s)`. Substitution is a continuous endomorphism
   of `C[t][[s]]`: `u^n` has order at least `n`, and polynomial coefficients
   evaluated at `v` contribute finitely to each fixed order. For this
   endomorphism `Phi`, `Delta=Phi-id` sends `(s^n)` into `(s^(n+1))`.
   Thus `sum_{k>=0}(-Delta)^k` is a continuous additive inverse. Since
   `Phi` is an algebra homomorphism, its inverse is an algebra homomorphism
   too. This proves invertibility with polynomial coefficients at every
   order. It also justifies compositions and the converse without replacing
   the ring by `C[[s]][t]`. Formula (13) follows from these first derivatives
   in the Jacobian-one case. No global inverse is obtained.

3. **Whole-plane polynomial cubic.** The source fraction field is
   `L=C(s,t)`. A reducible cubic over `L` has a root in `L`. Monicity makes
   that root integral over the normal ring `S=C[s,t]`, hence polynomial.
   The resulting polynomial `A` satisfies
   `A*J(A,W)=3*kappa/2`. Since `kappa!=0` and the only units of `S` are
   constants, `A` would be constant and its Jacobian would vanish, a
   contradiction. No nodal slice, finite normalization theorem or prior
   packet is needed for this argument. Normality applies to roots already
   in `L`; it does not descend an algebraic root from a formal extension.

4. **Controls and verification.** The negative control has exactly
   `J=1+s*(3/2-4t)`. Its quadratic-in-`s` discriminant has a simple
   `W-t` factor: the other factor restricts to `-16` at `W=t`.
   It is therefore not a square in `C(t,W)`. The leading coefficient 2
   makes the quadratic primitive, and two applications of Gauss transfer
   irreducibility to `C(s,t)[W]`. Its central slice still supplies the global
   formal Hensel root. It refutes only an inference from irreducibility
   plus such a root; its nonconstant Jacobian excludes it as a Keller pair.

   The positive control `(s+t^2,t)` is an actual polynomial automorphism,
   with inverse `(p-q^2,q)` and all four compositions verified. Its cubic
   is also irreducible: viewed as linear in `s`, its coefficient `-3W`
   is coprime to its constant term. No nodal slice is imposed on this control.
   An independently chosen positive pair `(s+t^2,t+(s+t^2)^2)` also has
   Jacobian one and an irreducible cubic. Separate exact calculations
   verified the rational identities, pole residues, negative discriminant,
   and an arbitrary high-`t` correction reconstructed through `s^3`.
   The packet verifier then reproduced its complete 43-check receipt at
   order five without changing any candidate file. These finite checks
   support implementation accuracy; the recursion proves the universal
   formal assertion.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES:
If a polynomial nodal Keller completion exists, its selected formal root
has degree three over `L` and is not rational. The normal form characterizes
all formal completions, but gives no criterion forcing their outputs to be
polynomial on the original plane. No unsupported descent is hidden here.

UNNECESSARY DEPENDENCIES:
The earlier square-root and collision-potential packets are provenance and
nearest-failure evidence, not premises. The formal theorem needs only the
slice and characteristic zero; its automorphism conclusion additionally
uses Jacobian one. The polynomial irreducibility lemma needs neither the
slice nor the formal theorem, only monicity, normality, constant units and
the displayed Jacobian identity. Finite jets do not prove either theorem.

NON-CLAIMS:
No existence or exclusion of whole-plane polynomial nodal completions;
no universal reduction of collisions to this nodal slice; no polynomial
counterexample, unrestricted JC2 result, or novelty claim for the prior fold
model. The rational example falsifies forced branching at the formal and
localized scopes only. The explicit global polynomiality gap remains open.

REOPENING CONDITION:
A new argument controlling polynomial descent of both outputs of (8) under
all allowed corrections, with the original source and its constant units
retained. Another finite jet or a claim that the visible square root must
persist does not provide that input.

Frozen candidate, manifest and source bytes were checked again after this
review was written; the controller alone owns integration and promotion.
