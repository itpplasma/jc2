# V-S11-B0-bezout — adversarial verification, lens: mathematical correctness

Verifier: adversarial reviewer (Opus 5), 20 September 2026.
Target: `P-S11-B0-bezout.md` (idea S11-B0-bezout), claimed status PROVED-HERE.
Repository read-only at HEAD `05274c1a`. sympy 1.14.0, Python 3, exact QQ.

**VERDICT: CONFIRMED-WITH-SCOPE.**

Every proof I could re-derive independently from the statements (not from the
packet's prose) is correct: Lemmas A, B, C, D, E, Corollary D' and Theorems 1,
2, 3 survive re-derivation and replication on a Keller pair the packet never
used, with an independent `I_inf` algorithm. The main statement — packet 22's
identities are correct, and the route they open is an exact re-encoding of the
escape data, not a new constraint — is correct as a claim about identity
content. Three claims must be cut or narrowed; one (novelty item 3) is REFUTED
by the repository.

## 1. First bad step

No bad step in the proofs of §2–§7. The first incorrect claim is **§8, novelty
bullet 2** (= the packet's claimed novelty item (3)):

> "(T1) ... the only thing added is the flatness argument ... I did not find a
> repository node stating the flatness of `pi` explicitly; if there is none,
> that half-page is the reusable piece."

There is such a node, stating more than Theorem 1:

- `docs/proof.md:59` — "**Theorem 4.** A is finite locally free over R, of rank
  mu."; `:69` — "Miracle flatness (Stacks 00R4) applies at every q. Hence A is
  flat over R. Finiteness makes it finite locally free, with rank [L:K]=mu."
- `docs/normalization-boundary-budget.md:9` — "A is finite locally free of rank
  mu and ... F factors through an open immersion U -> X."
- `docs/normalization-boundary-budget.md:102` — "Since pi is finite flat of rank
  mu, the sum of these lengths over every closed target fiber is exactly mu. At
  a generic point of Z_j, the local transverse model ... is zeta=u^(e_j) ...
  Consequently ell_j=e_j away from a finite set on Z_j."

That is verbatim Theorem 1(i), (ii) and (v). The Auslander–Buchsbaum route is a
correct re-proof of the banked miracle-flatness argument. Theorem 1 is **true
but not new**; the hedge "if there is none" resolves negatively. Repair: delete
novelty bullet 2, cite `docs/proof.md` Thm 4 and
`docs/normalization-boundary-budget.md` §1, §5.

## 2. Replication log

### 2.1 Byte-identical re-run of the packet's three scripts

    python3 P-S11-B0-bezout-identities.py > VREP/rep-identities.out   # IDENTICAL
    python3 P-S11-B0-bezout-infinity.py  > VREP/rep-infinity.out      # IDENTICAL
    python3 P-S11-B0-bezout-topform.py   > VREP/rep-topform.out       # IDENTICAL

`diff` empty in all three cases; the quoted excerpts match the regenerated
`.out` files (IDENTITY/NEG/MUT lines checked individually).

### 2.2 Lemmas A, C, D re-derived (`V-S11-indep-A.py`, own code)

Generic `P,Q` of degree 3 with 10 symbolic coefficients each, symbolic `r,s`,
**no** assumption `J = 1`:

    LemA universal  X(P) - r*P*J   = 0
    LemA universal  X(Q) - s*Q*J   = 0
    LemA universal  divX - (r+s)*J = 0
    LemC universal  M*(P,Q)^T - (A,B)^T = 0 0
    LemC universal  det M - r*s*J       = 0

So Lemma A is the `J=1` specialization of a universal identity, and
`det M = rs J`. Conceptually `X = F^*(r u ∂_u + s v ∂_v)`, polynomial precisely
because `F` is etale — which is why it is no hypothesis. Uniqueness via
`dP ^ dQ` nowhere zero is correct.

Lemma D re-derived by hand: differentiating `D X = (rP, sQ)^T` and using
`X ≡ 0 mod (P,Q)` (needs only `(A,B) ⊆ (P,Q)`, so it holds for all `r,s`, not
only `rs != 0`) gives `∂X ≡ D^{-1} diag(r,s) D`; with `X_1 = S_y+(r+s)x`,
`X_2 = -S_x`, `det ∂X = S_xx S_yy - S_xy^2 - (r+s)S_xy ≡ rs`. Correct.
Corollary D' then follows from Lemma C (`rs != 0`) and is packet 22's own
equation (4) read back at the equilibria: packet 22 §4 asks for a refutation of
packet 22 §1. D' is right; it is a consistency observation, not new mathematics.

### 2.3 Fresh Keller pair (`V-S11-indep-B.py`)

`P = x+(y+x^2)^3 = x^6+3x^4y+3x^2y^2+y^3+x`, `Q = y+x^2`, `J = 1`, `a=6`, `b=2`
(the packet used only `a+b <= 6` and never `a > b`). Ideal equality by lex
Groebner in both directions:

    r=2 s=3: deg F,G = 7,6  (1) True  (4) True  resonant: False
    r=3 s=7: deg F,G = 7,6  (1) True  (4) True  resonant: False
    r=3 s=1: deg F,G = 2,1  (1) True  (4) True  resonant: True
    r=1 s=1: deg F,G = 7,6  (1) True  (4) True  resonant: False

The collapse `(7,6) -> (2,1)` at `r b = s a` reproduces Lemma E(i) on a pair the
packet never tried.

### 2.4 Theorems 2 and 3 with an INDEPENDENT `I_inf`

The packet uses `dim ker(M_z^{dim Aq})` in a chart algebra. I used: generic
change `(x,y) -> (x+3y, 5x+7y)`, homogenize to literal degree, `I_inf` =
multiplicity of `z` in `Res_y(f_h,g_h)` (degree `deg f · deg g` asserted). `N` =
standard monomials of a grevlex Groebner basis. Neither is computed from the
other.

    Theorem 2, raw pair:
      t=(0,0):   N = 1, deg*deg = 12, I_inf = 11, ab-I_inf = 1  -> OK
      t=(1/3,2): N = 1, deg*deg = 12, I_inf = 11, ab-I_inf = 1  -> OK
    Theorem 3, eigenfield pair:
      r=2,s=3: N=1, dF*dG=42, I_inf=41, diff=1 -> OK
      r=3,s=1: N=1, dF*dG=2,  I_inf=1,  diff=1 -> OK

Re-derived: `P-a0, Q-b0` are coprime (a common factor divides `J=1`), closures
share no component, every affine local multiplicity is 1 by etaleness, so the
affine Bezout part is `N(t)`; the same for `(F^t,G^t)` whose ideal equals
`(P-a0,Q-b0)` by Lemma C. (T3a) is then a subtraction — and that triviality
*is* the packet's verdict.

### 2.5 Attempted counterexamples to the main statement (all failed)

1. *Break Lemma C for a Keller pair* — impossible; `det M = rs J = rs ∈ C^*` is
   universal (§2.2).
2. *Find a non-resonant Keller pair with target-dependent `d_F d_G`*, which
   would break the §6 warning's scope (`V-S11-indep-C.py`): on the fresh pair,
   on `(x+y^2, y+(x+y^2)^2)` and on the shear, for `(r,s) = (2,3),(1,1),(3,7)`
   and `t = (0,0),(1/3,2),(5,-1)`, `(d_F,d_G)` was constant in `t` in all 27
   runs. No counterexample (but see §3.3 — the packet's *reason* is still wrong).
3. *Find `N != mu - E_0`* — not testable: no Keller pair with `mu > 1` exists
   (that is JC2). Theorem 1 is proved, not tested, and its proof is correct.

## 3. Scope repairs required

**3.1 Headline item 1 is contradicted by the packet's own output.** It says the
identities "fail on every non-Keller control". `P-S11-B0-bezout-identities.out`
line 127 prints, for `F_2 = (x, xy^2+y)`, `ideal (A,B) == (P,Q)?  True`:
identity (1) *holds* there. The packet says so correctly in §3.2 and §11, but
the headline and §10 contradict it. Repair: "identity (4) and the
eigen-equations fail on every non-Keller control; identity (1) fails on
`(x,y^2)` and on `P=H^3,Q=H^5` but survives on `F_2`, where both ideals are the
maximal ideal at the origin."

**3.2 §5's "equation (5) *cannot* become such a constraint" overreaches.** What
is proved is the identity `I_inf(F^t,G^t) = d_F d_G - ab + I_inf(P-a0,Q-b0)`,
hence no constraint *by itself*, and anything obtained through it is a bound on
`E_0(t)`. It does not show the eigenfield route cannot be the *easier place* to
get that bound: `F^t=0, G^t=0` are different curves from `P=a0, Q=b0` (degrees
`7,6` versus `6,2` on my fresh pair) with different Puiseux branches at
infinity. Equivalence of conclusions is not equality of difficulty. Repair:
"equation (5) is an identity, so it can only ever deliver a statement about
`E_0(t)`; it is not itself a constraint, and anything it yields must be
recognized as an escape bound, not as new information."

**3.3 Lemma E(ii) is literally false as worded, correct as used.** "the two
curves meet the line at infinity only at the zeros of `h`": each curve also
meets it at the zeros of `h_x` (resp. `h_y`), which need not be zeros of `h`
(for `h = x^2+xy+y^2`, `h_x = 2x+y` vanishes at `[1:-2:0]`). True and actually
used: their **common** infinity points are the zeros of `h`, by Euler's relation
`d h = x h_x + y h_y`. Repair: "the two curves meet **each other** on the line
at infinity only at ...". Related: Lemma E(i)'s conclusion is correct, but §6's
"must exclude resonance or recompute degrees per target" silently assumes that
off resonance the degrees are target-independent. Off resonance only
`max(d_F,d_G) = a+b-1` is forced; the other can drop without resonance when
`h_x = 0` or `h_y = 0`. My fresh pair is exactly that (`h = x`, `h_y = 0`,
`d_G = 6 < a+b-1 = 7`, `rb != sa`). No target-dependence appeared in 27 exact
runs, but no proof is given. Mark that half-sentence CONJECTURE.

Everything else stands, including the two load-bearing statements:
`E_0(t) = I_inf(t) - I_inf(generic)` with target-independent raw degrees, and
the observation that the route's target (`N(0,0)=1` for every Keller pair) is
equivalent to JC2 by Ax / Bialynicki-Birula–Rosenlicht, so it fails framework
filter 4(a).

## 4. Novelty note

- **Lemma A** is mathematically trivial (`X = F^*(r u ∂_u + s v ∂_v)`), not new
  mathematics. It is a correct *editorial* correction: B0/16–B0/23 read as if
  "polynomial Keller eigenpair" were a hypothesis, and it is not.
- **Corollary D'** is packet 22's own (4) read at the equilibria; its value is
  showing that packet 22 §4 proposes to refute packet 22 §1. Real but small, and
  the packet correctly does not call packets 22–23 erroneous.
- **Theorem 1 is not new**: REFUTED as novelty by `docs/proof.md:59,69` and
  `docs/normalization-boundary-budget.md:9,102` (§1).
- **(T2a)** — the packet itself marks it classical and declines the claim;
  correct posture. Its pointer is accurate: `docs/literature-statements.yaml`
  648–657 is `ML21-POLYTOPE` (Makar-Limanov 2021), `our_notation` = "The
  geometric degree is Chau's deg_geo = mu", with caveat "Abstract only", so the
  comparison stays unverified at theorem level, as the packet says.
- **Ledger consistency**: the three quotations are real but live in
  `docs/proof-graph.yaml`, not `docs/route-ledger.md`: `:1174` ("A bare Bezout
  relation ... is not terminal"), `:8966` ("any use of infinity must produce a
  new relation rather than repeat the known pole correction"), `:2556` (the R25
  retirement). Nothing in `blocked_inferences` names this route; `:8966` is
  exactly the control this packet instantiates one level up — a point in its
  favour.

**Bottom line.** Correct mathematics, correctly self-limited ("no progress
towards JC2"), fully replicated. Real deliverables: exact verification of packet
20/22's identities, Corollary D' (delete one branch of the B0 plan), and the
recommendation to work with `I_inf(P-a0,Q-b0)` rather than with the eigenfield
pair. The Theorem 1 novelty claim must be withdrawn, the headline must stop
saying the identities fail on *every* non-Keller control, and "cannot become
such a constraint" must weaken to "is not itself a constraint".
