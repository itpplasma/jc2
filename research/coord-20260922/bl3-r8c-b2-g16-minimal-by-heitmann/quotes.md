# Primary quotes for bl3-r8c-b2-g16-minimal-by-heitmann

Read 23 Sep 2026 by this author with `helpy pdf read --mode text` (single reader; not yet
independently re-read). "p." = printed page; "L" = line of that page's text extraction,
counted from the running head. PDF extraction glyphs normalised (e.g. `6=` -> `!=`).

Sources (SHA-256 prefix):
- [GGV17] literature/ggv-2017-shape.pdf (8b4267512c438c7c...), J. Algebra 471 (2017).
- [GGHV22] literature/gghv-2022-degree.pdf (ac18e80cc2391f20...), arXiv:2204.14178v1.
- [ALG] = GGHV22's reference [5]: Guccione, Guccione, Horruitiner, Valqui, *Some algorithms
  related to the Jacobian Conjecture*, arXiv:1708.07936v1 (26 Aug 2017), fetched from
  https://arxiv.org/pdf/1708.07936v1 on 23 Sep 2026, kept as sources/1708.07936v1.pdf
  (e04e3bfd88c62346...). Its "[1]" is GGV17 and its "[2]" is GGV16 (standard pairs).
- [HEIT] literature/heitmann-1990.pdf (5012e99aea366369...).

## Q1 (i) GGV17 definition of B and of a minimal pair: exactly gcd = B
[GGV17] p.14, section 4 opening (L~9-13 of the section):
> "B := infinity if the jacobian conjecture is true, min gcd(v1,1(P), v1,1(Q)) if JC is false,
> where (P, Q) runs on the counterexamples."
> "A minimal pair is a counterexample (P, Q) to JC such that B = gcd(v1,1(P), v1,1(Q))."
Same definition in the Introduction, p.2 L~8-11. No extra condition (no standard form, no
minimal total degree). For P in L = K[x,y], v1,1 is the total degree.
[ALG] p.4 L~7-9 restates it: "(P, Q) is a standard (m, n)-pair and a minimal pair (that is,
the greatest common divisor of v11(P) and v11(Q) is B)"; again p.19 L~4-6.

## Q2 Per-pair lower bound B >= 16
[GGV17] p.34, last line: "Corollary 6.6. We have B >= 16."  Proof p.35 L~5-7: "Suppose B < inf
and take (P, Q) and (m, n) as in Corollary 5.21 ... B = gcd(v1,1(P), v1,1(Q)) = (1/m) v1,1(P)
>= v1,1(en_{rho,sigma}(P)) = v1,1(A0) >= 16". Since B is a minimum, every counterexample has
gcd(deg P, deg Q) >= B >= 16.
[HEIT] abstract p.35 (pdf 1): "if f, g in C[x,y] have unit Jacobian but C[f,g] != C[x,y],
then necessarily gcd(deg(f), deg(g)) >= 16." CAUTION: Theorem 2.23 itself (p.69, pdf 35:
"Theorem 2.23. gcd(deg(f), deg(g)) >= 16.") sits under the standing notation of p.49 (pdf
15): "For the remainder of this section and the second half of Section 2, we will assume
{f, g} is a fixed minimal counterexample as given in Proposition 1.13", and p.65: "Now
suppose {f, g} is our minimal counterexample." Heitmann's minimality is degree-minimality
(p.48, proof of Prop. 1.14: "we contradict the minimality of (f,g) by producing a
counterexample of lower degree"). So the yaml note "No minimality hypothesis is used" for
HEIT90-T223 is inaccurate for the theorem's proof; the per-pair bound is carried here by
GGV17 Cor. 6.6 plus the definition of B (a minimum), which is rigorous.

## Q3 (ii) GGV17 Proposition 4.7, every hypothesis, and where minimality enters
[GGV17] p.16 bottom: "Proposition 4.7. Let (P, Q) be a minimal pair. Then there exist m, n in N
which are coprime, and phi in Aut(L) such that (phi(P), phi(Q)) is an (m, n)-pair satisfying
v1,1(phi(P)) = v1,1(P) and v1,1(phi(Q)) = v1,1(Q). Moreover, (-1,1) < Succ_{phi(P)}(1,0),
Succ_{phi(Q)}(1,0) < (-1,0). (4.5)"  Sole hypothesis: minimal pair.
Proof, p.17: "(4.6)" from "[14, Corollary 10.2.21]" (any counterexample); (4.7)-(4.9) from
Props 4.1, 3.7, 3.8, Remark 3.1 (any counterexample). p.18 L~22-23, the only use:
"Since (psi(Pbar), psi(Qbar)) = (P, Q) is a minimal pair, equality must hold, and so we have
k = 1 and v1,1(R) = 1". p.18 L~25: "Hence (Pbar, Qbar) is minimal pair and so, by Remark 4.2,
we have m, n > 1."  Remark 4.2 (p.15): minimal pair => neither v1,1 divides the other.
Definition 4.3 (p.15): (m,n)-pair: m,n coprime >1, [P,Q] in K^x, v11(P)/v11(Q) =
v10(P)/v10(Q) = m/n and v1,-1(en1,0(P)) < 0; standard if P,Q in L^(1) and
v1,-1(st1,0(P)) < 0.

## Q4 GGV17 Prop 5.20 and Cor 5.21 (standard form, per pair)
[GGV17] p.29 L~5-10: "Proposition 5.20. For each (m, n)-pair (P, Q) in L(1), there exists an
automorphism phi of L(1) such that (phi(P), phi(Q)) is a standard (m, n)-pair with
v1,1(phi(P)) = v1,1(P), v1,1(phi(Q)) = v1,1(Q) and en1,0(phi(P)) = en1,0(P). Moreover, if
(-1,1) < Succ... then ... Furthermore, if P, Q in L, then we can take phi in Aut(L)."
No minimality. p.29 L~27-35: "Corollary 5.21. If B < inf ... there exists a Jacobian pair
(P, Q) and m, n in N coprime with m, n > 1, such that (1) (P, Q) is a standard (m, n)-pair
in L, (2) (P, Q) is a minimal pair (i. e., gcd(v1,1(P), v1,1(Q)) = B), (3) st1,1(P) =
en1,0(P), (4) (-1,1) < SuccP(1,0), SuccQ(1,0) < (-1,0). Proof. By Propositions 3.7, 4.7
and 5.20."

## Q5 (iii) The chain GGHV22 Thm 2.1 -> [ALG] tables -> minimal pairs
[GGHV22] p.2 L~47-50: "Based on the tables obtained in sections 5 and 6 of [5], we begin
with the study of the cases with max{deg(P), deg(Q)} < 125. ... Theorem 2.1. If (P, Q) is
a counterexample to the Jacobian Conjecture, then we have either max{deg(P), deg(Q)} >= 125,
or (deg(P), deg(Q)) in {(72,108), (108,72)}."  p.3 table: rows (A0,(m,n),max) include
"(4, 12) (3,4) 64" and "(4, 12) (5,7) 112"; no other row has v11(A0)=16.
[ALG] p.4 L~5-10 (section 2 opening): "Assume that the Jacobian Conjecture is false and
define B := min gcd(...) ... Then, by [1, Corollary 5.21] there exists a counterexample
(P, Q) and m, n in N coprime such that (P, Q) is a standard (m, n)-pair and a minimal pair
... By [1, Proposition 5.2 and Corollary 5.21(3)] A0 = (1/m) en10(P) and gcd(v11(P),
v11(Q)) = v11(A0)."  p.4 L~19-21: "By Theorem 2.20 and Remark 2.24 we know that A0 is the
first coordinate of C0 for one of the admissible complete chains ... obtained running
Algorithm 8 with M >= B."
[ALG] p.13: "Theorem 2.20. For each standard (m, n)-pair (P, Q), there exist ..." (per pair).
p.16: "Remark 2.22. Let (P, Q) be a standard (m, n)-pair"; "Remark 2.24. By items (4), (5),
(6) and (8) of [1, Theorem 7.6] ..." (GGV17 Thm 7.6, p.42: "the regular corners of an
(m, n)-pair (P, Q) in L(l)", per pair).  p.19 section 3 opening: "we obtain restrictions on
all the possible m and n such that there could exist an (m, n)-pair (P, Q) that generates C
as in Theorem 2.20." p.20 Prop 3.2 gives (3.17)/(3.18); p.21 "Definition 3.3 ... MNk(A) :=
{(m, n) in N^2 : m, n > 1, gcd(m, n) = 1 and (m + n)bk - n(bl - a) = k}".
[ALG] p.24, section 5: "Applying Algorithm 8 with M = 35 we obtain the admissible complete
chains ... with v11(A0) <= 35 ... We only list the cases satisfying equality (3.17). The
other cases (satisfying (3.18)) can be obtained by swapping m with n."  p.25 table, only row
with v11(A0) = 16: "F1 (4, 12) (1, 0) (7 | 4, 3) 1 2j + 3 3j + 4" (Family, A0, A'0, A1, k,
m, n). All other rows have v11(A0) in {21,24,25,28,30,32,33}.
Minimality enters the [ALG]/[GGHV22] chain ONLY through GGV17 Cor 5.21, i.e. Prop 4.7.

## Q6 "B = 16 or B > 20" (used only in the G=18 control)
[GGV17] p.2 L~27-28 (Introduction): "Theorem 7.6, which enables us to prove that B = 16 or
B > 20". Also recorded as GGV17-B16 (QUOTED-CHECKED) in docs/literature-statements.yaml.
