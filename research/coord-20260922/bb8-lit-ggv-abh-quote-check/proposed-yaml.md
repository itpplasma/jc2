# Proposed docs/literature-statements.yaml entries (NOT applied — for coordinator review)

## 1. Clear the ABH94-T36 pending-review caveat

Existing entry `ABH94-T36` carries:
```
  review: "R16-C0 checkpoint 14 independently checked the arithmetic translation and recomputed the allowed g<60 in agreement, but did NOT read the exact text of Theorem 3.6; the statement rests on one parallel reader until a second reading confirms it."
```
Propose replacing with:
```
  review: "Second independent primary-text reading (bb8-lit-ggv-abh-quote-check, 23 Sep 2026, quotes.md Q1) confirms the hypotheses and conclusion verbatim, no discrepancy from the first reading or from R16-C0's arithmetic check. Caveat cleared."
```

## 2. New entry: GGV17 core definitions

```yaml
- id: GGV17-DEF-V
  paper: ggv-2017-shape
  cite: "GGV 2017, Section 1 Preliminaries, Definitions 1.1, 1.2 and Notation 1.6, pp. 3-4"
  read: primary-text
  reader: bb8-quote-check
  status: QUOTED-CHECKED
  statement: "v_{rho,sigma}(i/l,j) := rho*i/l + sigma*j (Def 1.1). Supp(P), the (rho,sigma)-degree v_{rho,sigma}(P) and (rho,sigma)-leading term l_{rho,sigma}(P) (Def 1.2). st_{rho,sigma}(P), en_{rho,sigma}(P) are the first/last points found on H(l_{rho,sigma}(P)) running counterclockwise along the boundary of H(P) (the Newton polygon of P), coinciding iff l_{rho,sigma}(P) is a monomial (Notation 1.6)."
  our_notation: "v_{1,1} is ordinary total degree. st/en are the two support-points of the edge of H(P) that the (rho,sigma)-leading form sits on. Needed to read GGV17-C79/T76/C72 literally rather than by paraphrase."
  uses: [R19_CORNER_GCD_CONSTRAINT]
```

## 3. New entry: GGV17 standard (m,n)-pair

```yaml
- id: GGV17-DEF43-STANDARD
  paper: ggv-2017-shape
  cite: "GGV 2017, Definition 4.3 (and the minimal-pair definition immediately preceding it), p. 13-14"
  read: primary-text
  reader: bb8-quote-check
  status: QUOTED-CHECKED
  hypotheses: "m,n in N coprime, n,m>1; (P,Q) a Jacobian pair"
  statement: "(P,Q) is an (m,n)-pair if [P,Q] in K^x and v_{1,1}(P)/v_{1,1}(Q) = v_{1,0}(P)/v_{1,0}(Q) = m/n < 0. It is a standard (m,n)-pair if additionally P,Q in L (no fractional powers, l=1) and v_{1,-1}(st_{1,0}(P)) < 0. A minimal pair (a counterexample achieving B=gcd(v_{1,1}(P),v_{1,1}(Q))) is Aut(L)-equivalent to some (m,n)-pair (Prop. 4.7)."
  our_notation: "'Standard' is a normalization reached FROM a minimal pair by an explicit automorphism (Prop 4.7), not an intrinsic property of an arbitrary Jacobian pair. Our Theorem T pair (P,Q~) is not established to be standard, minimal, or even an (m,n)-pair in GGV's sense: (a,b)=(1/m)en_{1,0}(P) is therefore NOT yet identified with our (u,v) corner. See GGV17-C79's own caveat and quotes.md Q5 for the still-open translation."
  uses: []
  caveats: "AUTHOR-READING only: whether Theorem T's (P,Q~) can be normalized into a standard pair, and whether its resulting (a,b) equals our RNS corner (u,v), is an open identification, not asserted here."
```

## 4. Precision correction flagged on existing entry GGV17-B16

Existing entry's `our_notation` reads: "u+v >= 16 and u+v != 2p. The sharper
'B=16 or B>20' constrains the minimum only, not each pair." — the first
clause ("u+v != 2p") is imprecise: GGV17-C79's verbatim text (Q4) is "B != p
and B != 2p", i.e. a statement about the GLOBAL MINIMUM B alone, exactly as
the entry's OWN second sentence says for "B=16 or B>20". Propose amending the
first clause for internal consistency:
```
  our_notation: "u+v >= 16 for every counterexample (from B>=16, minimum-only, since g is bounded below by any lower bound on the minimum -- see GGV17-DEFB). 'B != 2p' and 'B=16 or B>20' both constrain the MINIMUM B only, NOT each individual pair's gcd(deg P,deg Q); do not exclude an individual pair's gcd from being 2p on this basis."
```

## 5. New entry: candidate refinement of bb7-c3-faber-prime-degree's d=8,g=4 residual (item 4 side finding)

```yaml
- id: BB8_ROW8C_D8G4_S_BOUND
  status: EXACT-COMPUTATION-SCOPED (AUTHOR-READING identification + arithmetic; NO independent review yet)
  statement: "In bb7-c3-faber-prime-degree/proof.md Theorem T's chart-scoped residual at d=8,g=4,r=2 (s.4(iii)), G in {16,17}: since [P,Q~]=k in C^x (same argument proof.md s.4(ii) uses for HEIT90-T223), (P,Q~) is itself a Jacobian pair eligible for GGHV22-125. For s=n/g in {1,3,5,7} (n in {4,12,20,28}), both G=16 and G=17 give (deg P, deg Q~) with max<125 and not equal {72,108}, hence EXCLUDED by GGHV22-125. The residual first becomes genuinely open only at s>=9 (n>=36, deg Q~>=144)."
  our_notation: "Narrows bb7's stated smallest instance 'd=8,g=4: deg P in {32,34}' (which does not state a lower bound on s/n) to s>=9. Does not close the d=8,g=4 case; only its s<=7 sub-range."
  depends_on: [HEIT90-T223 via proof.md s.4(ii), GGHV22-125, C_20260923_ROW8C_E1_POLE_DEGREE_TRANSFER]
  computation: "research/coord-20260922/bb8-lit-ggv-abh-quote-check/residual.py, residual.log"
  caveats: "Needs a fresh reviewer to check the (P,Q~)-as-GGHV22-input identification and re-derive the s<=7 exclusion independently before any promotion to AUTHOR-PROOF or use elsewhere."
```
