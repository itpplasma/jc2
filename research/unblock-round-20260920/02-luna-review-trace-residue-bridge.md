# Luna Max review: trace-residue bridge identity

Reviewer: Luna Max, 20 September 2026. Frozen base:
`084d88326b0e5ef0e442e8ac9c857a0f1216bd06`.

Reviewed packet and controls:

- packet `research/unblock-round-20260920/packets/P-S06-trace-residue-bridge.md`
  (SHA-256 `3e817f8769677b06788d783c5025580319f8e091794f9580335b065aa7ee89f0`);
- trace/checker `P-S06-trace-residue-bridge-check.py`
  (SHA-256 `1b03679d4757eedba1a9e681aa8acdec0c1d1b894166eedc792f70b3c0f2a469`);
- Gelfand--Leray/R17 checker `P-S06-trace-residue-bridge-r17.py`
  (SHA-256 `6bf0832636bacd75ce3622cad6178c48c53a72cb2d2bf8f47040bde3cdadaf77`);
- mutation checker `P-S06-trace-residue-bridge-mutations.py`
  (SHA-256 `536bc7b6208a3ca5909fb8f30ae5e2d830338be626a7702a72eaff360690b4e4`);
- degree/escape checker `P-S06-trace-residue-bridge-degrees.py`
  (SHA-256 `4ceacf1037eb01ed27edcf6d53339ab8c99c5a64ffa8b174e3025503c981366f`).

## Verdict

**PASS WITH SCOPE.** The residue formula for the field trace, the generic
escaping-puncture dictionary, the polar-order bounds, and the Gelfand--Leray
identities are correct at the stated hypotheses. The packet is explicit that
these identities supply no new vanishing theorem and do not close JC2. The
RNS-survivor computation and the proposed two-sided P/Q-fibre comparison were
not performed and remain open.

## Independent reconstruction

For generic `c` and `d`, normalize each component of the compactified fibre
`P=c` and apply the residue theorem to

    omega = f dQ / (Q-d).

At a smooth affine point with `Q=d`, `Q-d` is a uniformizer and the residue is
`f(p)`. At all other affine points the form is regular. Therefore the sum of
affine residues is the field trace `Tr_{C(P,Q)/C(P,Q)}(f)` evaluated at the
generic fibre point, and the negative of this sum is the sum over pole and
finite-valued punctures. Expanding at a pole `Q ~ t^(-e)` gives a polynomial
part in `d` of degree at most `floor(A/e)`. Expanding at an escaping point
`Q-b ~ t^m` gives a principal part at `d=b` of order at most
`floor(A/m)`. The genericity exclusions in the packet remove critical values,
singular-point identifications and contracted fibre components, which are the
places where the affine-residue identification could fail.

For a Keller map, the normalization/open-immersion description identifies
finite-valued punctures with points of the missing divisors over
`S_F cap {P=c}`. At a generic transverse point, the aggregate contact order
over a target component is the sum of the ramification indices, `m_i`. The
per-branch equality `m_gamma=e_j` is only promoted under the packet's E2
smoothness hypothesis; without E2 the packet correctly retains only the
aggregate statement. The pole-order bound agrees with the already reviewed
codifferent/valuation bound, so it is a cross-check rather than a new source
obstruction.

The Gelfand--Leray form satisfies

    d(g restricted to P=c) = J(P,g) eta_P.

Residues of this exact differential vanish for every polynomial `P`, not only
Keller maps. For a Keller pair, `dQ restricted to P=c = eta_P`, and the closed
form `Q dP + x dy` has a polynomial primitive `R`; hence
`J(P,R)=x P_x` and the R17 residue invariant follows. This establishes the
claimed relationship without treating R17 as a new independent obstruction.

## Exact controls

All four executed scripts exit zero. The independent algebra-trace and
parametrized-fibre oracles agree on 36 identity checks; 20 principal-part
order checks and 36 polynomial-part degree checks pass; the Gelfand--Leray
checker reports zero residue failures; and all six mutations are detected.
The non-Keller rows correctly include both positive and negative controls,
including the affine-ramification failure of the escape identity. The Keller
rows are automorphisms with polynomial A1 fibres, so the escaping-branch half
cannot have a nontrivial Keller positive control without producing a JC2
counterexample; the packet records this limitation rather than hiding it.

## Scope and first unresolved ancestor

Promote the following scoped claims:

1. Theorem 1, the trace-residue identity for a dominant polynomial map at
   generic fibres, with its pole/principal-part bounds.
2. Theorem 2's escaping-value dictionary under the stated open-immersion,
   generic-line and E2 hypotheses; retain only aggregate contact outside E2.
3. Theorem 3's order/degree dictionary as an independently derived
   cross-check of `R30_A3_A1_M1_POLE_BOUND`.
4. Lemma 4 and its exact R17 specialization.

Do not promote the identity into a source-forcing theorem, `Tr(f)` regularity
for a hypothetical counterexample, or a claim that the K1 family closes the
R17 residue-method boundary. Chau, Jelonek and Zariski inputs remain imported
at the repository's recorded scope; no external literature verification was
performed in this review. The first unresolved mathematical step is the
target-side assembly/two-sided P/Q comparison on an actual surviving source,
which the packet did not execute and which may still hit the existing residue
boundary.

Promotion: **INDEPENDENT-PASS-WITH-SCOPE** for
`UNBLOCK_20260920_TRACE_RESIDUE_BRIDGE_IDENTITY`; the original R27 bridge
remains open at its source-forcing scope.
