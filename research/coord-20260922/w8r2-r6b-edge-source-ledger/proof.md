# R6(b) edge relation versus the original-source budget (B): dictionary and first checkpoint

- CLAIM (dictionary, D1-D5): at the smooth one-prime residue-one scope (Y smooth, Y\X=M=A1, index e), budget (B) reads
  E := sum_{x in M}(d_x-e) = mu-1-e, with mu = sum of the degrees D of ALL companion components (= |Omega|), and
  d_x-e = (n_x-1)(e-1)-mu^gen_x, so E <= (e-1)*sum_beta(n_beta-1) <= (e-1)*g(J), g(J)=c_inf/2=m g0+(m-1)(a-1)/2.
  No edge quantity X_j, delta_j, B, n enters (B) except through mu = sum D.
- DECISION: (B) + finite-delta bound + edge relation + trace bound is NOT contradictory as an integer ledger.
  First surviving tuple: the nine-sheet end itself, (m,r,s,a)=(4,3,4,23), mu=9, e=2, n=-3, S_edge=3, E_req=6 <= 45.
  (4,6) class: 121 action classes (22 (a,mu,e) cells) with mu<=6 fit (B)-counting (log); their cap/edge/trace data are not computed here.
- STATUS: dictionary AUTHOR-PROOF; nine-sheet ledger and (4,6) action counts EXACT-COMPUTATION-SCOPED (two scripts,
  independent resultant oracle). Base d718d245. No exclusion claimed.
- DEPENDS-ON: (B) = C_20260922_KELLER_GENUS_DROP_BUDGET (IPWS; Orevkov 1990 L4.2); G0 (E=0 iff all branches smooth,
  excess-cost Thm L, AP); nine-sheet control (C_20260922_SI_NINE_SHEET_END_ACTION_CONTROL); zero-edge (1.3).
- CONTROLS: nine-sheet fails at D3 (E_actual=0 != 6, s.3); C*xC pairs fail at D3 (chi(source)=0 removes the "-1");
  C3 control fails at D4 (no plane branch curve, no delta_total=g(J)); Briancon: no mate, D1 has no action;
  Henon: mu=1, no M, D2 vacuous; RK factory: source Omega != A2, fails at D3 (chi(Omega)!=1);
  Danielewski A2->Y_(ell+1): target not A2, the Euler term of D3 changes (chi(Y_(ell+1)) != 1), fails at D3.
- FIRST GAP: a realizability bound on E for curves with end J whose complement group carries the end action:
  the ledger closes the nine-sheet only through its actual singularity list (45 nodes), not through end data.

## 1. Dictionary (task item 1)

Scope: zero-edge.md s.1 contract (original smooth one-prime residue-one marked cap, two-pair end
J=C_(m,a)(T(r,s)), B=mL-Delta-1 != 0, all X_j != 0). Write Omega for the sheet set of the end action.

D1 (degree). mu = |Omega|. The lift of the companion exterior E_0 splits into components of degrees D;
mu = sum over ALL of them. The edge sum S_edge runs only over actual companions Q_j adjacent to the
distinguished cable orbit O_*, so in general mu >= sum_j D_j, with equality when every companion component
is adjacent to O_*. Nine-sheet: one companion, D=9=mu.

D2 (prime). The meridian m_1=t of J acts as one e-cycle plus mu-e fixed (retained) sheets; residue degree
one means ell_1 preserves the e-cycle. Nine-sheet: t=(0 1), e=2, seven retained sheets.

D3 (budget). With one prime of residue degree one, Z=M, sum_i m_i = e, and (B) gives
    E = mu - 1 - e = sum D - 1 - e   (the "-1" is chi(A2)=1 of the source plane).
Equivalently (Theorem Sigma, gluing-two-branch) the point defects sum to mu-M-1; not used further.

D4 (local cost, independent derivation). Let x in M lie over p, branch C_x of multiplicity n_x. Pull back
a generic line through p to the smooth germ (Y,x): a function germ with connected Milnor fibre Gamma'.
A generic nearby parallel line meets C_x in n_x transverse points; over each, Gamma' has one point of M
of ramification e and d_x-e unramified points. Riemann-Hurwitz: chi(Gamma') = d_x - n_x(e-1) = 1-mu^gen_x.
Hence d_x - e = (n_x-1)(e-1) - mu^gen_x (agrees with drop-sites (2b) and excess-cost (L4) at r_x=1).
Summing over the (birational) branches: E = (e-1)*sum_beta(n_beta-1) - sum mu^gen <= (e-1)*sum_beta(n_beta-1).
Since delta_beta >= n_beta(n_beta-1)/2 >= n_beta-1 and delta_total(C) = g(J) = c_inf/2,
    E <= (e-1) * (g(J) - delta_between_branches) <= (e-1) g(J).
This is the only upper bound the END data give: the end fixes delta_total, not its split into cusps and nodes.

D5 (edge quantities). X_j, delta_j, nu_j, B, n and S_edge are peripheral/companion data; (B) sees only
mu = |Omega| and e. So (B) can interact with the edge relation only through a lower bound on mu forced by
the edge relation, and through the actual finite singularity list of C.

## 2. Nine-sheet control (checkpoint)

Script check_nine_sheet_budget.py (log .log, exit 0):
- action data mu=9, e=2, D=(9): E_req = 9-1-2 = 6 (D3).
- gcd(p',q') = 1: every finite branch is smooth, so E_actual = 0 by G0 / D4.
- independent oracle: Res_s(P(s,t),81Q(s,t)) over GF(1000003) has degree 90 and is squarefree, so the
  curve has exactly 45 transverse double points, delta_total = 45 = g(J) = c_inf/2 (formula check: 4*3+3*22/2).
- The control therefore FAILS AT D3: mu-1-e = 6 != 0 = E_actual. This confirms the task premise:
  (B) is exactly the original-source input that the end package lacks for this curve.

But D4 shows the ledger alone does not exclude the END: any polynomial curve with the same end has
E_max = (e-1)g(J) = 45 >= 6, e.g. six ordinary cusps (n=2, cost 1 each at e=2, local image S_3) and
39 nodes would balance (B). The nine-sheet action passes the edge relation (n=6/(6-8)=-3) and the trace
bound with equality (n+e=-1=2tau(unknot)-1). Hence the combined integer ledger
    (B) + D4 bound + edge relation + n+e <= 2tau-1
has the surviving tuple (m,r,s,a;mu,e;n,S_edge;E_req) = (4,3,4,23; 9,2; -3,3; 6). Whether a curve with
end C_(4,23)(T(3,4)) and cusp budget >= 6 exists, and carries an extension of this action, is not decided.
(Parameter count only, not evidence: the special-infinity stratum of (deg p,deg q)=(12,16) has about
6 free parameters after the 18 vanishing conditions, and each cusp is one condition.)

## 3. The (4,6) class (task item 3, first check)

(m,r,s)=(2,2,3), a = 6+beta_2 odd, Delta=12-a>0, B=a-3 != 0: special members a in {1,5,7,9}, g(J)=2+(a-1)/2.
enum_46_actions.py generalizes the nine-sheet presentation (s.2 of nine-sheet-control.md: x^r=y^s=h0,
m0=xy^-1, ell0=h0 m0^-(rs); q^m=h, b=qt, m0=b^m h^-v, ell0=b^-a h^u, mu-av=1; ell1=h t^-(ma)), calibrated
by reproducing the frozen nine-sheet action exactly, and enumerates, up to conjugacy by the centralizer of t,
transitive actions with meridian type e 1^(mu-e) and residue degree one (log, exit 0, mu<=6).
- mu=e (no retained sheet) needs E=-1: excluded by D3 (this is the known mu-e>=1 of the source ledger).
- every class with mu>=e+1 found fits 0 <= E_req <= (e-1)g(J); smallest: a=9, mu=3, e=2, E_req=0
  (mu=3 is already excluded by the reviewed mu=3 theorem), then a=9, mu=4, e=2, E_req=1 (3 classes).
- NOT computed: the marked cap slope, source-sphere filling, n, S_edge, X_j and the trace bound for
  these classes. So (4,6) is undecided at this checkpoint; the counting ledger alone removes only mu=e.

## 4. Why no uniform contradiction follows from the ledger

D3-D5 separate cleanly: the edge relation and trace bound constrain peripheral data, (B) constrains
mu-1-e, and the only end-determined bound on E is (e-1)g(J), which grows with the end while every
end action found has small mu. A uniform contradiction would need either (i) a lower bound on mu from the
edge relation exceeding 1+e+(e-1)g(J), which the nine-sheet (mu=9 vs 48) refutes as an end-only statement,
or (ii) an upper bound on the realizable cusp budget sum(n_beta-1) - sum mu^gen/(e-1) for curves whose
complement group carries the given end action. (ii) is the first gap. It is a finite-complement extension
statement, not an end or counting statement; the full-source-extension packet (Nori, AP) handles the
nodal nine-sheet curve by a different route, and w8r1 shows Nori margins fail uniformly.

## 5. Non-claims and files

No R6(b) closure, no exclusion, no JC2. mu>=e+1 is not new (source ledger, nori-source-continuation s.1).
Files: proof.md; check_nine_sheet_budget.py (+.log, sha256 prefix 5e725d1d98795913);
enum_46_actions.py (+.log, sha256 prefix 77ff809274eafb1e). Each run < 60 s.
