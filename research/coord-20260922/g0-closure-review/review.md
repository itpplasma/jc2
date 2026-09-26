# G0 closure review: Keller, mu>1 => complete reduced nonproper divisor, A1-normalized components

| | |
|---|---|
| Verdict | **G0 CLOSED at reviewed level** (literal G0 of 06 s.1.6); coprime-type add-on rests on QC `CHAU04-T1` |
| Chain | genus-drop proof.md s.1 (X, Z, purity) + Theorem A (A3) [IPWS, review-theoremA-sonnet] + this review's step 1 (A_F=pi(Z)) and step 2 (A1 descent) |
| Node | `R19_NONPROPER_PRIMARY` (OPEN) is the wrong carrier; record G0 as a new node depending on `C_20260922_KELLER_GENUS_DROP_BUDGET` |
| Circularity | none: Theorem A uses no Keller, Kaliman or nonproper input; 15-node dependency closure has no R19/G0/interface node |
| First bad bridge | none; one unproved line (proof.md l.88 "A_f = pi(Z)") is supplied below |
| Corrections | Z_i need not be ISOMORPHIC to A1 (unibranch, possibly cuspidal); JEL93-T15 gives rational, not polynomial images |
| Base | HEAD `661526b2`; proof.md sha256 `6f59a9ac5f01bfb1`, 05 sha256 `87587e810cfb30f3`, both clean at HEAD |
| Reviewer | fresh Claude reviewer; authored neither route nor Theorem A |
| Not re-derived | Theorem A's topology (reviewed, and re-read here: argument sound); classical ZMT, Nagata, density facts |

## Setting (proof.md s.1, re-derived)
F=(P,Q), J=kappa!=0, mu>1. F is etale, hence quasi-finite and dominant. N := integral closure of
C[P,Q] in C(x,y) is finite (Nagata) and lies in S=C[x,y] (S normal). ZMT: C^2 is open in X=Spec N.
X is irreducible (N a domain), so the IPWS scope "X irreducible" of the Theorem A review holds.
Z=X\C^2 is pure one-dimensional (the Hartogs/separatedness argument of l.77-81, also in Astra s.1).
Z nonempty: else F=pi is finite etale over simply connected A^2, so mu=1 (also 05 Lemma 1).

## (1) A_F = pi(Z), every point has a missing branch, every component is some pi(Z_i)
Proof. If y is not in pi(Z) (closed: pi finite), take a compact neighbourhood U missing pi(Z). Then
F^{-1}(U)=pi^{-1}(U) is compact (finite maps are proper), so y is not in A_F. Conversely let
y=pi(z), z in Z. C^2 is Zariski-dense open in irreducible X, hence Euclidean-dense (standard), so
z = lim x_n with x_n in C^2. F(x_n) -> y, and (x_n) has no limit point in C^2 (the only limit in the
Hausdorff X is z, not in C^2). So F^{-1}(cl U) is noncompact for every neighbourhood U of y: y in A_F.
Hence A_F = pi(Z) = union_i pi(Z_i), and y in A_F iff pi^{-1}(y) meets Z (a missing branch over y).
Each pi(Z_i) is an irreducible closed curve (finite map, Z_i irreducible 1-dim), so each component
Gamma_j of A_F equals pi(Z_i) for at least one i (several i may share a Gamma_j).
Only quasi-finiteness enters (1); control F=(x,xy) is not quasi-finite, C^2 not open in its A^2.

## (2) Normalization of Gamma_j is A1
Used: Theorem A (A3) (normalization Zt_i of Z_i is A1), finiteness of normalization, Lueroth.
nu_i: A1=Zt_i -> Z_i -> Gamma_j is finite (normalization, closed immersion, finite pi) and
surjective. A1 is normal, so it factors through Gammat_j (normalization), A1 -> Gammat_j finite
surjective. Lueroth: C(Gammat_j) subset C(t) is rational, completion P^1. Extend to P^1 -> P^1,
surjective; A1 maps into Gammat_j, so every boundary point of Gammat_j is the image of infinity;
the boundary is nonempty (Gammat_j affine), hence one point, and Gammat_j = A1. (Finiteness is not
needed for this last step; nonconstancy suffices.) Gammat_j -> Gamma_j is finite birational with
polynomial coordinates. Note: Theorem A gives Zt_i = A1 and Z_i unibranch/homeomorphic to C, NOT
Z_i = A1 as the task statement says; only the normalization is used, so nothing is lost.

## (3) Complete reduced divisor
D := sum_j Gamma_j with multiplicity one, the reduced structure on the closed set A_F. Purity:
each Gamma_j = pi(Z_i) is one-dimensional, and A_F has no isolated points since it is a finite
union of such curves. Completeness: D = A_F exactly by (1). Nonempty by the Setting.
JEL93-T15 is NOT needed; it is consistent (uniruled hypersurface, rational components) but its QC
text gives rationality only, not polynomial images (that is CHAU04-T1, cf. 05 Remark s.3).

## (4) Theorem A hypotheses, Kaliman direction, circularity
Theorem A's hypothesis: X normal affine, C^2 open, X irreducible (review Gap 1). All hold for the
finite normalizer of ANY Keller pair; no Kaliman direction is used in s.2 (proof.md l.149 "No
Keller hypothesis is used"). The Kaliman reselection (`C_20260922_KALIMAN_CONNECTION_RESTART`) is a
polynomial TARGET automorphism alpha: C[alpha(P,Q)] = C[P,Q], so X, Z are unchanged and
A_{alpha F} = alpha(A_F); even if some consumer cites the node in its Kaliman setting, G0 transfers.
proof.md s.1 cites CHAU07-EQ for nonemptiness; replaced above by an internal argument. The l.142
remark ("D a union of rational curves") is an optional alternative, not used. Transitive closure of
`C_20260922_KELLER_GENUS_DROP_BUDGET` (15 nodes, `proof_context.py --all-deps`) contains no R19,
divisor-interface or normalization-A1 node. The node's `review:` field names the B-E review;
Theorem A's review appears only in `boundary`; cite review-theoremA-sonnet explicitly.
Re-read (A1)-(A3): H^1(D)=0 chase, class independence, QHS link, duality plus Hamm vanishing and
the normalization sequence are correct.

## (5) Comparison with the author routes
Fable 05: Lemma 1 (proper local homeo => trivial covering) is correct. Lemma 2 (JEL93-T15) is
superseded. Lemma 3 imports CHAU04-T1 for a polynomial parametrization. Lemma 4 is correct and is
exactly step (2) applied to Chau's map instead of nu_i; its k|m arithmetic is correct. The new
chain replaces Lemmas 2-3 for the A1 conclusion, so literal G0 no longer depends on any quoted
import. Fable's STRONGER package (common coprime type (d,e), coordinate degrees (m'd,m'e), one
point at infinity), used by the 06 s.2 case tree and registry l.198, still needs CHAU04-T1 [QC]
plus Lemma 4. Parametrization degrees of Gammat_j -> Gamma_j are intrinsic (unique up to affine t),
and Chau's frame is a source change leaving A_F fixed, so that transfer is sound as a QC import.
Astra s.1-2: s.1 is step (1) done algebraically. s.2 gets Zt_i = A1 from C201/C202/C126 boundary
plumbing; Theorem A replaces that; its Riemann-Hurwitz descent matches (2). Unreviewed, now unneeded.

## Recommendation
G0 as INDEPENDENT-PASS-WITH-SCOPE on a new node depending on `C_20260922_KELLER_GENUS_DROP_BUDGET`
with this review; scope: literal G0. Coprime-type extension separately, via QC `CHAU04-T1`.
`R19_NONPROPER_PRIMARY` concerns an RNS-invariant goal; leave it unchanged.
