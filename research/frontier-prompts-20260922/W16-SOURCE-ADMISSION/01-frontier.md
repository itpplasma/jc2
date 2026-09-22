# W16 source admission: frozen author frontier

22 September 2026. Author: GPT-6 Astra. Mode: REPAIR. Source revision:
`25afb3792bcba96067ea5f543e84fcc592d90765` (`main` and local `origin/main`
at intake). Author packet only; no independent review, authoritative update,
commit, or publication is supplied by this task.

## Terminal claim and carrier

Let `F=(P,Q):X=A2_C -> T=A2_C` be the actual Keller map, with
`R=C[P,Q] subset S=C[x0,y0]`, fields `K subset L`, and normalization
`A` of `R` in `L`. Keep `Y=Spec A` and its actual open immersion
`X -> Y`. Select a missing prime `M`, and assume the SAME partial open
`V=X union M` is affine, smooth, and has `M=A1`. Let `e` be its normal
ramification index for `pi:Y -> T`. The requested scope also assumes
residue degree one.

Produce polynomial coordinates `(x,y)` of this original `S`, the normalized
cyclic base change of `V`, and one actual affine chart plane on it, giving

    x=u^(-q), y=u^(q+e)(c-beta(1/u)), beta in w C[w],
    A_chart=P o theta, B_chart=Q o theta in C[c,u],
    Jac_(c,u)(A_chart,B_chart)=q*kappa*u^(e-1).

Here `kappa=Jac_(x,y)(P,Q)`. The negative sign in the gap audit's
`Jac_(c,u)` formula is a variable-order error: the negative formula uses
`Jac_(u,c)`. The Laurent map `theta` itself is not polynomial at `u=0`.
The chart-to-`V` morphism and its composite with `pi` are regular there.

## Scope subtraction and information gain

The task discharges a source-to-chart construction. It assumes no marked cap,
ordinary infinity, coprime target degrees, or prescribed boundary singularity.
It therefore addresses an entrance missing even when the reviewed Stein
contract cannot yet be applied. It does not revisit the closed smooth
one-prime coprime marked-cap class or seek a new exclusion inside that class.

The closest controls are W14's global-cover failure and its non-Keller
one-prime surfaces. The new information is the local unit-root normalization
at every point of `M`, followed by a chart inside that SAME normalized base
change. Keller enters separately through its actual two-form identity.

## First gap, falsifier, and consumer

First missing implication at intake: BGV's affine-line fibration and cyclic
base change -> a literal chart of the selected actual `V`, with global
polynomial target pullbacks and correct normal order.

Decisive falsifiers: boundary ramification of the normalized cover despite
smooth `V,M`; failure of a selected BGV bundle chart to contain the whole
retained plane; a transition requiring rational functions beyond Laurent
polynomials; or an actual regular target coordinate pulling back with a pole.

Forbidden inferences: the cover is globally etale/free; the chart is a new
Keller source; `theta` is polynomial; `beta` has degree `<n` for `q>1`;
residue one implies coprime chart degrees; or a partial chart constructs a cap.

Consumer: the literal W16 algebraic chart and reviewed retained-reciprocal
obstruction RL, then the reviewed coprime/prime-degree chart exclusions when
their INDEPENDENT degree hypothesis holds. The first remaining application
gap after admission is chart degree coverage.

## Frozen dependencies

Paths below are relative to the repository. Git blobs are content fingerprints
of the actual worktree reads; none of these files was modified in this task.

| Dependency | Git blob |
| --- | --- |
| `PLAN.md` | `bebf9253669890b52fd6231fb90c81a9037b0eda` |
| `docs/agent/research-workflow.md` | `d76ff0734e362a636accd18d554cd422177c0a4d` |
| `docs/target.md` | `de4fa08a07b74bb7659891830e1619e69a063f3c` |
| `docs/idea-triage.md` | `3cc4938d93d57c41217d71cf62612bac21a633ef` |
| `research/final-assembly-20260921/review-gap-luna-20260922/w16-rl-entrance-gap.md` | `dffedd1465ab240fd08f296614d748dc08a1e9bb` |
| `research/unblock-round-20260920/torsion/workers-20260921/R1-embedding-E-in-Y/02-result.md` | `573706a21bfc5f6e89ec652bebf0b94db2ff3a23` |
| `research/unblock-round-20260920/torsion/workers-20260921/R1-embedding-E-in-Y/review-fable-chart-normal-form-20260921.md` | `fb0ee7cd5d8c1670edfdd0b1f1a8243933527d65` |
| `research/unblock-round-20260920/torsion/workers-20260921/ONE-PRIME-monomial-jacobian/02-result.md` | `12fc5597268885cc9070730fbdb919d8e7b84d46` |
| `research/unblock-round-20260920/torsion/workers-20260921/ONE-PRIME-monomial-jacobian/review-independent-20260921-75bb5782/review.md` | `ffb50e8d3060913e01e78e5ce94fbae00935e8fd` |
| `research/literature/bgv-2026-endomorphisms-dossier.md` | `acc3674bdce721b40bf807d64652a43c1327c39b` |
| `research/route-A-20260921/SF-958d25f2-astra/03-cyclic-chart-source-guard.md` | `3b6143c938fcfa225fad71b865382964ff50ff7d` |
| `research/frontier-global-20260920/C/201-actual-keller-source-interface.md` | `6b172e8fac3217a752b022708681d8a88e5a352f` |
| `research/frontier-global-20260920/C/202-luna-review-actual-keller-source.md` | `e6c763738a67c59bb47d75887cf32fa24b9e2dea` |
| `research/frontier-global-20260920/C/immersed-source-extension-20260921.md` | `be44ed7b1118e00ccc5ed23d9c3d26a2cad2afb6` |
| `research/frontier-global-20260920/C/299-luna-review-immersed-source-extension.md` | `24c463620b20a35b297c4cc26b86df91350c8a13` |

The Fable chart review is prior author-family reconstruction, not the fresh
independent review required for this new packet. Its unrestricted-beta warning
is retained; no review status is inherited from it.

## Primary source passport

[Borisov--Gabber--Vasiu, arXiv:2609.05746v1](https://arxiv.org/pdf/2609.05746v1),
*On endomorphisms of affine spaces and the Jacobian problem*, printed date
9 September 2026. Downloaded this version to
`/tmp/jc2-w16-source.661AJA/bgv-v1.pdf`; SHA-256
`814c3f2572f660a47778663384077d6357e9947f1585c1e16372f6cdbe138425`, matching
the dossier. The actual PDF has 175 pages; the dossier's 176-page count is a
metadata error without effect on the cited printed pages.

Read depth: Lemma 11.1, Theorem 11.2 and its proof, and Corollary 11.4 and
proof, printed pp. 51--55; terminology passages p. 16 and Remark 25.6 p. 115.
The load-bearing import is Theorem 11.2(1),(3.a),(3.c): on the given affine
surface, the cyclic base change has an affine open cover by affine-line
bundles over the new `P1`. The proof p. 53 identifies those opens by deleting
the other components of the infinity fibre. The paper's bundle terminology
allows torsors; it does not supply a global zero section.

The argument below proves the smooth-boundary adapter itself and does not
assume the dossier's DERIVED assertion that smoothness implies `q` boundary
lines. Corollary 11.4(2) can produce affineness of the partial open, but that
property is an explicit theorem hypothesis here. No literature registry is
promoted by this packet.

## Checkpoint and review boundary

`02-proof.md` is the full proposed admission proof, including the extension
to arbitrary residue degree. Its status is AUTHOR-PROOF only. Exact controls
check map direction, branching, the high-degree-beta mutation, and target
regularity versus Keller; they do not certify BGV or the geometric proof.

Fresh review must reconstruct the normalized cover, the SAME-carrier bundle
open, transition normalization, boundary valuation, different, and RL ring
direction. It must keep source admission separate from degree coverage.
