# Literature comparison: critical-point-free plane polynomials and the Jacobian conjecture

10 September 2026. LITERATURE AUDIT ONLY. No new mathematics is claimed here and
no JC2 claim is made. This file compares what
`research/counterexample-target-20260910/critical-point-filter.md` and
`interior-collapse.md` propose against published sources. It follows
`docs/external-source-and-copyright-policy.md`: theorem statements and ideas are
cited and paraphrased, no proof prose or code is copied, and every quotation is
short, marked, and attributed.

All exact checks reported here are reproducible with
`check_witnesses.py` in this directory (`python3 check_witnesses.py`, SymPy
1.14.0). They are bounded identity/ideal computations, not proofs of anything
about JC2.

Access labels used below: **FULL TEXT** (the actual pages were rendered and
read in this session), **PARTIAL** (some pages of the actual paper read),
**ABSTRACT ONLY**, **NOT ACCESSED** (cited from a secondary source only).

---

## 0. What the repository documents actually claim

`critical-point-filter.md`:

1. Section 1 — for a Keller pair `P_x Q_y - P_y Q_x = c != 0`, `grad P` is
   nowhere zero, so a `P` with a complex critical point has no Keller partner
   of any degree. The file itself calls this "Classical and elementary".
2. Section 2 — Theorem: for `a>=1`, `p>=2`, `F in C[y]` with `deg F=d>=2`,
   `P=(y+x^a F(y))^p+x` has a complex critical point.
3. Section 4 — PROPOSED PRODUCER: impose nowhere-vanishing `grad P` on the
   two-line normal form and see what it forces on the *interior* coefficients,
   which the Newton polygon and leading rows leave free.

`interior-collapse.md`: executes Section 4 for two small sectors; Section 5
corrects Section 2 of that file (7 interior parameters collapse to a
2-parameter plus a 4-parameter family, not to 2 parameters), and leaves sector
`(alpha,beta,p)=(1,2,3)` open.

---

## 1. Polynomials in C[x,y] with nowhere-vanishing gradient

### 1.1 The basic dichotomy

**Lê Dũng Tráng and C. Weber, "A geometrical approach to the Jacobian
conjecture for n=2", Kodai Math. J. 17 (1994) 374-381**,
DOI 10.2996/kmj/1138040028,
https://projecteuclid.org/journals/kodai-mathematical-journal/volume-17/issue-3/A-geometrical-approach-to-the-Jacobian-conjecture-for-n2/10.2996/kmj/1138040028.pdf
— **FULL TEXT** (all 8 printed pages rendered and read).

Used here:

- Unnumbered *Proposition*, printed p. 374: if `f: C^2 -> C` is a locally
  trivial fibration over `C`, there is an algebraic automorphism `sigma` of the
  plane with `f o sigma = X`. Derived there from the Abhyankar-Moh embedding
  theorem, which is quoted on p. 375.
- Thom's theorem, p. 374: there is a minimal finite `A(f)` with `f` a locally
  trivial fibration over `C \ A(f)`; `A(f) = D(f) ∪ I(f)`, `D(f)` the critical
  values and `I(f)` the atypical values "at infinity".
- Theorem of **Hà Huy Vui and Lê Dũng Tráng**, quoted on p. 376:
  `I(f) = { lambda : mu(C_lambda, x_i) != mu_i for some i }`, where the `x_i`
  are the points at infinity of the projective closures `C_lambda` of the
  fibres and `mu_i` is the generic local Milnor number there. Original:
  Hà Huy Vui and Lê Dũng Tráng, *Sur la topologie des polynômes complexes*,
  Acta Math. Vietnam. 9 (1984) 21-32 — **NOT ACCESSED** (read only as quoted by
  Lê-Weber and by Durfee, below).
- Printed p. 375, standing hypothesis of the whole paper: if the set of
  critical values is non-empty the JC2 reformulation is trivially true,
  "Therefore we shall assume that the polynomial `f` has no critical point."
- Printed p. 377, "Results": "Consider a polynomial function `f` of degree `d`
  defined on `C^2`. We assume that `f` has no critical point."
- Printed p. 378, unnumbered *Proposition*: if `f` has no critical point and is
  not a locally trivial fibration, and all connected components of `A - A_inf`
  have one vertex, there is at least one dicritical component `D` on which
  `phi` has a critical point.
- Printed p. 379, in the proof of that Proposition: if `f` has no critical point
  and `phi` is a locally trivial fibration then the Euler characteristic of the
  general fibre of `phi` equals `1 + l`, `l` the number of dicritical
  components; `l = 1` then forces degree one by a result of T.T. Moh.
- Printed p. 379, *Main Theorem*, and p. 380 *Corollary*: sufficient conditions
  for a critical-point-free `f` **not** to be a "Jacobian polynomial".
- Printed p. 380, on the example `f = X - X^2 Y`: "The same argument works to
  show that many polynomials with no critical points cannot be Jacobian
  polynomials."

Consequence relevant to the repository: the class `{ f : grad f nowhere zero }`
splits into exactly two parts — the coordinates (`f o sigma = X`), and the
critical-point-free polynomials with `I(f) != ∅`. This dichotomy, and the
programme of attacking JC2 by classifying the second part, is the explicit
subject of Lê-Weber 1994. `critical-point-filter.md` Section 1 is a special case
of the trivial half of the Lê-Weber setup; Section 4's "first filter" advice is
the standing hypothesis of that paper.

### 1.2 Suzuki's Euler-characteristic formula

**M. Suzuki, "Propriétés topologiques des polynômes de deux variables complexes
et automorphismes algébriques de l'espace C^2", J. Math. Soc. Japan 26 (1974)
241-257** — **NOT ACCESSED** (page range cited as 241-257 by Artal
Bartolo-Cassou-Noguès-Luengo and as 141-157 by Durfee; the discrepancy is in the
sources, not resolved here).

The form actually used in the literature read here:

- **A. Durfee, "Five definitions of critical point at infinity",
  arXiv:alg-geom/9702019**, https://arxiv.org/html/alg-geom/9702019v1 —
  **FULL TEXT (HTML)**. States `rank H_1(f^{-1}(t)) = mu + lambda` for a generic
  fibre, `mu` the sum of Milnor numbers of the critical points in `C^2`,
  `lambda` the sum of the jumps of Milnor number at infinity. It also gives the
  five equivalent conditions M/E/F/R/G for a regular point at infinity, of which
  condition G is the Malgrange-type gradient condition the prompt asked about,
  and cites `f(x,y) = y(xy-1)` as a polynomial with no critical points that is
  nevertheless not a fibration.
- The same formula appears in the shape `-chi = mu + lambda - 1` in the Artal
  Bartolo-Cassou-Noguès-Luengo paper below (printed p. 14), attributed there to
  Suzuki.

Specialised to `mu = 0` (no critical points): `lambda = 1 - chi(F_gen) =
2g + n - 1`, `g` the genus and `n` the number of branches at infinity of the
generic fibre. So `mu=0` forces `lambda >= 1` unless `g=0, n=1`, i.e. unless the
generic fibre is a line and `f` is a coordinate. This is the quantitative form
of the Lê-Weber dichotomy.

### 1.3 The rational case is closed; the general case is not

**W. D. Neumann and P. Norbury, "Nontrivial rational polynomials in two
variables have reducible fibres", Bull. Austral. Math. Soc. 58 (1998) 501-503,
arXiv:math/9805093** — **FULL TEXT (HTML)**.

- Theorem 1: if `f: C^2 -> C` is a rational polynomial (general fibres rational)
  with irreducible fibres and is not a coordinate, then `f` has no Jacobian
  partner.
- Theorem 2: there is no such `f` — a rational polynomial with irreducible
  fibres is a coordinate. They credit this to Miyanishi-Sugie (1980) and
  describe Theorem 1 as consequently trivial.

So for the *rational* generic-fibre case the classification is complete and the
JC-relevant conclusion is known. This is why the interesting critical-point-free
polynomials all have generic fibre of positive genus, or reducible fibres.

### 1.4 Nontrivial critical-point-free polynomials exist, in infinite families

**E. Artal Bartolo, P. Cassou-Noguès, I. Luengo Velasco, "Exemples de polynômes
dont toutes les fibres sont lisses et irréductibles", Cours de l'institut
Fourier S24 (1993) 11-23**, http://www.numdam.org/item/CIF_1993__S24__11_0/ —
**FULL TEXT** (all 13 printed pages rendered and read). Companion paper:
**E. Artal Bartolo, P. Cassou-Noguès, I. Luengo Velasco, "On polynomials whose
fibres are irreducible with no critical points", Math. Ann. 299 (1994) 477-490**,
DOI 10.1007/BF01459795 — **NOT ACCESSED** (bibliographic record only; the 1993
Fourier text is described by its own authors as the exposition of the method of
that paper).

What the 1993 text establishes, read directly:

- Introduction, printed p. 11: the existence of polynomials with all fibres
  smooth, irreducible and not isomorphic to `C` contradicts the conjecture that
  a smooth morphism `A^2 -> A` with irreducible fibres is a linear projection up
  to an automorphism. They attribute that conjecture to
  **A. Vistoli, "The number of reducible hypersurfaces in a pencil", Invent.
  Math. 112 (1993) 247-262** — **NOT ACCESSED**.
- Same page: the weak Jacobian conjecture (Keller pair with all fibres of `p`
  irreducible implies invertibility) is recalled, with **S. Kaliman, "On the
  Jacobian conjecture", Proc. Amer. Math. Soc. 117 (1993) 45-51** cited for weak
  JC implying JC — **NOT ACCESSED** (statement confirmed from two independent
  secondary sources, see 1.5).
- Same page: an example was already in an unpublished 1985 manuscript of
  **J. Briançon**, answering a question of **Oka** (see Section 2 below).
  Briançon's polynomial is printed there,
  `h = x^2(1+xy)^4 + 3x(1+xy)^3 + (3 - 8x/3)(1+xy)^2 - 4(1+xy) + y`,
  degree 10, with top homogeneous part `x^4 y^6` (printed p. 12).
- Printed p. 14: for that example, `chi = -3`, generic fibre of genus 1, and
  `mu = 0` — i.e. **no critical points at all**.
- Printed p. 16, part b): a family in degree `6n+4` for every `n`, built from
  Zaidenberg's polynomials, with `chi = -2n-1`, `g = n`, `lambda + mu = 2n+2`,
  and parameter choices making `mu = 0`.
- Printed p. 21: a further example in degree 16 with two special fibres and no
  dead branch.
- Printed p. 22, closing remark: these examples suggest it is certainly not easy
  to describe the set of polynomials with the properties of the introduction
  (all fibres smooth and irreducible). Their examples also answer a question of
  Suzuki in the negative.

**This is the direct answer to Question 1's "classification".** There is no
classification. There are infinitely many critical-point-free polynomials with
all fibres smooth and irreducible, in unbounded degree, the authors say the set
is hard to describe, and the natural conjecture that would have classified them
(Vistoli's, printed as conjecture (1) in the 1993 text) is refuted by them.

### 1.5 Weak Jacobian conjecture and a 2024 claim that should not be relied on

**Yan Tian and Chaochao Sun, "A note on Kaliman's weak Jacobian Conjecture",
AIMS Mathematics 9(11) (2024) 30406-30412, DOI 10.3934/math.20241467** —
**PARTIAL** (pp. 30406-30409 rendered and read).

- Their Conjecture 1.2 restates Kaliman's weak JC exactly as in 1.4.
- Their Theorem 1.3 (= their Thm 2.8): if `det J(F) ∈ C^*` and there exist
  infinitely many `c ∈ C` with `F_1(x,y) - c` irreducible, then `F` is
  invertible.

**Flag.** Taken at face value Theorem 1.3 proves JC2 outright, by the following
two-line classical argument, which is not in their paper: a Keller component
cannot be composite, because `f = h(g)` with `deg h >= 2` gives
`grad f = h'(g) grad g`, which vanishes on the non-empty curve `g = ` (a root of
`h'`); and by Bertini/Stein a non-composite `f ∈ C[x,y]` has `f - c` reducible
for at most `deg f - 1` values of `c`. Hence every Keller component satisfies
the hypothesis of their Theorem 1.3 automatically. Since JC2 is open (see the
July 2026 exposition by T. Tao already recorded in `notes/literature.md`), their
Theorem 1.3 is almost certainly wrong. It is recorded here as literature, not as
a usable input. Bertini/Stein reference: **Y. Stein, "The total reducibility
order of a polynomial in two variables", Israel J. Math. 68 (1989) 109-122**,
`#sigma(f) <= deg f - 1` for non-composite `f` — **NOT ACCESSED**, statement
taken from the survey material at
https://arxiv.org/html/math/0701919v1 (Bodin-Dèbes-Najib circle of results,
**ABSTRACT/SURVEY LEVEL ONLY**).

### 1.6 Newton polygon and support: what is actually known

- **A. Némethi and A. Zaharia, "On the bifurcation set of a polynomial function
  and Newton boundary", Publ. RIMS Kyoto Univ. 26 (1990) 681-689** —
  **PARTIAL** (printed pp. 681-684 rendered and read).
  Theorem 1: `B_f ⊆ Sigma_f ∪ S_f` for any polynomial map `C^n -> C`, with
  `S_f` defined from the Milnor set `M(f) = { z : grad f(z) = lambda z `for some
  `lambda ∈ C }`. Theorem 2: if `f` is not convenient, Newton nondegenerate and
  `f(0)=0`, then `B_f ⊆ Sigma_f ∪ {0} ∪ ∪_{Delta ∈ B} Sigma_Delta`, `B` the set
  of *bad faces* (defined on printed p. 682). In the convenient case
  `B_f = Sigma_f`, credited there to Kouchnirenko and Broughton.
  Crucially, their definition of nondegeneracy on a face `Delta` (printed
  p. 682) is that the face-truncated gradient system has **no solutions in
  `(C^*)^n`** — i.e. Newton nondegeneracy is precisely a face-by-face
  critical-point condition.
- Consequently, for a *convenient Newton-nondegenerate* plane polynomial the
  total Milnor number is computed from the Newton polygon (Kouchnirenko's
  Newton number; **A. G. Kouchnirenko, "Polyèdres de Newton et nombres de
  Milnor", Invent. Math. 32 (1976) 1-31** — **NOT ACCESSED**), so in that
  restricted class "no critical points" *is* a Newton-polygon condition. See
  also **E. Artal Bartolo, I. Luengo, A. Melle-Hernández, "Milnor number at
  infinity, topology and Newton boundary of a polynomial function", Math. Z. 233
  (2000) 679-696**, DOI 10.1007/s002090050493 — **ABSTRACT ONLY**: the Euler
  characteristic of the generic fibre is computed from the Newton number, with
  application to polynomials with finitely many critical points.
- General support-level tool: **D. N. Bernstein, "The number of roots of a
  system of equations", Funct. Anal. Appl. 9 (1975) 183-185** — **NOT
  ACCESSED**. Contrapositive of the BKK theorem: if `P_x = P_y = 0` has no
  solution in `(C^*)^2` while the mixed volume of the Newton polygons of
  `P_x, P_y` is positive, then some face system has a common root in the torus.
  That is a genuine, classical, support-level consequence of a nowhere-vanishing
  gradient. It is not specific to the Jacobian conjecture and it constrains
  faces, not the interior.

But every one of these Newton-polygon criteria assumes nondegeneracy in some
form, and Section 2.6 below shows that the gradient condition *forces* the
failure of that hypothesis: a convenient critical-point-free non-coordinate must
be Newton-degenerate on some outer face. So the Newton-polygon machinery is
exactly inapplicable on the class of interest. No source read here classifies
*all* critical-point-free plane polynomials by Newton polygon or support, and
the authors of the only paper that builds them systematically say the set is
hard to describe.

---

## 2. Has "grad P nowhere zero" already been used as a support / Newton-polygon
## constraint on a hypothetical JC2 counterexample?

### 2.1 Yes. Oka 1983 states exactly this, and asks exactly the repository's question

**M. Oka, "On the boundary obstructions to the Jacobian problem", Kodai Math. J.
6 (1983) 419-433**, DOI 10.2996/kmj/1138036806 — **FULL TEXT** (all 15 printed
pages retrieved; §§1-3 and §§5-6 read in detail).

This is the decisive source for Question 2.

- §1, printed p. 419, statement of programme: the paper studies necessary
  conditions ("boundary obstruction") on the boundary of the Newton polygon
  `N(g)` for the existence of `f` with `J(f,g)=1`, and immediately warns:
  "Unfortunately there exist polynomials which have no obstructions on the
  boundary." (short quotation, printed p. 419.)
- §3, printed p. 423, Definition (3.1): Newton polygon `N(f)`, faces `Delta`,
  weights `(a,b)`, and `Gamma_inf(f)` the union of positive-weight faces.
- §6, printed p. 430, **Lemma (6.1)**: for a Jacobian pair `(f,g)` the polygons
  `N(f)` and `N(g)` are *similar*.
- §6, printed p. 430, **Corollary (6.2)**: `N(f)` and `N(g)` contain the points
  `(1,0)` and `(0,1)`; otherwise `J(f,g)` cannot be 1. **This is a support
  constraint on a Jacobian pair.**
- §6, printed p. 431, **Theorem (Boundary obstructions)** — printed as
  "(6.5)" on p. 431 although §1 calls it "(6.3)"; the numbering is inconsistent
  in the original and this is flagged, not silently corrected. For any simplex
  `Delta` of `∂N(g)` not colinear with the origin there is a weighted
  homogeneous rational `phi` with `J(phi,g)=1`; with `(a_i,b_i)` the weights of
  the two particular faces `Delta_1, Delta_2` having `Q=(p,q)` as right ends:
  (i) there is a positive integer `s` with `(1+s|a_1|)p = (1+s|b_1|)q`;
  (ii) `a_2 > 0 > b_2` and `a_2 + b_2 <= 0`.
- §6, printed p. 431, **Remark (6.4)**, which is the exact statement of the
  repository's Section 1 filter, in 1983:

  > "Let `(f,g)` be a pair of polynomials which satisfy the Jacobian condition
  > (1.1). Then `f` and `g` do not have any critical points in `K^2` as
  > functions from `K^2` to `K`."

  (short quotation, printed p. 431.) Oka then adds that the converse fails and
  gives two explicit critical-point-free families:
  `g_1 = X + sum_{i=1..k} c_i (X^a Y^b)^i` with `c_k != 0`, `a>1`, `b>0`, and
  `g_2 = X + c_2 X^2 + ... + c_m X^m + a X^n Y` with `n > m`, `a != 0`. He
  excludes each **by a support argument**: `N(g_1)` does not contain `(0,1)`,
  so by Corollary (6.2) no partner `f` exists.
- §6, printed p. 432, **Remark (6.6)** and **Example (6.6.1)**: there exist
  polynomials with no boundary obstruction at all; his example
  `g = Y^n(X^2Y+1)^{2n} + X^{2n}(XY+1)^{4n} - X^{6n}Y^{4n}` has no boundary
  obstruction and is excluded only because it "has many critical points".
- §6, printed p. 432, the paper's **closing Question**: is there a polynomial
  `g` with (i) `g_m = X^p Y^q`, `m = deg g`, `p+q=m`, `p,q>0`; (ii) no
  obstruction on the boundary; and (iii) **no critical point**?

Compare with `critical-point-filter.md` Section 4, "PROPOSED PRODUCER": impose
nowhere-vanishing `grad P` on the two-line normal form (whose top form is
`(x^alpha y^beta)^p`, i.e. exactly `X^p Y^q` with `p,q>0`) and see what it forces
on the interior coefficients that the boundary theory leaves free. That is Oka's
1983 closing question, in the same words up to notation, together with Oka's own
1983 diagnosis that the boundary leaves the interior free.

### 2.2 And the question was answered, negatively for the filter, in 1985/1993

By the Artal Bartolo-Cassou-Noguès-Luengo 1993 text (Section 1.4 above, printed
p. 11), Briançon's 1985 unpublished manuscript answers **Oka's question in the
affirmative**: there is a polynomial with no boundary obstruction in Oka's sense
and no critical points. The ACL examples also satisfy Oka's conditions. The
Briançon polynomial has top homogeneous part `x^4 y^6` (printed p. 12), i.e.
`(x^2 y^3)^2` — in the repository's normal-form notation
`(alpha, beta, p) = (2, 3, 2)`, an unbalanced primitive two-line top form of
exactly the retained shape.

**Consequence for `interior-collapse.md`.** The nowhere-vanishing-gradient
condition alone cannot empty a sector on top-form data plus the gradient
condition, because a polynomial with top form `(x^2y^3)^2` and nowhere-vanishing
gradient is exhibited in the literature. Section 2.3 below strengthens this: the
same polynomial satisfies **every** support condition of `interior-collapse.md`
Section 1 for that sector, not merely the top form. Any exclusion must therefore
use the degree constraints, or `Q`, or something not yet in that normal form.
This does not refute the repository's programme, but it means the programme has
a published obstruction to overcome, and it confirms that Section 2 of
`interior-collapse.md` — collapse in one small sector — is not evidence that the
method scales, which that file already says.

### 2.3 EXACT CHECK done here: Briançon's example satisfies the repository's
### full normal form for sector (alpha,beta,p)=(2,3,2)

The polynomial printed on p. 11 of Artal Bartolo-Cassou-Noguès-Luengo (1993) is

    h(x,y) = x^2(1+xy)^4 + 3x(1+xy)^3 + (3 - (8/3)x)(1+xy)^2 - 4(1+xy) + y.

It was expanded here with SymPy and, **after interchanging x and y**, it was
checked against every support condition listed in `interior-collapse.md`
Section 1 for `(alpha,beta,p) = (2,3,2)`. All checks pass:

| condition of `interior-collapse.md` Section 1 | value | passes |
|---|---|---|
| support inside rectangle `[0,alpha p] x [0,beta p] = [0,4] x [0,6]` | 13 monomials, all inside | yes |
| corner coefficient of `x^4 y^6` equal to 1 | `1` | yes |
| pure top row `[y^{beta p}]P = x^{alpha p}` | `[y^6]P = x^4` | yes |
| pure right column `[x^{alpha p}]P = y^{beta p}` | `[x^4]P = y^6` | yes |
| signed strip `j - i <= (beta-alpha)p = 2` | `max(j-i) = 2` | yes |
| top form `(x^alpha y^beta)^p` | `x^4 y^6 = (x^2 y^3)^2` | yes |
| **grad P nowhere zero on C^2** | see below | **yes** |

Nowhere-vanishing gradient was verified three independent ways:
`Res_y(P_x,P_y) = 36 x^22` and `Res_x(P_x,P_y) = 6 y^17`, so any common zero
must be `(0,0)`, where `P_x(0,0)=1` and `P_y(0,0)=1/3`; and directly, the lex
Gröbner basis of `(P_x, P_y)` in `Q[x,y]` is `{1}`, i.e. the ideal is the unit
ideal, so there is no critical point anywhere in `C^2`.

Note also `deg P = 10`, so it is of course not a Keller component (Moh, and
Section 4 below).

**Two further witnesses, from the same source, one in a different sector.** The
same checks were run on two more polynomials printed in that paper, with the
same conclusion:

1. Printed p. 16, part a) "En degré 10": with `s = xy+1`, `p = xs+1`,
   `u = s^2+y`, the member `f = p^2 u - (7/9) p s + (1/9) s` of their family
   `p^2 u + a p s + b s` at the parameter values `a=-7/9, b=1/9` that they
   select. Degree 10, top form `x^6 y^4 = (x^3 y^2)^2`; after the `x <-> y`
   swap: rectangle `[0,4] x [0,6]`, unit corner, `[y^6]P = x^4`,
   `[x^4]P = y^6`, `max(j-i) = 2 = (beta-alpha)p`, and `(P_x,P_y)` is the unit
   ideal. Same sector `(2,3,2)`, `alpha p = 4`.
2. Printed p. 21, the degree-16 example with no dead branch: `s = x^2 y + 1`,
   `p = x^2 s + 1`, `u = s^2 + y`, `f = p^2 u - 7 u x^2/9 + s/9`. Degree 16, top
   form `x^12 y^4 = (x^3 y)^4`; after the swap: `(alpha,beta,p) = (1,3,4)`,
   rectangle `[0,4] x [0,12]`, unit corner, `[y^12]P = x^4`, `[x^4]P = y^12`,
   `max(j-i) = 8 = (beta-alpha)p`, and `(P_x,P_y)` is again the unit ideal.
   **Different sector, and `p = 4` rather than `2`.**

So the phenomenon is not an accident of one polynomial: the ACL construction
generically lands inside the repository's `P`-side normal form.

**The honest limit of this evidence.** Both sectors realised here, `(2,3,2)` and
`(1,3,4)`, have `p in {2,4}`, and `p=2` is prime while `p=4` is excluded
outright by the Moskowicz intake recorded in
`research/scalar-tail-descent-20260910/arithmetic-intake.md` (`p,q not in
{1,4} ∪ primes`). So neither witness lies in an arithmetically admissible Keller
sector, and none of this shows the repository's constraint system is solvable in
an admissible sector. What it does show is that "impose `grad P != 0` on the
normal form and watch the interior collapse" is not a mechanism that works on
its own as `alpha p` grows: at `alpha p = 4` it fails in two distinct sectors,
with explicit published solutions.

**What this does and does not say.** It does **not** exclude anything, and it is
not a counterexample to anything the repository has proved. What it does say is
that the exact set of conditions on `P` alone that `interior-collapse.md`
imposes — rectangle support, unit corner, both pure extreme rows, signed strip,
plus nowhere-vanishing gradient — is **non-empty for sector `(2,3,2)`**, with an
explicit witness from the literature. Since `alpha p = 4` there, this is a
larger `alpha p` than either sector treated in `interior-collapse.md` (`alpha p`
of 2 and 3). It is therefore direct evidence for the pessimistic side of the
question that file's Section 3 calls decisive — "whether the constraint stays as
strong when `alpha p` grows" — and it does so without settling that file's own
open sector `(1,2,3)`, which has different `(alpha,beta)`.

The polynomial is a published mathematical object and is cited, not copied as
exposition; the verification above was written here and is not adapted from the
source, which verifies `mu = 0` by a different route (Eisenbud-Neumann splice
diagrams at infinity plus Suzuki's formula, printed pp. 12-14).

### 2.4 The modern complex Newton-polygon line does NOT use the gradient

Full-text term scans (via the ar5iv/arXiv HTML renderings, which are readable
where the raw PDFs are not) were run over every accessible paper in the
complex support/Newton-polygon lineage, looking for "critical point",
"singular", "smooth", "gradient", "fiber", "regular value". The result is a
uniform negative: these are Poisson-bracket, weighted-degree, Newton-Puiseux and
approximate-root arguments, and none of them invokes smoothness of fibres or a
nonvanishing gradient.

| source | id | access | relevant content |
|---|---|---|---|
| S. S. Abhyankar, *Lectures on Expansion Techniques in Algebraic Geometry*, TIFR Lect. 57 (1977), Part II ch. 6 | https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr57.pdf | FULL TEXT (OCR) | omega-degree forms, Newton-Puiseux; no occurrence of the search terms |
| S. S. Abhyankar, A. Assi, *Jacobian pairs* | arXiv:math/0209159 | FULL TEXT | beta-invariants, conductor/genus identities, polygon parallelness; no smoothness use |
| **J. Lang, "Newton polygons of Jacobian pairs", J. Pure Appl. Algebra 72 (1991) 39-51** | DOI 10.1016/0022-4049(91)90128-O | NOT ACCESSED | the Newton polygons of a Jacobian pair are *similar* with the origin as centre (credited to Abhyankar); JC2 equivalent to excluding edges of positive slope |
| J. Lang, "Jacobian pairs II", J. Pure Appl. Algebra 74 (1991) 61-71 | DOI 10.1016/0022-4049(91)90049-8 | NOT ACCESSED | continuation |
| J. A. Guccione, J. J. Guccione, C. Valqui, "The two-dimensional Jacobian conjecture and the lower side of the Newton polygon" | arXiv:1605.09430 | FULL TEXT | Thm 1.5, Thm 3.6, Prop 3.12; Prop 3.26 (admissible last lower corner `(a,b)` satisfies `b <= (a-b-1)^2`); Prop 3.29 excludes a family of corners. **Edges and corners only.** No search-term hits |
| J. A. Guccione, J. J. Guccione, C. Valqui, "A system of polynomial equations related to the Jacobian Conjecture" | arXiv:1406.0886 | FULL TEXT | Thm 1.9 iff-criterion, zero-dimensional solution set; no smoothness terms |
| C. Valqui, J. A. Guccione, J. J. Guccione, "A differential equation for polynomials related to the Jacobian Conjecture" | arXiv:1310.8249 | FULL TEXT | `gcd = 16` case as an Abel equation of the second kind; does not constrain interior coefficients |
| J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui, 100 -> 108 | arXiv:2204.14178 | FULL TEXT | Theorem 2.1 (see Section 4); no search-term hits |
| L. Makar-Limanov, "On the Newton polytope of a Jacobian pair", Izv. Math. 85 (2021) | arXiv:2106.06869 | FULL TEXT | Newton polytope of a minimal counterexample, sharper geometric-degree bound, new proof of Abhyankar's two-characteristic-pair case; **zero occurrences** of the search terms |
| L. Makar-Limanov, "On the shape of a counterexample to the two-dimensional Jacobian conjecture", Serdica Math. J. 51 (2025) 299-314 | DOI 10.55630/serdica.2025.51.299-314 | ABSTRACT ONLY | keywords are literally "Newton polygon, leading forms" — boundary data only |
| Hurst, Lee, Li, Nasr, *Magnus' formula revisited, I*, Rocky Mountain J. Math. 53 (2023) 791-806 | arXiv:2201.06613 | FULL TEXT | Thm 1.1 generalized Magnus formula for arbitrary weight `w=(u,v)`; Thm 1.3; Lemma 2.6 support statement. Search terms absent |
| Glidewell, Hurst, Lee, Li, *... II* | arXiv:2205.12792 | FULL TEXT | Conjectures A-E, Def. 2.14 divisibility conditions. Search terms absent |
| Glidewell, Hurst, Lee, Li, *... III*, Contemp. Math. 791, AMS (2024) | not on arXiv | **NOT ACCESSED** | the one gap in the series; an examples paper for the same algebraic conjecture |
| Lee, Li, *... IV* | arXiv:2408.01279 | FULL TEXT | Def. 4.13 inner polynomial `zeta(F) = F - Q^a`; Def. 5.2 innermost polynomial `Z`; Thm 5.8: the NE vertex of `N^0(Z)` lies in an explicit region. Search terms absent (checked repeatedly on two renderings) |
| V. Moskowicz | arXiv:1810.08202 | FULL TEXT (Section 4 above) | gcd divisibility only; no Newton polygon, no smoothness |
| M. Miyanishi, *Lectures on Geometry and Topology of Polynomials - Surrounding the Jacobian Conjecture* | arXiv:1504.07179 | FULL TEXT | phrases Keller as "Jacobian determinant nowhere vanishing", i.e. etale; fibrations, boundary divisors, dual graphs; **no Newton polygon or support discussion at all** |

**Bibliographic correction the repository should absorb.** There is no Heitmann
paper titled "Newton polygons of Jacobian pairs". The two JPAA articles with
that content are by **Jeffrey Lang** (1991), verified via Crossref/OpenAlex:
`10.1016/0022-4049(91)90128-O` and `10.1016/0022-4049(91)90049-8`. Heitmann's
JPAA paper is the 1990 gcd one, `10.1016/0022-4049(90)90005-3`.

Also NOT ACCESSED, with secondary statements only: Appelgate and Onishi,
J. Pure Appl. Algebra 37 (1985) 215-227, DOI 10.1016/0022-4049(85)90099-4 (JC2
holds if one degree has at most two prime factors — no abstract exists in any
index queried); Nakai and Baba, Osaka J. Math. 14 (1977) 403-409 (secondary
accounts of the exact statement **conflict** — "prime or 4" versus "gcd <= 2" —
so it should not be quoted from memory).

### 2.5 Where the gradient condition IS used, and the real case, which is prior
### art of exactly the anticipated kind

**Complex side: the fact is stated and used, but always topologically.**

- **A. Rodríguez Díaz, "On the origin of the Jacobian conjecture", arXiv:2512.23614,
  C. R. Math. 364 (2026) 363-370** — **FULL TEXT**. Section 1 states outright
  that the curve `p(x,y)-c=0` is smooth because of the Jacobian condition, and
  uses it only for a local analytic parametrization. No Newton polygon anywhere.
  (This paper also argues that L. Kraus stated the plane conjecture in 1884.)
- **Nguyen Van Chau** works systematically under the standing hypothesis
  "nonsingular primitive polynomial". *A note on the plane Jacobian conjecture*,
  arXiv:1005.3866 — **FULL TEXT**: Theorem 2, a polynomial with irreducible
  rational fibres is a coordinate; Theorem 3, with irreducible fibres all of the
  same genus, a coordinate — hence no counterexample has all fibres of `P`
  irreducible of equal genus. Lemma 2 uses Suzuki's formula. Section 3 does use
  Newton polygons, but **of the branch at infinity**, not of a counterexample's
  global support. Related: arXiv:math/0408048, arXiv:0804.3172,
  arXiv:math/0305088 (the Jacobian condition used algebraically on
  Newton-Puiseux parametrizations).
- **Neumann-Norbury** (Section 1.3) and **Kaliman**, Proc. AMS 117 (1993) 45-51
  (**NOT ACCESSED**, secondary): both are *irreducibility* reductions, not
  smoothness ones.
- **Algebraic shadow.** **P. Jędrzejewicz, "A characterization of Keller maps",
  arXiv:1109.2113, J. Pure Appl. Algebra 217 (2013) 165-171** — **FULL TEXT**.
  Theorem 5.1: `phi` satisfies the Jacobian condition **iff** it maps every
  irreducible polynomial to a square-free one; Theorem 5.3: JC holds iff every
  such `phi` maps irreducibles to irreducibles. Applied to `w = z - c` this says
  `P - c` is square-free for every `c`, i.e. all fibres **reduced** — strictly
  weaker than "all fibres smooth". No critical points, gradients or Newton
  polygons appear. See also Jędrzejewicz and Zieliński, arXiv:1611.07439,
  Eur. J. Math. 3 (2017) 199-207 — **FULL TEXT**, same negative.

**Real side: this is the state of the art, and it is prior art of the kind the
repository proposes.** In `R^2` the object is called a *polynomial submersion*
and the whole modern real-JC2 programme classifies polynomial submersions by
Newton polygon.

- **J. Gwoździewicz, "Real Jacobian mates", arXiv:1505.04967, Ann. Polon. Math.
  117 (2016)** — **FULL TEXT**. Theorem 1 (the "glacial tongue" criterion);
  Theorem 2 relates it to a right outer edge of `NP(p)` with endpoint `(0,1)`
  and positive inclination; **Corollary 1**: if the Newton polygon of
  `p ∈ R[x,y]` has a right outer edge beginning at `(0,1)`, of positive
  inclination, whose only lattice points are its endpoints, then `p` has no real
  Jacobian mate. That is exactly a **Newton-polygon support condition implying
  no Keller partner**.
- **F. Braun, F. Fernandes, J. Gwoździewicz, B. Oréfice-Okamoto, "A sharp degree
  bound in the real Jacobian conjecture", arXiv:2605.12302v2 (2026)** —
  **FULL TEXT** (Section 6 truncated). Theorem 2.7 (Sękalski):
  `deg_inf grad p = 1 + int N dchi`. **Corollary 2.8: if `p` is a polynomial
  submersion then `int N dchi = -1`** — precisely "nowhere-vanishing gradient
  gives a numerical constraint". Lemma 2.4 converts that into support
  combinatorics via `N_S <= #(S ∩ Z^2) - 1` and parity conditions on outer edges
  `S`. Theorem 5.1 and Corollary 5.2: `deg p < 7` implies `F` is a global
  diffeomorphism; sharp, with an explicit degree-7 example. Pinchuk's
  counterexample has `deg p = 10`.
- Further real work in the same vein: Gwoździewicz arXiv:2003.06193 (exhaustive
  enumeration of Newton polygon shapes for `deg f <= 5`, `deg g <= 6`);
  Kowalczyk arXiv:2608.12294 (degree-7 leading forms); Braun and
  Oréfice-Okamoto arXiv:1406.7683, JMAA 443 (2016) 688-706 (classification of
  degree-4 submersions with a disconnected level set); Tian and Cen
  arXiv:2304.00508. **S. Pinchuk, Math. Z. 217 (1994) 1-4** — **NOT ACCESSED**;
  its expositors (Campbell, arXiv:math/9812032 and arXiv:1202.2949, both
  **FULL TEXT**) use asymptotic varieties and function fields, and **no** Newton
  polygon.

**Crucial qualification, true of the whole real programme.** The constraints run
on **outer edges and their lattice-point counts**, plus edge *degeneracy*. They
do **not** constrain the values of interior coefficients. So the repository's
distinctive target — the interior coefficients themselves — is not what the real
programme constrains either.

### 2.6 The consequence that is available, and EXACT CHECKS of it

Two published theorems compose into a support-level consequence of the gradient
condition that I did not find stated anywhere in this form. It is recorded here
as an immediate consequence of prior art, not as a new result.

**Observation.** Let `P ∈ C[x,y]` have nowhere-vanishing gradient, and suppose
`P - P(0,0)` is *convenient* (its support meets each coordinate axis away from
the origin). If `P` is Newton-nondegenerate in the sense of Némethi-Zaharia
(printed p. 682: every compact face of the Newton boundary away from the origin
has face-truncated gradient with no zero in `(C^*)^2`), then `B_P = Sigma_P`
(convenient case, Némethi-Zaharia printed p. 682, credited there to Kouchnirenko
and Broughton) `= empty`, so `P` is a locally trivial fibration over `C`, so by
the Lê-Weber Proposition (printed p. 374, via Abhyankar-Moh) `P` is a
coordinate. **Contrapositive: a convenient critical-point-free non-coordinate
must be Newton-degenerate on some outer face.**

And Keller components are convenient: by **Oka Corollary (6.2)** (printed
p. 430) `N(P)` contains `(1,0)` and `(0,1)`.

**Exact check (run here).** All three witnesses of Section 2.3 are convenient
and every outer face polynomial is a monomial times a perfect power, hence
degenerate, exactly as the Observation requires:

| polynomial | outer faces of `conv({0} ∪ supp)` | face polynomial | degenerate |
|---|---|---|---|
| Briançon, deg 10 | `(1,0)->(4,6)` | `x (x y^2 + 1)^3` | yes |
| | `(4,6)->(0,2)` | `y^2 (x y + 1)^4` | yes |
| ACL deg 10 | `(1,0)->(4,6)` | `x (x y^2 + 1)^3` | yes |
| | `(4,6)->(0,2)` | `y^2 (x y + 1)^4` | yes |
| ACL deg 16 | `(1,0)->(4,12)` | `x (x y^4 + 1)^3` | yes |
| | `(4,12)->(0,4)` | `y^4 (x y^2 + 1)^4` | yes |

(Degeneracy tested by saturating the face gradient ideal with `xy` and checking
that the saturated ideal is not the unit ideal.) By contrast Broughton's
`x - x^2 y` and the repository's own branch-A shape `x^2 y^4 + x` are **not**
convenient, so the Observation does not apply to them, and their outer faces are
indeed nondegenerate.

This locates precisely where the interior coefficients are constrained: not
freely, but along the outer faces of the actual Newton polygon, where the face
polynomial must acquire a repeated factor. In the witnesses that repeated factor
is `1 + xy^k` raised to a power — which is exactly the structure the ACL
construction builds in by hand.

**EXACT CHECK with a sharper consequence for `interior-collapse.md` Section 5.**
Oka's Corollary (6.2) — `(1,0)` and `(0,1)` must lie in `N(P)` — was tested
directly against the corrected classification of sector `(1,2,2)`:

- Branch A, `P = x^2 y^4 + a x + b`: `conv({0} ∪ supp) = conv{(0,0),(1,0),(2,4)}`
  contains `(1,0)` but **not** `(0,1)`.
- Branch B, `P = x^2y^4 + c13 x y^3 + c12 x y^2 + c02 y^2 + c01 y + c00`:
  the hull contains `(0,1)` but **not** `(1,0)`.

So **both branches of `interior-collapse.md` Section 5 are killed outright by a
1983 support corollary**, with no gradient computation at all, and more cheaply
than the elimination that produced them. Briançon's polynomial passes both
tests, consistent with the source's own statement that it satisfies Oka's
conditions.

**Correction to a tempting shortcut.** It is *not* true that nowhere-vanishing
gradient forces `Res_y(P_x,P_y) ∈ C[x]` to be a nonzero constant. For
Briançon's polynomial `Res_y(P_x,P_y) = 36 x^22` and `Res_x(P_x,P_y) = 6 y^17`,
both non-constant, while `(P_x,P_y)` is the unit ideal. The resultant can vanish
at `x_0` because the two leading `y`-coefficients vanish there, with no common
root. The correct statement is only the necessary one: any common zero of
`P_x, P_y` has its `x`-coordinate among the roots of `Res_y`, and its
`y`-coordinate among the roots of `Res_x`.

---

## 3. The specific claim of `critical-point-filter.md` Section 2

Claim under test: for `a>=1`, `p>=2`, `F in C[y]` with `deg F = d >= 2`, the
polynomial `P = (y + x^a F(y))^p + x` has a complex critical point.

### 3.1 The two classical facts that bound the claim from below

- **Composite polynomials always have critical points.** If `f = h(g)` with
  `h in C[t]`, `deg h >= 2`, then `grad f = h'(g) grad g` vanishes on the
  non-empty curve `g = t_0` for any root `t_0` of `h'`. Elementary and old; it
  is the reason a Keller component must be *non-composite* (equivalently
  *closed*, i.e. `C[f]` integrally closed in `C[x,y]`). Standard reference for
  closed/non-composite polynomials: **A. Ploski**, and
  **I. Arzhantsev, A. Petravchuk, "Closed polynomials and saturated subalgebras
  of polynomial algebras", Ukrainian Math. J. 59 (2007)** — **NOT ACCESSED**,
  used here only for terminology.
- The repository's family is **not** composite, because of the `+ x`. So the
  classical fact does not cover it, and the claim is a genuine statement about
  a specific non-composite family.

### 3.2 Nearest prior art: Oka 1983, Remark (6.4)

Oka, Kodai Math. J. 6 (1983) 419-433, printed p. 431 (**FULL TEXT**, read),
treats exactly this shape and reaches the opposite conclusion for his choices:

- `g_1(X,Y) = X + sum_{i=1}^k c_i (X^a Y^b)^i`, `c_k != 0`, `a > 1`, `b > 0`, is
  stated there to have **no** critical point;
- `g_2(X,Y) = X + c_2 X^2 + ... + c_m X^m + a X^n Y`, `n > m`, `a != 0`, is a
  "similar example", also critical-point-free.

Both are "coordinate plus a polynomial in a simpler object", the same structural
shape as `P = H^p + x`. The difference that decides the sign of the conclusion is
the inner object: Oka's inner object is a *monomial* `X^a Y^b`, whose partial
derivatives cannot vanish simultaneously off the coordinate axes; the
repository's inner object `H = y + x^a F(y)` with `deg F >= 2` is not, and the
repository's computation shows the resulting consistency equation `(R)` is
non-constant hence has roots.

I did not find the repository's statement, or a stated generalisation covering
`P = G(H) + x` with `H` of that shape, in any source accessed. What the
literature does have is a *method* that decides such families one at a time:

### 3.3 The method that already decides such families

**E. Artal Bartolo, P. Cassou-Noguès, I. Luengo Velasco (1993, FULL TEXT)**,
printed p. 15, "II. Autres exemples", state their strategy for finding
critical-point-free polynomials explicitly: start from a parametrised family
whose Eisenbud-Neumann splice diagram at infinity for the generic fibre does not
depend on the parameters, so that `lambda + mu` is fixed, then tune the
parameters on the special fibres to maximise `lambda`, and hope to reach
`mu = 0`. Concretely they compute `chi` of the generic fibre from the splice
diagram, use `-chi = mu + lambda - 1` (Suzuki), and read off `mu`.

Applied to any specific family — including `P = (y + x^a F(y))^p + x` — this
machinery answers "does it have critical points?" by computing `mu`. So the
repository's Section 2 is a new *statement about a specific family*, obtained by
elimination rather than by splice diagrams, but it is not a new *kind* of
result, and it is not obviously outside what the 1993/1994 machinery decides.
Its practical value in `critical-point-filter.md` — killing the "arbitrary jets"
template family for every `K` at one stroke — is genuine and is not something I
found stated anywhere.

Approximate roots were checked as a possible source, since the shape
`H^p + (lower)` is what an approximate root looks like:
**J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui, "The Jacobian
Conjecture: Approximate roots and intersection numbers", arXiv:1708.09367v2,
published Pro Mathematica 30 no. 60 (2019) 51-89** — **ABSTRACT ONLY**. It is
about intersection numbers of Jacobian pairs and does not discuss critical
points or nonvanishing gradient. Note also that **v1 of that preprint claimed to
raise the gcd bound from 16 to 25 and that claim was withdrawn in v2**; see
Section 4.

---

## 4. Degree bounds this project relies on

All items in this section were checked against the actual papers where those
could be opened. Access is stated per item, bluntly.

### 4.1 Heitmann, gcd >= 16

**R. C. Heitmann, "On the Jacobian conjecture", J. Pure Appl. Algebra 64 (1990)
35-72**, DOI 10.1016/0022-4049(90)90005-3; erratum/corrigendum
**J. Pure Appl. Algebra 90 (1993) 199-200**, DOI 10.1016/0022-4049(93)90130-L —
**NOT ACCESSED** (ScienceDirect returned HTTP 403 for both; no open copy
exists). Bibliographic data and the existence of the 1993 item confirmed via
Crossref.

- Content as attributed by the citing literature: if `f, g` have unit Jacobian
  but do not generate `C[x,y]`, then `gcd(deg f, deg g) >= 16`. The bound is on
  the gcd of the two **total** degrees, for **any** counterexample; no
  minimality caveat appears in the conclusion.
- Theorem number is **second-hand and inconsistent across secondary sources**:
  Guccione-Guccione-Valqui, arXiv:1310.8249, cite "[Heitmann, Theorem 2.23]" for
  the bound; arXiv:1401.1784v3 cites "[Heitmann, Theorem 2.24]" for the list of
  smallest corners `(12,4)` and `(15,6)`. Both readings are mutually consistent
  but neither was verified against Heitmann's text.
- The 1993 corrigendum is cited by Neumann-Norbury (arXiv:math/9805093) as
  correcting Heitmann's **Theorem 2.5** — a different statement, about rational
  polynomials with irreducible fibres — which Neumann-Norbury then show is
  vacuous. No source ties the corrigendum to the gcd bound.

**Verdict on repository usage.** `notes/literature.md` records the gcd bound
correctly and attributes it correctly. **SUPPORTED, with the caveat that the
primary source was not read here and the theorem number should not be quoted.**

### 4.2 Guccione-Guccione-Valqui: independent proof, `B != 2p`, and `B = 16 or B > 20`

**J. A. Guccione, J. J. Guccione, C. Valqui, "On the shape of possible
counterexamples to the Jacobian Conjecture", arXiv:1401.1784v3 (30 May 2016),
published J. Algebra 471 (2017) 13-74** — **FULL TEXT** (arXiv v3, 71 pp.,
read; the J. Algebra version was not accessible, HTTP 403).

Definition used there (Section 6): `B := infinity` if JC2 is true, else
`B := min gcd(v_{1,1}(P), v_{1,1}(Q))` over all counterexamples, `v_{1,1}` the
total degree.

- **Proposition 6.5** with **Corollary 6.6**: `B >= 16`. Elementary proof by an
  explicit finite table.
- **Corollary 7.9**: for a standard `(m,n)`-pair, `gcd(a,b) > 2` for the stated
  `(a,b)`; and `B != p` **and** `B != 2p` for every prime `p`.
- **Corollary 7.12**: `B = 16` or `B > 20`.
- **Theorem 7.11**, **Corollary 7.13**, **Section 8 (Prop. 8.1-8.3, Remarks
  8.4-8.6)**: the structure of the `B = 16` case, including the explicit Newton
  polygons `H(P_2) = CH{(-1,0), m(8,3), m(12,4), (0,0)}` and
  `H(Q_2) = CH{(2,1), n(8,3), n(12,4), (0,0)}` in Remark 8.5.

Two provenance points recorded in that paper and worth carrying:

- The authors could not reconstruct Abhyankar's announced proof of `B != 2p`,
  and they judge **Żołądek, Topology 47 (2008) 431-469, Lemma 4.10** to have a
  gap, which also undermines Żołądek's claims `B > 16` and `B > 33`. This
  criticism is of Żołądek, **not** of Heitmann; it is easy to misread.
- Theorem numbering above is from arXiv v3, cross-checked only indirectly
  against the published version.

**Verdict on repository usage.** `notes/literature.md` says "elementary proof of
Heitmann's gcd >= 16 ..., plus gcd != 2p for p prime, and analysis of gcd = 16",
read from the abstract. That is accurate and, if anything, understated: the
paper also gives `B != p` and `B = 16 or B > 20`. **SUPPORTED.**

### 4.3 Moh, degree 100

**T. T. Moh, "On the Jacobian conjecture and the configurations of roots",
J. Reine Angew. Math. 340 (1983) 140-212**, DOI 10.1515/crll.1983.340.140 —
**NOT ACCESSED** (De Gruyter HTTP 405; EUDML metadata stub only). No theorem
number obtained.

- Form of the statement, per two full-text secondary sources:
  arXiv:1401.1784v3 introduction — a counterexample has
  `max(deg P, deg Q) > 100`; arXiv:2204.14178 §1 — Moh discards all
  counterexamples with `max{deg P, deg Q} <= 100`, "but provides a detailed
  proof only for the smallest case".
- **Completeness caveat, on the record.** Lih-Chung Wang, "On the Jacobian
  conjecture", Taiwanese J. Math. 9 (2005) 421-431 (**ABSTRACT ONLY**) reports
  that on re-coding Moh's algorithm there appeared exceptions beyond his six
  claimed cases, and that Moh's approximate-root theory had to be used to
  repair the algorithm. The 2022 table in arXiv:2204.14178 p. 3 annotates
  three of ten small cases as having no detail in Moh's paper.

**Verdict on repository usage.** The repository states the bound as "Moh's 1983
bound from 100" and explicitly says Moh's original computation was not re-read.
That is accurate. **SUPPORTED, with the flag that Moh's proof is on record as
incomplete for several cases and this is not currently noted anywhere in the
repository.**

### 4.4 Guccione-Guccione-Horruitiner-Valqui, 100 -> 108, and (72,108)

**J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui, "Increasing the
degree of a possible counterexample to the Jacobian Conjecture from 100 to
108", arXiv:2204.14178v1 (29 April 2022), 25 pp.** — **FULL TEXT** (read).
**Only v1 exists. No journal reference, no DOI beyond the arXiv DOI. Still
unpublished as of today.**

- **Theorem 2.1** (exact): if `(P,Q)` is a counterexample to the Jacobian
  Conjecture, then either `max{deg P, deg Q} >= 125`, or
  `(deg P, deg Q) in {(72,108), (108,72)}`.
- The enumerated range is **strictly below 125**, not `<= 125`.
- Structure behind the theorem: assuming `deg P < deg Q`, the small cases reduce
  to `(56,84), (66,99), (72,108), (80,120)`, with `(72,108)` occurring **twice**
  for two different corner configurations. Section 5 discards `(66,99)` and one
  of the two `(72,108)` configurations; for the other, the authors state they
  could not solve the corresponding polynomial system and leave it open. So the
  surviving object is **one specific corner configuration at `(72,108)`**, not
  the degree pair generically.
- The authors themselves note that with more computing power the bound could be
  raised from 108 to 125, since only one case is left.
- Dependency chain: the theorem is bookkeeping over GGV J. Algebra 471 (2017),
  arXiv:1605.09430, arXiv:1406.0886, arXiv:1708.07936 and the Pro Mathematica
  approximate-roots paper — several of which are themselves preprints.

**A separate, peer-reviewed and weaker bound exists**:
**Thuy Nguyen, "Some classes satisfying the 2-dimensional Jacobian conjecture
and a proof of the complex conjecture until degree 104", arXiv:1902.05923,
Quaestiones Mathematicae 48(2) (2025)**, DOI 10.2989/16073606.2025.2482655 —
**ABSTRACT ONLY**. Newton-polygon method, verifies complex JC2 up to degree 104.

**Verdict on repository usage.** `notes/literature.md` records
arXiv:2204.14178 as: "all degree pairs with maximum below 125 are listed and
excluded except (72,108) and (108,72); this raises Moh's 1983 bound from 100 to
108." That matches Theorem 2.1 exactly, including "below 125". **SUPPORTED.**
Two things the repository does **not** say and should: the surviving object is
one *configuration* at `(72,108)`, not the whole degree pair; and the paper is
an unpublished single-version preprint resting on a chain of the same group's
preprints. `PLAN.md` speaks of "the (72,108) sector" and
"the residual two-line sector" as if the pair were the residual object; that is
a slight strengthening relative to the source, which leaves one configuration
open.

### 4.5 Moskowicz

**V. Moskowicz, "A variation on Magnus' theorem and its generalizations",
arXiv:1810.08202v2 (24 October 2018), 10 pp.** — **FULL TEXT** (read).
**Not withdrawn, but never published: v1 and v2 are eight days apart and differ
only in the bibliography; no journal reference in eight years. Treat as not
peer-reviewed.** Its key number-theoretic Lemma 2.3 is not proved in the paper;
it is credited to a MathStackExchange answer.

Notation (her Notation 1.3): `A := gcd(n, deg_x(a_n))` with `n = deg_y p` and
`a_n` the leading `y`-coefficient; `C` likewise for `q`; `n = A n~`, `u = A u~`,
`r = C r~`, `v = C v~` in lowest terms.

- **Theorem 2.4**: assumes (i) `uv != 0` and (ii) `u~ != v~` or `n~ != r~`; if
  `gcd(A,C) in {1..8} ∪ P ∪ 2P` then `f` is an automorphism.
- **Theorem 2.6**: assumes `uv != 0`, `u~ = v~`, `n~ = r~`; if one of `A, C` is
  in `{1..4} ∪ P`, or `gcd(A,C) in {1,2}`, then `f` is an automorphism.
- **Theorem 2.7**: if one of `A, C` is in `{1..4} ∪ P`, then `f` is an
  automorphism. **Unconditional** — no `uv != 0`, no ratio hypothesis.

Note that `{1,8}` and `{1,4}` in that paper denote integer *intervals*, not
two-element sets.

**Verdict on repository usage.** `research/scalar-tail-descent-20260910/arithmetic-intake.md`
was checked line by line against the source:

- its rendering of Theorem 2.6 and Theorem 2.7 is accurate (2.7 is if anything
  understated there);
- its warning not to apply Theorem 2.4's larger gcd list to the equal-ratio
  chart is **correct**, since 2.4's hypothesis (ii) is the negation of that
  chart;
- the adapter `A_inv = p`, `C_inv = q` from `deg_y P = beta p`,
  `deg_x([y^{beta p}]P) = alpha p`, `gcd(alpha,beta) = 1` is arithmetically
  correct;
- the derived constraint `p, q not in {1,4} ∪ primes` follows from Theorem 2.7
  unconditionally;
- the derived constraint `gcd(p,q) >= 3` comes only from Theorem 2.6, which
  needs `uv != 0`, i.e. `alpha >= 1`. The repository states the hypothesis in
  the prose but the boxed constraint (1) does not repeat it, and `PLAN.md`
  reproduces the boxed form without the hypothesis. **Minor hygiene issue, not
  an over-statement**, since the retained sector has `0 < alpha`.

**SUPPORTED.** The exposure is source quality, not misquotation, and the
repository's own hedge ("the external paper is not formally verified here") is
appropriate and should stay.

### 4.6 What has NOT improved, and one claim in the repository's own source chain
### that was withdrawn

- **arXiv:1708.09367v1** (30 Aug 2017), then titled "The Jacobian Conjecture:
  Discarding infinite families using intersection numbers", claimed to raise the
  gcd lower bound **from 16 to 25** and to discard all `gcd < 36` except two
  isolated cases. **v2 (14 Aug 2018) retracts that**: retitled "Approximate
  roots and intersection numbers", with only an inequality where an equality was
  needed, so the infinite families could not be discarded. The published version
  (Pro Mathematica 30 no. 60 (2019) 51-89) carries the v2 content. **Any text
  citing "gcd >= 25" or "gcd >= 36" is citing a withdrawn claim.**
  Directly relevant to this repository: Moskowicz arXiv:1810.08202 §4, printed
  p. 9, repeats the withdrawn `gcd >= 36` claim citing that v1. **Do not
  propagate it.** Her own Proposition 4.1 is independent of it and stands.
- No 2023-2026 improvement to `gcd >= 16` was found. `B != p`, `B != 2p` and
  `B = 16 or B > 20` (GGV 2017) remain the refinements.
- **(72,108) remains open** as of today; no follow-up paper by that group or
  anyone else was found. Ramirez-Valqui, arXiv:2506.05697 (June 2025), works a
  different restricted system and does not touch it.
- Dimension context: the Jacobian Conjecture is now false in dimension `>= 3`
  (already recorded in `notes/literature.md` via Gao, arXiv:2608.00222, and
  Tao's July 2026 exposition). JC2 is unaffected and open. Repository prose
  should always carry the dimension qualifier.

---

## Non-claims

- This is a literature comparison, not a novelty certificate. No exhaustive
  search of the Jacobian-conjecture or affine-geometry literature was performed.
  Where a source is reported as "not using" a notion, that is a term scan over a
  converted full text, not a page-by-page reading.
  Several relevant sources were not accessible and are labelled as such:
  Heitmann 1990 and its 1993 corrigendum, Moh 1983, the published J. Algebra
  version of Guccione-Guccione-Valqui, Suzuki 1974, Hà-Lê 1984, Kaliman 1993,
  Kouchnirenko 1976, Vistoli 1993, Bernstein 1975, Stein 1989, and the
  Artal Bartolo-Cassou-Noguès-Luengo Math. Ann. 299 (1994) paper. Closing those
  needs library access, not more web fetching.
- No mathematical claim of this repository is proved or refuted here. In
  particular nothing here excludes or admits any sector, and nothing here
  validates or invalidates `interior-collapse.md` Section 3's open sector
  `(1,2,3)`. The exact check of Section 2.3 concerns a different sector,
  `(2,3,2)`; it shows that sector's `P`-side constraint system is solvable, and
  says nothing directly about `(1,2,3)`, about whether a Keller partner `Q`
  exists for anything, or about JC2.
- The exact checks of Sections 2.3 and 2.6 were run under SymPy only, once, and
  are reproducible via `check_witnesses.py` in this directory. They have had no
  independent review and no second computer-algebra engine. The Newton-polygon
  hull and face computations use SymPy's `convex_hull`, which was not
  independently audited.
- The Observation in Section 2.6 is a composition of two published theorems. It
  is recorded as a consequence of prior art. I did not find it stated in that
  form in any source accessed, but no claim of novelty is made for it, and no
  systematic search for it was run.
- Section 2.6's use of Oka's Corollary (6.2) against `interior-collapse.md`
  Section 5 assumes Oka's normalisations of §6 (not an elementary
  transformation, `g_m = X^p Y^q` after finite coordinate changes, `0 ∈ N(f)`
  and `0 ∈ N(g)`), printed pp. 429-430. If the repository's normal form is not
  in that gauge the corollary does not apply as stated, and this was not
  checked.
- No proof prose, code, figure or formal artefact from any external source was
  copied. Theorem statements are paraphrased. The short quotations used (Oka
  printed p. 419 and p. 431; Lê-Weber printed pp. 375, 377, 380;
  Neumann-Norbury Theorem 2; Guccione-Guccione-Horruitiner-Valqui Theorem 2.1;
  Guccione-Guccione-Valqui Corollaries 6.6 and 7.12) are marked as quotations
  and attributed with page or theorem numbers.
- Briançon's 1985 manuscript is unpublished. Its content is known here only
  through the Artal Bartolo-Cassou-Noguès-Luengo 1993 exposition, which prints
  the polynomial and the verification outline. The claim "Briançon's example
  answers Oka's question" is theirs, printed on p. 11, not an inference made
  here.
- No independent review of this audit has been carried out, and no member of the
  repository's proof graph is changed by it.

---

## Verdicts

**Question 1 — structure theory of critical-point-free plane polynomials.**
**DUPLICATED, and there is no classification to duplicate.** The dichotomy
(coordinate, or `I(f) != empty`) is Lê-Weber, Kodai Math. J. 17 (1994) 374-381,
printed pp. 374-375, resting on Abhyankar-Moh; its quantitative form is Suzuki's
formula, used as `-chi = mu + lambda - 1`. The rational case is closed by
Neumann-Norbury, Bull. Austral. Math. Soc. 58 (1998) 501-503, Theorem 2 (via
Miyanishi-Sugie 1980). And there is **no** classification of the general case:
Artal Bartolo-Cassou-Noguès-Luengo, Cours Inst. Fourier S24 (1993) 11-23, build
infinite families in degrees `10`, `16` and `6n+4`, refute Vistoli's conjecture,
and state on printed p. 22 that describing the set is certainly not easy. There
is **no** classification of critical-point-free plane polynomials by Newton
polygon or support; the only Newton-polygon criteria found (Nemethi-Zaharia
1990, Kouchnirenko 1976, Artal-Luengo-Melle 2000, Bernstein/BKK) all assume a
nondegeneracy that a Keller top form `(x^alpha y^beta)^p` violates by
construction.

**Question 2 — "grad P nowhere zero" as a support / Newton-polygon constraint on
a JC2 counterexample.**
**DUPLICATED.** M. Oka, "On the boundary obstructions to the Jacobian problem",
Kodai Math. J. 6 (1983) 419-433: Remark (6.4), printed p. 431, states that both
components of a Jacobian pair have no critical points; Corollary (6.2), printed
p. 430, is a support constraint (`(1,0)` and `(0,1)` must lie in `N(f)` and
`N(g)`); Lemma (6.1) makes the two polygons similar; Oka uses the two together,
excluding two explicit critical-point-free families by the support condition
alone; his §1 already records that the boundary leaves the interior free; and
the paper's closing Question, printed p. 432, asks precisely whether a
polynomial exists with top form `X^p Y^q` (`p,q>0`), no boundary obstruction and
no critical point — which is `critical-point-filter.md` Section 4's PROPOSED
PRODUCER. That question was answered affirmatively by Briançon in 1985 and by
Artal Bartolo-Cassou-Noguès-Luengo, whose Briançon example has top form
`(x^2 y^3)^2`, i.e. exactly the repository's `(alpha,beta,p)=(2,3,2)` shape,
with nowhere-vanishing gradient. Three exact checks run here (Section 2.3)
sharpen this: that polynomial, and two more from the same paper, satisfy
**every** support condition of `interior-collapse.md` Section 1 — rectangle,
unit corner, both pure extreme rows, signed strip — with `(P_x,P_y)` the unit
ideal, at `alpha p = 4`, in two distinct sectors `(2,3,2)` and `(1,3,4)`; they
also satisfy Oka's Corollary (6.2). Caveat: all three have `p ∈ {2,4}`, hence
sit in sectors already excluded by the arithmetic intake, so this is evidence
against the *mechanism*, not a solution in an admissible sector.

Two further points that matter for how the repository writes this up. In the
**complex** literature the Newton-polygon lineage — Abhyankar, Lang (JPAA 72 and
74, 1991, not Heitmann), Abhyankar-Assi, Guccione-Guccione-(Horruitiner-)Valqui,
Makar-Limanov, Lee-Li I/II/IV — is uniformly algebraic and full-text term scans
found no use of critical points, smoothness or gradients (one gap: Lee-Li III,
Contemp. Math. 791, not accessed). In the **real** case, by contrast, the
constraint is the state of the art: Gwoździewicz, arXiv:1505.04967, Corollary 1
is a Newton-polygon edge condition implying no real Jacobian mate, and
Braun-Fernandes-Gwoździewicz-Oréfice-Okamoto, arXiv:2605.12302, Corollary 2.8
turns "polynomial submersion" into `int N dchi = -1` and combines it with edge
lattice-point counts to get a sharp degree bound. Any writeup must cite these.
Neither programme constrains *interior coefficient values*; both constrain outer
edges. Finally, the composition of Némethi-Zaharia's convenient case with the
Lê-Weber dichotomy gives, as an immediate consequence of prior art, that a
convenient critical-point-free non-coordinate must be **Newton-degenerate** on
some outer face — verified exactly here on all three witnesses (Section 2.6),
where the face polynomials are `x(xy^k+1)^3` and `y^k(xy^l+1)^4`.

**Question 3 — `P=(y+x^a F(y))^p+x` with `deg F >= 2` always has a critical
point.**
**PLAUSIBLY NEW as a stated theorem; nearest prior art Oka 1983, Remark (6.4),
printed p. 431**, which treats the same "coordinate plus powers of an inner
polynomial" shape with a monomial inner object and proves the opposite
conclusion for it. The general machinery that already decides such families case
by case is the splice-diagram/Suzuki-formula computation of `mu` in
Artal Bartolo-Cassou-Noguès-Luengo 1993, printed p. 15. The claim is not
covered by the classical "composite polynomials have critical points" fact,
because `H^p + x` is not composite.

**Question 4 — degree bounds.**
**DUPLICATED / SUPPORTED**, with three flags. Heitmann's `gcd >= 16`
(JPAA 64 (1990) 35-72, primary **not accessed**) is correctly stated in the
repository and independently re-proved as Corollary 6.6 of
Guccione-Guccione-Valqui arXiv:1401.1784v3 (**full text**), which also gives
`B != p`, `B != 2p` (Cor. 7.9) and `B = 16 or B > 20` (Cor. 7.12). Moh's bound
(Crelle 340 (1983), primary **not accessed**) is `max{deg P, deg Q} > 100` and
is on record as having incomplete detail for several cases (Wang 2005;
arXiv:2204.14178 p. 3) — the repository does not note this. The 108 bound is
Theorem 2.1 of arXiv:2204.14178v1 (**full text**), stated for `max < 125`,
exactly as the repository records it; but the surviving object is **one corner
configuration at (72,108)**, not the degree pair as a whole, and `PLAN.md`'s
"(72,108) sector" is therefore very slightly stronger than the source. Moskowicz
arXiv:1810.08202v2 (**full text**) supports both derived constraints, with the
`gcd(p,q) >= 3` half depending on the `uv != 0` hypothesis that the boxed form
in the repository omits. Separately: **arXiv:1708.09367v1's "gcd 16 -> 25" claim
was withdrawn by its own authors in v2**, and Moskowicz §4 repeats the related
withdrawn `gcd >= 36` claim; the repository must not inherit either.
