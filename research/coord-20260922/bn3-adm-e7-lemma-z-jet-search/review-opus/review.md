# Fresh review: Theorem NG (c7 shape (xU^2,yU^3) never passes S2+S3 at E7)

| Card | |
|---|---|
| Verdict | INDEPENDENT-PASS-WITH-SCOPE (Theorem NG, as a no-go for the test-model ansatz only) |
| Reviewer | Opus, fresh, not the author; frozen inputs at HEAD 1b498de2 (sha256 prefixes below) |
| Exact claim passed | P=xU^2, Q=yU^3, U in C(x,y) with P,Q polynomial (this forces U polynomial) and v_E7(U)=0. Then J=U^4(U+DU), D=2x d_x+3y d_y, U+DU is regular on the chart (z,s) of E7 minus {s=inf}, and for every divisor M centred at a point p of E7 with finite s and U(p)=0: v_M(J)=4v_M(U)+v_M(U+DU)>=4, so S3 fails |
| Scope | Non-Keller test models for Lemma Z only. For an actual Keller pair of this shape U^4 divides a nonzero constant, so U is constant and S2 already fails (control c0). NG says nothing about Keller pairs and does not touch Lemma Z itself |
| Consumer | bn2-adm-a-step-e s.4 first decisive test: the "perturb c7's U" branch is retired at every degree; Lemma Z stays OPEN |
| Dependencies | bn2 s.1 chart for E7 and S1-S5 definitions (AUTHOR/EXACT, unreviewed but only the chart formulas are used, and I re-derived them); nothing else |
| Oracle | review-opus/oracle.py, oracle_mult2.py (pure Python Fractions, univariate q_d(1+w) reduction, J by direct differentiation); vfield_check.py (sympy) |
| Defects | non-blocking: jet_search3.py crashes (IndexError); s.3 valuation formula asserted without proof; route 2 is not independent of NG |
| First gap | unchanged: an S1-S3 test pair not of the form (xU^2,yU^3) |

Frozen inputs (sha256 prefix): proof.md 5fdace107b404a09, identity_check.py 45b7f8efeb07b573,
jet_search.py 167ef47e43d12cef, jet_search3.py 154643c057f13790, jet_search4.py 3f6deab2ca78e198,
find_g.py b80cd4d163fff9dd.

## 1. Reconstruction

(a) Identity. P_x=U^2+2xUU_x, P_y=2xUU_y, Q_x=3yU^2U_x, Q_y=U^3+3yU^2U_y. The cross terms
6xyU^3U_xU_y cancel, leaving J=U^5+2xU^4U_x+3yU^4U_y=U^4(U+DU). Checked by hand and by the oracle
on explicit polynomials (J computed by differentiation, never through the factorization).

(b) Regularity, by a shorter route than the author's s.3. D generates the C* action
(x,y)->(t^2x,t^3y). In the E7 chart x=Lz^-2, y=Lz^-3, L=1+z^7 s this action is z->z/t, s->t^7 s,
so D = -z d_z + 7s d_s, a REGULAR vector field tangent to E7 (vfield_check.py: True on random f).
Hence D maps functions regular at a point of the chart to functions regular there. Since
v_E7(U)=0 and U is polynomial, U lies in C[z,s] on this chart, so U+DU does too. The author's
formula v_E(f)=min_d(-d+7r_d) is also correct: the leading z-coefficient of piece f_d is
c_d s^(r_d), and pieces with equal value -d+7r_d have distinct r_d, so they cannot cancel. The
author did not state this. The vector-field argument makes it unnecessary.

(c) No-go. E7 meets the rest of the boundary only at s=inf (bn2 s.1), so every finite s is a
free point p. Any divisorial valuation v_M centred at p is >=0 on C[z,s]_(z,s-s0). If U(p)=0 then
v_M(U)>=1, and v_M(J)=4v_M(U)+v_M(U+DU)>=4. So S3 (v_M(J)=0) fails. The order of the zero and
the choice of M above p do not matter.

(d) Polynomiality of U. If U=a/b in lowest terms and xU^2 is polynomial, then b^2 divides x, so b
is constant. The shape therefore covers rational U as well.

## 2. Independent computation (different code path)

oracle.py groups f by (2,3)-weight d, forms q_d(L)=f_d(L,L), substitutes L=1+z^7(s0+z*mu) with
a random rational mu, and reads the z-order. Results:
- c7 (U=1-4h, s0=1/2): v_E(U,U+DU,J)=(0,0,0), v_M(U)=1, v_M(U+DU)=0, v_M(J)=4, v_M(P,Q)=(0,0).
  This matches bn2 and the author.
- 18 random U=c0+a1 h+a2 y g1^3+(random multiples of g1, g1^2, x g1^3), seeds 1,5,7, with U|E
  vanishing at a random rational s0, including double roots of U|E. v_M(J)=4 or 5, always
  4v_M(U)+v_M(U+DU). FAILS 0.
- oracle_mult2.py, the singular case (double root of U|E plus a killed z-slope, so v_M(U)=2):
  v_M(J)=9=4*2+1. This is consistent with NG and not reached by the author's box.
- Author scripts rerun under timeout 120. identity_check, jet_search, find_g and jet_search4
  reproduce their stated lines. jet_search3.py raises IndexError at `sol[0]`: sp.solve returns []
  because U|E has no t-dependence. The reproduction chain in s.7 stops there, and the s.5 bullet
  on jet_search3 is narrative that the script does not print. Not load-bearing.

## 3. Controls

- c0 (U=1): S2 hypothesis fails (U|E=1), and NG is silent. This is correct.
- c7: NG predicts v_M(J)>=4, and the exact value is 4. This is correct.
- c3 (B=x^3y^2): not of the shape, and NG is silent. Its S1 failure is quoted, not recomputed.
- Dimension. (xU^a,yU^b,zU^c) factors as U^(a+b+c-1)(U+ax U_x+by U_y+cz U_z) (checked, random U), so NG is
  dimension-free. That is acceptable, because NG proves no invertibility statement: it only
  empties a family of non-Keller test models. The 3D-control test for universal proofs does not
  apply, and NG must not be cited as progress toward a proof of Lemma Z or JC2.

## 4. Non-blocking remarks

1. The card calls route 2 an "independent oracle". It is the factorization being tested. Only
   route 1 (direct substitution) and this review's oracle are independent.
2. jet_search.py's "box layer 1" is a stub. Its comment "d=21 is unreachable" is false for general
   weighted forms: y(y^2-x^3)^3 has d=21 and v_E=0. It is true only for x^b(y^2-x^3)^a.
3. Novelty: the registry has no entry. NG generalises bn2's own remark that J=0 on {U=0}.
4. Content value: NG is a correct but small retirement. The live question, which the author also
   names, is a test pair with P and Q not tied by a common factor U.
