# Independent audit: the zero-edge \(B\ne0\) continuation

22 September 2026. Fresh Luna proof audit of the exact Astra packet. I did
not edit the author packet, PLAN.md, the proof graph, the route ledger, or
any authoritative status file.

## Freeze and verdict

The candidate is author commit 7eaa23fb92a3698f3f251ae50090d587387d5072,
over base f0379938587ead71088bbc026b334365e7dacc1c. The requested bytes
were rechecked directly:

~~~
zero-edge.md         b80282a631982d8fb63f43792033dff4c0c84d8b9acdad4af1ab44fb82ba0d99
check_zero_edge.py   5d9552fd7a722c5891224f0aed2197ca937b45f6953064a8d42aaadaf79842d6
~~~

The consumed companion packet is also byte-identical to its frozen pins:

~~~
companion-b0-continuation/proof.md
  12363321ffe189dc7dd169d12d5020bcbfbf7f9e0cabe06768c128ca670aade1
companion-b0-continuation/review-luna-20260922/review.md
  cf50865a77d32c3253cfbd7bf2472a8b8027c3b44ccb508067db17aecfc03210
~~~

~~~
VERDICT: PASS
~~~

This is a scoped pass for the claimed conditional reduction: under the
literal smooth one-prime, residue-one marked-cap contract, the actual source
\(S^3\), the same labelled boundary action/frame, and the supplied positive
two-pair cable end, \(B\ne0\) has no zero-\(X_j\) companion. It does not
exclude the all-\(X_j\ne0\) branch, prove cap entrance or general cable
recognition, or prove the unrestricted JC2 statement.

## Frontier and dependency scope

The exact terminal subclaim audited here is

~~~
B != 0 and X_j = 0 for an actual companion Q_j  =>  contradiction.
~~~

The established inputs are the reviewed equations

~~~
h_* = A_* m_M - N_* lambda,
N_* = e/gcd(e,B), A_* = B/gcd(e,B),
(D_j/nu_j)[H_j] = rs f_j[M_0,j],
h_*/N_* = X_j/(nu_j rs delta_j) H_j,
X_j = mrs delta_j - Delta D_j,
D_j L/(nu_j rs) = delta_j/nu_j + chi_j,
~~~

on the actual companion covers, with \(\Delta=mrs-a>0\),
\(B=mL-\Delta-1\), and all retained leaves and edge maps kept. The earlier
companion review supplies these equations for the general \(B\ne0\) scope.
The only open implication after this packet is the separate obstruction on
the all-nonzero branch.

## Audit in dependency order

### 1. The \(\lvert A_*\rvert=1\) inference

If \(X_j=0\), the companion homology equation gives \([h_*]=0\) in
\(H_1(Q_j;\mathbb Q)\). Its image in the actual
\(N_{\rm source}=E(K_{\rm cap})\) is therefore zero. Since
\([m_M]=n[\lambda]\) in the knot exterior,

~~~
[h_*] = (A_* n - N_*)[lambda],
~~~

so \(A_*n=N_*\). Here \(n\in\mathbb Z\), \(A_*\ne0\) because \(B\ne0\),
and \(\gcd(A_*,N_*)=1\). Hence \(A_*\mid N_*\) forces

~~~
|A_*| = 1.
~~~

No converse or degree-only inference is used.

### 2. A solid zero edge is impossible

For a solid-torus \(Q_j\), its inherited one-boundary Seifert fibration has
zero or one genuine cone; writing its order as \(P_j\) (and \(P_j=1\) in
the cone-free case), \(\chi_j=1/P_j\). The primitive zero-edge slope is
the solid-torus meridian. The actual edge determinant gives

~~~
N nu_j Delta/delta_j = P_j.
~~~

On the other hand, \(X_j=0\) in the Euler equation gives

~~~
chi_j = (B+1) delta_j/(nu_j Delta).
~~~

Combining them gives \(N(B+1)=1\), hence \(N=1\) and \(B=0\), contrary to
the frozen branch. Thus a zero edge is non-solid. This uses the primitive
actual slope and the source determinant, not a guessed passport.

### 3. The actual \(S^3\) forces one non-solid companion

Restore the actual missing cap and every solid Q_j to the distinguished
cable piece. Since \(A_*\ne0\), the cap filling is non-fibre; a solid
companion would be a fibre filling exactly when \(h_*\) were its meridian,
which is exactly the zero-edge condition just excluded. Thus all these
fillings are non-fibre Seifert fillings, producing a central Seifert piece
\(V\) whose remaining boundary tori are precisely those of the non-solid
companions.

The needed boundary facts are valid in the stated orientable planar
Seifert class. A one-boundary piece with at least two genuine cones has
injective boundary group; a piece with at least two boundary tori also has
injective boundary groups. Modulo the infinite fibre, the boundary word is
nontrivial in the relevant free product/free base group. Therefore, if two
non-solid companions remained, the normal-form theorem for the actual star
amalgam would inject an edge \(\mathbb Z^2\) into
\(\pi_1(S^3)=1\). If one remained and V were not a solid torus, the same
contradiction applies. The already-proved zero edge is non-solid, so there
is exactly one non-solid Q_0, and V is a solid torus.

The Q_0-filling by V cannot kill its Seifert fibre: Q_0 is
non-solid and its base is planar, so this would leave a nontrivial free
product of at least two finite cyclic cone groups. A non-fibre filling
extends the Seifert structure. Triviality of the filled sphere group
forces the capped S2 orbifold to have at most two genuine cones; as
Q_0 is non-solid, it has exactly two, and the actual sphere meridian is
a regular filling. Their coprimality follows either from the trivial
two-cone orbifold group or directly from the integral disk-base Seifert
presentation and H1(Q_0;Z)=Z: if A,C had a common
divisor, every 2x2 presentation minor would have that divisor,
leaving torsion.

Thus Q_0 is the actual exterior of a torus knot with cone orders
A,C>=2, up to the two possible chirality conventions. Put

~~~
P = AC,   L_0 = A+C,   k = P-L_0 = 2g(K_0)-1 >= 1.
~~~

The zero-edge class is the primitive preferred longitude of Q_0, up to
sign, hence a primitive core class in the complementary solid torus V.
A regular fibre in a Seifert solid torus has homology multiplicity equal to
its cone order, so the induced fibration of V has no genuine cone.
Existing cones cannot disappear under the non-fibre extensions. Therefore
the distinguished block has no handles or cones and every restored filling,
including the cap, is regular. Removing the cap's regular core from the
cone-free solid torus V is an actual T2 x I collar. Its core is isotopic to
the core K_0 of V, so in the original source

~~~
K_cap = K_0 up to knot orientation,
N_source = (actual torus collar) union Q_0.
~~~

This is a conclusion inside the original source sphere. It does not replace
the marked action or choose independent companion fillings.

### 4. Signed equations and the common collar

From \(X_0=0\), \(\chi_0=-1+1/A+1/C=-k/P\), and the Euler equation,

~~~
N(B+1) = -k.
~~~

Writing \(B=-p\) gives \(p\ge2\), \(N(p-1)=k\), and, using
\(\lvert A_*\rvert=1\),

~~~
A_*=-1,  e=Np,  n=-N,  h_*=-ell_K,
Delta=mL+p-1.                                      (4.1)
~~~

The source determinant is

~~~
det(h_*,H_0) = -N nu Delta/delta_0 < 0.
~~~

The actual torus-knot regular-fibre slope therefore has the complete
chirality alternatives

~~~
H_0 = epsilon ell_K - P lambda,  epsilon in {+1,-1},
delta_0 = N nu Delta/P.                              (4.2)
~~~

For a solid companion, Section 3 makes h_* a primitive homology
generator. The Euler equation gives X_i<0; hence the already-reviewed
edge relation fixes, rather than assumes, the sign of the inherited fibre:

~~~
H_i = -P_i h_*,
f_i M_0,i = -c_i h_*,
c_i = D_i P_i/(nu_i rs) > 0.
~~~

Substitution gives the actual individual edge equation

~~~
delta_i/N = m + (p-1)c_i.                            (4.3)
~~~

If u is the number of solid companions, t=u+1, the same actual
cable cover has a planar cone-free base with u+2 boundaries. Its Euler
equation and the actual boundary-degree partition give

~~~
D_* = mN(p-u),
delta_0 + sum_i delta_i = D_*,
nu Delta/P = m(p-2u) - (p-1) C_sum,                  (4.4)
~~~

where C_sum=sum_i c_i.

The retained companion term cannot be removed or assigned a separate
passport. The transfer on this same product, before Q_0 is glued, is

~~~
f_0 M_0,0 + sum_i f_i M_0,i = m m_M,
f_0 M_0,0 = m m_M + C_sum h_*.
~~~

Applying the actual edge map gives

~~~
pi_*(lambda) = -delta_0/(mN) m_0 + (C_sum/m - 1) h_C,
pi_*(ell_K) = -N h_C.                                (4.5)
~~~

The second identity uses the actual product collar and
ell_K=-h_*; it is a fibre statement, so a section twist cannot alter
it. Applying the same map to (4.2), and comparing the ell_0 coefficient,
gives

~~~
nu = m(P-epsilon N) - P C_sum.                       (4.6)
~~~

Eliminating the one common C_sum between (4.4) and (4.6), using
\(\Delta=mL+p-1\) and \(N(p-1)=P-L_0\), gives

~~~
nu L = P(1-2u) + epsilon(P-L_0).                      (4.7)
~~~

The collar map, retained leaves, and both chirality signs are all used in
this elimination. No transverse or Floer inequality enters.

### 5. Final contradictions

All genuine companion cone orders divide r or s. Hence
\(L=r+s\ge L_0=A+C\): if the orders divide different target orders this is
immediate; if both divide the same one, coprimality gives
\(AC\mid r\) or \(AC\mid s\), and \(A+C\le AC\le\max(r,s)<r+s\).

The left side of (4.7) is positive. For \(u\ge1\), its right side is at
most \(-P+(P-L_0)=-L_0<0\). Therefore \(u=0\) and
\(C_{\rm sum}=0\).

For epsilon=-1, (4.7) gives \(\nu L=L_0\), so \(L=L_0\) and
\(\nu=1\). But (4.6) gives \(\nu=m(P+N)>1\).

For epsilon=+1, (4.7) and (4.6) give

~~~
nu L = 2P-L_0,  nu = m(P-N).
~~~

Since \(N(p-1)=P-L_0\), \(p\ge2\) implies \(P-N\ge L_0\). Thus

~~~
nu L >= 2 L_0^2.
~~~

But \(P=AC\le L_0^2/4\), so
\(2P-L_0\le L_0^2/2-L_0<2L_0^2\), a contradiction. Both signs are
excluded.

## Checker and independent arithmetic inspection

I ran the frozen checker:

~~~
python3 .../b-nonzero-continuation/check_zero_edge.py
~~~

It exited 0 with 158208 common-collar/partition rows, 39552 sign rows,
3240 solid-zero-edge scalar rows, and exact standard-library Fraction
arithmetic. Its negative controls reject the separated positive-torus
equality when the common collar is omitted, omission of the retained term
in the partition or collar, reversal of the fibre sign, and reversal of the
chirality term. The bounded choices of A,C,m,L,u are only arithmetic
support; they are not a characteristic-zero cutoff, action realization, or
topological certificate. No transverse/Floer input is hidden in the
checker or in the proof.

## Proof-audit output

~~~
VERDICT: PASS
REVIEWED SCOPE:
  B != 0, X_j = 0, under the exact marked-cap/two-pair cable/source-action
  contract and the reviewed companion-transfer equations.
FIRST BAD BRIDGE: none within that scope.
CONDITIONAL SUFFIX THAT SURVIVES:
  the all-X_j != 0 branch and its formula for S_edge remain conditional;
  the zero-edge branch is removed at every degree in the stated scope.
UNNECESSARY DEPENDENCIES:
  none load-bearing; the transverse/Floer consumer is not used here.
NON-CLAIMS:
  no source entrance, general cable recognition, unrestricted special-
  infinity exclusion, or JC2 conclusion.
REOPENING CONDITION:
  reopen if the actual labelled action/frame or retained companion maps are
  weakened to degree-only data, or if the marked-cap/two-pair hypotheses
  change.
~~~
