# Novelty resolution for Theorem E: COLLIDES-WITH-PRIOR-ART (Chau 1999)

Fable/Claude, 21 September 2026. Primary text read: Nguyen Van Chau,
"Polynomial maps of C^2" [title as printed], Ann. Polon. Math. LXXI.3 (1999),
local file `literature/chau-1999.pdf`, pages 288, 296--297 (helpy_pdf text).

Verbatim (page 297): **Theorem 3.6.** Suppose `f=(P,Q)` is a non-zero constant
Jacobian polynomial map of `C^2`, `P,Q` monic in `y`. Then
`Pi_P ∪ Pi_Q = Pol(f,P) ⊔ Pol(f,Q) ⊔ Pi_f`, `Pi_P ∩ Pi_Q = Pi_f`, and
(iii) *For a polar series* `phi`: `deg P_phi = 1`, `Q_phi ≡ const != 0` if
`[phi] ∈ Pol(f,P)`; `P_phi ≡ const != 0`, `deg Q_phi = 1` if `[phi] ∈ Pol(f,Q)`.
Convention (page 296): a `pi`-series with `[phi] ∈ (Pi_P ∪ Pi_Q) − Pi_f` is a
*polar series*; `Pol(f,P) := Pi_P − Pi_f` (Newton–Puiseux types at infinity
of `P` that are not dicritical for `f`, i.e. along which `f` tends to infinity:
`Q → ∞`). **Corollary 3.7** (page 297): *For all* `c ∈ C` *the number of poles
of* `Q` *on the curve* `P = c` *is equal to* `#Pol(f,P)`.

Dictionary (author level, one line): a `Q`-pole `P`-dicritical component `E`
of CI-04 corresponds to a polar series class `[phi] ∈ Pol(f,P)`; `deg P_phi`
is the degree of `phi_P|_E`; so Theorem 3.6(iii) is Theorem E's "section"
statement and Corollary 3.7 is the count part of (E.1). CI-04's proof
(covering over `{|V|>R}`, Riemann extension, ZMT) is an independent
rederivation. Status for Theorem E: **INDEPENDENT-REDERIVATION /
COLLIDES-WITH-PRIOR-ART**; the statements themselves may be consumed as
QUOTED-CHECKED imports of Chau 1999 Theorem 3.6(iii) and Corollary 3.7
(proposed registry entries below), which strengthens rather than weakens
every downstream use (SI-stein-trace, CW-two-writings, CI-04b).

Not Chau's: the `lambda_E` dictionary from the dual tree, the resonance
ledger, Proposition D's control family `P_(b,m)`, and (E.2)'s repaired form.

## Proposed registry entries (for the registry owner)

    - id: CHAU99-THM36-III
      paper: chau-1999
      cite: "Nguyen Van Chau, Ann. Polon. Math. 71 (1999), Theorem 3.6(iii), p. 297"
      read: primary-text
      status: QUOTED-CHECKED
      hypotheses: "J(P,Q)=const!=0, P,Q monic in y"
      statement: "For a polar series phi of (P,Q): deg P_phi = 1 and Q_phi = const != 0 if [phi] in Pol(f,P); symmetrically for Pol(f,Q)."
      our_notation: "Every P-dicritical along which Q has a pole is a section of the P-pencil (CI-04 Theorem E)."
    - id: CHAU99-COR37
      paper: chau-1999
      cite: "Nguyen Van Chau, Ann. Polon. Math. 71 (1999), Corollary 3.7, p. 297"
      read: primary-text
      status: QUOTED-CHECKED
      statement: "For all c in C the number of poles of Q on the curve P=c equals #Pol(f,P)."
      our_notation: "The pole-end count b_p of every fibre of P is constant (CI-04 (E.1), count part)."
