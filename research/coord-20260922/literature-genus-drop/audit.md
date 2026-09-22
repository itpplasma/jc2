# Literature audit: genus/monodromy of Keller-component fibres

Base revision: `300393d4` (origin/main, 22 Sep 2026). Worker: literature-only,
no computation, no proof claims. Evidence-status tags follow the repository
convention: QUOTED-CHECKED (primary text read and quoted), bibliographic
(record verified, theorem text not read), OPEN/UNREAD (flagged, not to be
cited as a theorem). This file adds no entries to `docs/literature.md` or
`docs/literature-statements.yaml`; a coordinator integration step should
import the new Neumann–Norbury (2000) material in §2 below if it is used.

## 0. Zotero check

`~/Zotero/zotero.sqlite` was queried directly (title search for
`%Jacobian%`, `%Keller%`, `%monodromy%`, `%genus%`, `%dicritical%`, `%fibres
rationnelles%`, and creator-surname search for Razar, Heitmann, Kaliman,
Friedland, Nemethi, Sigray, Dimca, Suzuki, Weber, Chau, Neumann, Norbury,
Keller). **Zero relevant hits.** This Zotero library is Chris's plasma-
physics/fusion library (8884 items, all MHD/stellarator/tokamak titles); the
surname matches (Le, Nguyen, Suzuki, Weber, Keller) are unrelated physics
co-authors. No JC2 source exists in Zotero. All citations below therefore
come from `docs/literature.md` / `docs/literature-statements.yaml` (already
extensive on this exact topic) plus fresh primary-text reads done in this
session, plus a few web-search-only (unread) leads that are marked as such.

## 1. (i) Genus of generic fibres of a Keller component

Already imported in this repository, all primary-text read unless marked:

- **Kaliman 1993** (Proc. AMS 117, 45–51, primary text, registry `KAL93-T1`):
  "If the Weak Jacobian Conjecture — JC2 restricted to pairs where every
  fibre of P is irreducible — is true, then the Jacobian Conjecture is
  true." This is the reduction that makes "a Keller component with all
  fibres irreducible" the target object for genus questions.
- **Friedland 1999** (Ann. Polon. Math. 72, 219–249, primary text, registry
  `FRIEDLAND99-C52`, Corollary 5.2 p.242/243): hypothesis "F=(f,g) is a plane
  Jacobian pair and every fibre V_t of f is irreducible"; conclusion "The
  monodromy action on H^1(V_t) of a regular affine fibre has no nontrivial
  fixed element. In particular, the genus of the projective closure Sigma_t
  of a regular fibre is at least two." Friedland's own text **credits the
  underlying genus inequality to Razar, Heitmann, and Lê–Weber**; none of
  those three earlier proofs has been independently read in this repository
  (see below).
- **Chau 2012** (Ann. Polon. Math. 105, 13–19, publisher-abstract read only,
  registry `CHAU12-SAMEGENUS`): "P: C²→C a polynomial whose fibres are
  irreducible curves of one constant genus" ⟹ "P is a coordinate." So no
  counterexample component can have every fibre irreducible **and** the same
  constant genus; genus must vary across fibres if the component survives.
- **Repository's own rederivation** (`docs/irreducible-fiber-genus.md`,
  author work, independent review pending, NOT literature): after Kaliman's
  target reduction, a direct unit/differential argument on `C(P)` excludes
  genus 0 (via a generic-fibre Mordell–Weil rank computation elsewhere in
  the same directory) and excludes genus 1 (via a self-contained "no
  nonconstant unit with nowhere-zero differential on a genus-1 curve with a
  pole" argument, stated and proved in that file). Genus ≥ 2 is **left
  open** there, matching Friedland's own scope. This is project work, not an
  imported theorem; flagging it here only because it is the load-bearing
  local state of the art for this question.
- **Razar 1979** (Israel J. Math. 32, 97–106, `10.1007/BF02764906`) —
  **UNREAD in this repository and in this session.** `docs/literature.md`
  line 444 already states: "Primary later bibliographies checked; original
  full text pending." A web search (not a primary-text read; treat as
  color only) reports the credited statement as: a nonzero-constant-Jacobian
  map F=(P,Q) is invertible if all fibres of P are irreducible *rational*
  curves — i.e. Razar's original theorem is apparently the genus-0 case of
  the Kaliman/Friedland/Nemethi–Sigray chain, later reproved by the others.
  **Do not cite this as a checked statement**; it needs a primary-text read
  before any exact hypothesis can be used.
- **Heitmann 1990** (J. Pure Appl. Algebra 64, 35–72) — read in this
  repository only for the degree/gcd bound (`gcd(deg P,deg Q)>=16`, several
  QUOTED-CHECKED propositions in `literature-statements.yaml`). No genus
  statement from Heitmann has been located or read in this repository; if
  Friedland's attribution is to be used at Heitmann's own hypotheses, that
  needs a separate primary-text check of Heitmann's genus argument, not
  assumed from the gcd-bound reading.
- **Lê, Weber 1994** (Kodai Math. J. 17, 374–381, primary text, registry
  `LEWEBER94-HYP`): standing hypothesis "f has no critical point"; with
  A(f) non-empty and a second critical-point-free g, "dicritical/bamboo data
  of the minimal compactification obstruct (f,g) from being a Jacobian pair
  in the two stated cases" — two specific excluded cases, **not** a general
  genus theorem. The repository notes this paper's title as it is actually
  printed is the Kodai one; `Lê Dũng Tráng and C. Weber, "Polynômes à fibres
  rationnelles et conjecture jacobienne à 2 variables", C. R. Acad. Sci.
  Paris Sér. I Math. 320 (1995), 581–584` is the companion CRAS announcement
  note, also **unread** in primary text (`docs/literature.md` line 446:
  "original full text pending").
- **Nemethi, Sigray 2002** (Studia Sci. Math. Hungar. 39, 361–367, full
  author-version PDF read, `docs/literature.md` line 440): §3 requires
  **every fibre connected** before Corollaries 3.1–3.2 (which give rational
  fibres ⟹ inversion, and exclude generic elliptic fibres). Connectedness
  is the standing hypothesis; the abstract omits it and must not be quoted
  without it.
- **Dimca–Sticlaru 2024** (arXiv:2406.19795v4, primary text read, registry
  `DIMCA-STICLARU24-BRIANCON-FIBRES`): exact formula (1.5) and Theorem
  1.7(1),(2),(5) checked; all-fibre irreducibility claims there are
  attributed to Artal Bartolo–Cassou-Nogués–Dimca 1994 (ACD, see §2), not
  independently reconstructed by Dimca–Sticlaru.

**Not found / not imported anywhere in this repository:** a genus-drop
theorem specific to a *Keller* component (as opposed to a generic-Jacobian-
pair result already listed). Item (i) is well-covered by the classical
chain Razar→Heitmann→Lê–Weber→Friedland→Nemethi–Sigray, but only Friedland,
Kaliman, Chau 2012, Nemethi–Sigray, and Dimca–Sticlaru have actually had
text read in this repository; Razar, Heitmann's genus argument, and both
Lê–Weber papers remain bibliographic-only.

## 2. (ii) Monodromy at atypical values / at infinity, weight-1 part

- **Neumann–Norbury, "Vanishing cycles and monodromy of complex
  polynomials"** (Duke Math. J. 101(3) (2000), 487–497,
  `10.1215/S0012-7094-00-10134-2`) — **primary PDF read in this session**
  (author preprint, `https://www.math.columbia.edu/department/neumann/
  preprints/monodromy3.pdf`; matches the Duke-published title/venue exactly
  — this is a genuinely new import, distinct from the already-cited
  Neumann–Norbury 1998 arXiv paper "Nontrivial rational polynomials in two
  variables have reducible fibres" that gives `AUDIT-NN98-T2`). Exact
  statements read, pp.1–4,8–9:
  - Def 1.1: vanishing q-cycles/cocycles `V_q(c)`, `V^q(c)` of a fibre
    `f^{-1}(c)` of `f: C^n -> C`, via a regular neighbourhood `N(c)`.
  - Thm 1.2: for `q>0`, `H^q(F;Z) ≅ ⊕_i V^q(c_i)` over the irregular values,
    and under this isomorphism `Ker(1-h^q(c_j)) = K^q(c_j) ⊕ ⊕_{i≠j}V^q(c_i)`
    for some `K^q(c_j) ⊂ V^q(c_j)`, so the **global-monodromy-fixed
    subgroup** is `H^q(F;Z)^Π = ⊕_i K^q(c_i)`.
  - Cor 1.5 (n=2 case, the plane case): "The groups `H_{2n-2}(f^{-1}(c),∞)`
    and `H^{2n-2}(f^{-1}(c),∞)` are freely generated by the fundamental
    classes of the irreducible components of `f^{-1}(c)`, so for q=1 ...
    if `r_c` is the number of irreducible components of `f^{-1}(c)` then
    `K^1(c) ≅ Z^{r_c-1}` and `V_1(c)/Im(1-h_1(c)) ≅ Z^{r_c-1}`."
    **Consequence used nowhere else in this repository yet:** if EVERY
    fibre of `f:C^2->C` (not just the generic one) is irreducible, then
    `r_c=1` for every `c`, so `K^1(c)=0` for every irregular value, hence
    `H^1(F)^Π = 0` — the global-monodromy-fixed subgroup is trivial. This
    is the honest, checked source of the "trivial fixed part" statement;
    see the disambiguation in §4 below, because it is **not** the same
    condition as "monodromy is trivial."
  - Thm 1.6: "A fibre of a primitive polynomial `f:C²→C` has no vanishing
    cycles if and only if it is regular." ("Primitive" is defined earlier:
    regular fibres irreducible, equivalently `f` is not `g∘h` with `deg
    g>1`.) I.e., for a primitive polynomial, **every atypical (irregular)
    fibre has some nonzero vanishing cycle** — a genus/topology change at
    every atypical value is forced, though the theorem does not by itself
    say the change is a genus drop rather than e.g. reducibility.
  - Thm 1.8: "A primitive polynomial `f:C²→C` has trivial global monodromy
    group if and only if `f` is rational of simple type, in the sense of
    Miyanishi and Sugie. The same conclusion already follows if only the
    monodromy `h_1(∞)` at infinity ... is trivial." Definitions given in
    the same paragraph (p.3): "rational" = generic fibre has genus 0;
    "simple type" = on a normal-crossing compactification `Y=C²∪E`, the
    extended map `f̄:Y→CP¹` has degree exactly 1 on every *horizontal*
    boundary component (the components on which `f̄` is non-constant).
    This sharpens/corrects Artal Bartolo–Cassou-Nogués–Dimca's [ACD,
    *Sur la topologie des polynômes complexes*, Progress in Math. 162
    (1998), 317–343 — cited as ref. [2] in this paper] earlier restricted
    version, which needed strong hypotheses on the homology of the generic
    fibre and the singularities of the other fibres; Neumann–Norbury drop
    those restrictions. **ACD 1994/1998 itself is not separately read in
    this repository — flag as UNREAD.**
  - p.8, eq. (6) (mid-proof, partial context — only pp.8–9 of a 10-page
    paper were read in this session, not pp.5–7 where the surrounding
    theorem is stated): an explicit genus formula
    `2·genus(F) = 1 - δ + Σ_i (e_{c_i} + r_{c_i} - 1)`, where `δ` is the
    number of horizontal boundary curves and `r_{c_i}` the number of
    irreducible components of the irregular fibre `f^{-1}(c_i)`. This ties
    generic genus directly to the count of irreducible components of every
    atypical fibre, i.e. gives a quantitative version of item (iii)'s
    "genus drop" question, but the theorem it belongs to (stated on an
    earlier page) was not captured in this session; **cite the formula only
    provisionally** until pp.5–7 are read.
- **Siersma–Tibăr 2000** (Publ. RIMS 36(6), 659–679) — already in
  `docs/literature.md`, read depth: publisher abstract/introduction only.
  General polar/monodromy-at-infinity machinery; explicitly ties its
  two-variable motivation to the Jacobian problem in the introduction, but
  no Keller-specific theorem has been read from it.
- **Parusinski 1995** (Compositio Math. 97(3), 369–384, primary Theorem 1.4
  read via Numdam) — TFAE for isolated-singularities-at-infinity `f`:
  C^∞-triviality near `t_0` / a gradient-growth condition / `μ`-constancy of
  the singularity families / constancy of `χ(X_t)`. Isolated-singularities-
  at-infinity is a standing hypothesis, not established for Keller
  components generally.
- **Broughton 1988, Siersma–Tibăr 1995, Némethi–Zaharia 1990** — all
  secondary (zbMATH review only) in this repository; tameness /
  Newton-non-degeneracy standing hypotheses in each, none established for a
  general Keller component.
- **Suzuki 1974** — bibliographic record only, landing page paywalled;
  no theorem text read anywhere. It is the traced origin of the
  "fibre-labelled Euler-characteristic-jump" viewpoint per the existing
  entry, but that attribution itself is secondary.
- **Ha Huy Vui, Lê Dũng Tráng 1984** (Acta Math. Vietnam. 9(1), 21–32) —
  read only via zbMATH review (S. Tajima) and a citing restatement in
  Parusinski 1995 p.370, which calls it "the Hà–Lê theorem": `f` is a
  locally trivial C^∞-fibration near `z_0` iff `z_0` is not a critical value
  AND `χ(f^{-1}(z_0)) = χ(generic fibre)`. Not read in the 1984 original.

## 3. (iii) Genus drop, dicritical components, submersion examples

- **Existence of "all fibres irreducible + submersion (no critical points)
  + genus ≥ 1" polynomials:** **no example was found, and no theorem
  forbidding one was found**, in either the repository or this session's
  reading. What the repository and this session's reading do establish:
  - Theorem 1.8 above shows that IF a primitive polynomial has trivial
    global monodromy group, it must be rational (genus 0) of simple type.
    Contrapositive: a genus-≥1 primitive polynomial cannot have trivial
    global monodromy group. It does **not** say a genus-≥1, all-fibres-
    irreducible, critical-point-free polynomial cannot exist — only that
    if one exists, its monodromy group is nontrivial (some element acts
    nontrivially on H^1(F), which is compatible with the fixed subgroup
    still being 0 by Cor 1.5).
  - **Briançon 1985** (unpublished, printed in Artal Bartolo–Cassou-Nogués–
    Luengo, Cours Inst. Fourier S24 (1993) p.12, already in
    `docs/literature.md` line 63): a critical-point-free polynomial with
    top homogeneous part `x^4y^6`. **This is not a Keller pair** (no second
    component) and the repository entry does not record its fibre genus or
    irreducibility; it answers only "critical-point-free polynomials
    exist," not the compound condition in the task.
  - **Artal Bartolo, Cassou-Nogués, Luengo 1993** (line 64): infinite
    families of critical-point-free polynomials in degrees 10, 16, `6n+4`.
    Same caveat: fibre irreducibility/genus of these families is not
    recorded as read in this repository.
  - Neither source has been checked in this session for irreducibility of
    every fibre or for generic genus; **this is the concrete open item**
    that would need direct primary-text (or direct computation) work to
    turn into a genuine "genus ≥ 1 submersion with all fibres irreducible"
    example or to rule one out.
- **Dicritical components of the Keller pencil at infinity:** the
  repository already has a reviewed dictionary (`docs/literature-
  statements.yaml`, id near line 575, Newton-Puiseux dicritical series ↔
  components of `A_f`) and Chau's degree-ratio theorem `CHAU04-T1`, Chau
  2004's `no line component` result, and Chau 2011's pencil-irreducibility
  theorem (`docs/literature.md` line 442). None of these constrains genus;
  they constrain the *number/degree* of dicritical branches, not the genus
  of the fibres they parametrize. No theorem specifically forbidding or
  describing genus drop *at a dicritical component* (as opposed to at a
  finite atypical value) was found in this repository or this session.
- **Genus-drop theorem, general polynomial (not Keller-specific):**
  Neumann–Norbury Thm 1.6 (§2 above) is the closest general statement:
  for a primitive polynomial, every atypical fibre has nonzero vanishing
  cycles, i.e. its topology differs from the generic fibre. Combined with
  the genus formula eq. (6) (partially read, see caveat above), this is
  suggestive but not by itself a "genus can only drop, never for a
  submersion" theorem, and it is not Keller-specific.

## 4. The flagged claim: "a Keller component with all fibres irreducible has trivial compact monodromy"

This needs disambiguation before it can be evaluated, and the two readings
give **opposite** answers from the sources actually read:

- If "trivial compact monodromy" means **the monodromy group acts as the
  identity** on H^1(weight-1 part) (Neumann–Norbury's sense, Thm 1.8): that
  is **false** in general for a Keller component — Thm 1.8 forces genus 0
  simple type for that to hold, while Friedland's Corollary 5.2 (already
  imported, primary-text read) proves that a Jacobian-pair component with
  every fibre irreducible has genus **≥ 2**. Genus 0 and genus ≥ 2 are
  disjoint, so the all-irreducible Keller case is precisely the case where
  Thm 1.8's monodromy-triviality **fails** (assuming Friedland's genus ≥ 2
  conclusion; this repository's own rederivation independently reaches the
  same genus ≥ 2 floor by a different argument, see §1).
- If "trivial compact monodromy" means **the global-monodromy-FIXED
  subspace is zero** (no nontrivial invariant vector; H^1(F)^Π = 0): that
  **is** supported, and is in fact exactly Friedland's Corollary 5.2 ("no
  nontrivial fixed element") restated, and it now also follows structurally
  from Neumann–Norbury Corollary 1.5 (`K^1(c) ≅ Z^{r_c-1}` vanishes fibre-
  by-fibre once every `r_c=1`). This is the weight-1/compact-part fixed
  subspace being trivial, which is the **opposite** condition from "the
  monodromy group is trivial."
- **Conclusion for the coordinator:** the two notions of "trivial
  monodromy" must not be conflated. Under the "fixed subspace" reading, the
  claim is already a theorem (Friedland 1999, primary-text read, already
  imported; independently supported by Neumann–Norbury Cor 1.5, newly read
  in this session) and is consistent with — indeed is the mechanism behind
  — the genus ≥ 2 floor already used in `docs/irreducible-fiber-genus.md`.
  Under the "monodromy group is trivial" reading, the claim is false for
  any surviving (noninvertible, genus ≥ 2) Keller component, by the same
  two sources. **No route in this repository should cite "trivial compact
  monodromy" for an all-irreducible Keller component without specifying
  which of these two senses is meant**, since one is an established fact
  and the other is an established falsehood for exactly the case in
  question.

## 5. Unread-items summary (do not cite as checked)

Razar 1979 (full text); Heitmann 1990's genus argument specifically (gcd
bound only is read); Lê–Weber 1994 Kodai paper's own genus statement beyond
the two bamboo/dicritical cases already extracted; Lê Dũng Tráng–Weber 1995
CRAS note (full text); Suzuki 1974 (full text); Ha Huy Vui–Lê 1984 (full
text, primary); Artal Bartolo–Cassou-Nogués–Dimca 1994/1998 (ACD, full
text); Neumann–Norbury 2000 Duke paper pp.5–7 (theorem statement surrounding
the genus formula eq. (6) on p.8, and the full corrected Miyanishi–Sugie
classification in §4, pp.8–9, whose non-isotrivial-example family and
degree-8 exception were read but whose "we have a proof but tedious, not
yet written down, tentative" caveat on p.8 should be preserved if cited);
Briançon 1985 and Artal Bartolo–Cassou-Nogués–Luengo 1993's fibre
genus/irreducibility (only the critical-point-free property is on record).
