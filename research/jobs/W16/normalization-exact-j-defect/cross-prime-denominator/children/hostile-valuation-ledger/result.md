# Hostile two-prime ledger for the source-open denominator

## Disposition

The reviewed exact-J, ramification/Fitting, norm/discriminant, and trace-dual
constraints admit a simultaneous **formal codimension-one assignment** in
which the source-open denominator vanishes at every actual missing prime,
the derivative values attain the trace-dual pole bound, and all signed norm
and discriminant divisors are respected. In particular, the ledger does not
force (D_b) to be a unit or yield a contradiction.

This is a compatibility witness for the recorded scalar/divisor inequalities,
not a construction of (A,R,S,P,Q), their generators, or an actual Keller
source. The source inclusion (R\subset A\subset S), actual-source open, and
all-prime coverage remain hypotheses as in the reviewed inputs. No derivative
stability of (A) or (b) is assumed.

## Carrier and exact-J inequalities retained

Keep the literal rings and fields
\[
 R=\mathbb C[P,Q]\subset S=\mathbb C[x,y],\quad
 K_0=\operatorname{Frac}(R),\quad K_{\rm source}=\operatorname{Frac}(S),
\]
with (A) the integral closure of this literal (R) in (K_{\rm source}),
and the reviewed open (X=\operatorname{Spec}(S)\subset
Y=\operatorname{Spec}(A)). Let the complete actual boundary be
\(D=M_1\cup M_2\), with distinct primes \(\mathfrak p_i=I(M_i)\), and
\(\mathfrak b=\mathfrak p_1\cap\mathfrak p_2\). Thus
\(\mathfrak b^{**}=\mathcal O_Y(-M_1-M_2)\). Keep two putative generators
\(g_1,g_2\in\mathfrak b\); at each boundary DVR their minimum order is 1,
as required by \(\mathfrak b_{\mathfrak p_i}=\mathfrak p_iA_{\mathfrak p_i}\).

For each generator use its own monic minimal equation over literal (R),
\(F_\alpha(T)\), and put
\(D_b=F_1'(g_1)F_2'(g_2)\in A\). The source-open identities require
\(F_\alpha'(g_\alpha)\delta_\epsilon(g_\alpha)\in A\) for
\(\epsilon=P,Q\), where the derivations are the exact-J derivations on
\(K_{\rm source}\). The table records those inequalities and the independent
tame-different bound on derivative values.

| actual prime | (q_i=-v_i(x)) | (e_i) | (f_i) | (v_i(g_1),v_i(g_2)) | (v_i(F'_1(g_1)),v_i(F'_2(g_2))) | (v_i(D_b)) |
|---|---:|---:|---:|---:|---:|---:|
| \(\mathfrak p_1\) | 1 | 2 | 1 | (1, 2) | (1, 0) | 1 |
| \(\mathfrak p_2\) | 2 | 3 | 1 | (1, 1) | (2, 2) | 4 |

Exact-J derivative-value ledger (orders not listed in the table below are
chosen 0 at that prime):

| actual prime | (v_i(\delta_Pg_1),v_i(\delta_Qg_1)) | (v_i(\delta_Pg_2),v_i(\delta_Qg_2)) | tame lower bound \(-(e_i-1)\) |
|---|---:|---:|---:|
| \(\mathfrak p_1\) | (-1, 0) | (0, 0) | -1 |
| \(\mathfrak p_2\) | (-2, 0) | (-2, 0) | -2 |

For every entry, \(v_i(\delta_\epsilon g_\alpha)\ge -(e_i-1)\).
Moreover, the exact monic-equation products have orders
\[
\begin{array}{c|rrrr}
 &F'_1\delta_Pg_1&F'_1\delta_Qg_1&F'_2\delta_Pg_2&F'_2\delta_Qg_2\\
\mathfrak p_1&0&1&0&0\\
\mathfrak p_2&0&2&0&2
\end{array}
\]
so every required product is in the local normalization ring. The common
denominator bounds are simultaneously
\[
 v_1(\delta_\epsilon g_\alpha)\ge-1\ge-v_1(D_b)=-1,\qquad
 v_2(\delta_\epsilon g_\alpha)\ge-2\ge-v_2(D_b)=-4.
\]
At each ramified prime one derivative of (g_1) attains the codifferent
valuation \(-(e_i-1)\), consistent with
\((A\delta_P(A)+A\delta_Q(A))_{\mathfrak p_i}=\mathfrak C_{\mathfrak p_i}\).
This retains the trace-dual allowance instead of declaring the derivatives
regular in (A).

The derivative table is compatible with one local derivation frame at each
prime. At \(\mathfrak p_1\), take completed tame coordinates
\((s,z)=(t^2,z)\), with \(\delta_P=(2t)^{-1}\partial_t\) and
\(\delta_Q=\partial_z\); the local generator orders may be represented by
\(g_1=t,g_2=t^2\), giving \(\delta_P\)-orders \((-1,0)\). At
\(\mathfrak p_2\), take \((s,z)=(t^3,z)\), with
\(\delta_P=(3t^2)^{-1}\partial_t\), \(\delta_Q=\partial_z\), and
\(g_1=t,g_2=t(1+t)\). Both generators have order one and both
\(\delta_P\)-values have order \(-2\), as required by their common leading
normal coefficient. These are local formal frames for the ledger, not global
source elements or a claimed normalization.

The Fitting divisor ledger is
\[
 d^{**}=\mathcal O_Y(-M_1-2M_2),\qquad
 v_{\mathfrak p_i}(d)=e_i-1=(1,2).
\]
Both this and \(\mathfrak b^{**}\) are supported on effective boundary
combinations, hence nonprincipal by the reviewed source-open class-group
constraint. There is no forced class cancellation. The listed (D_b) orders
are only its orders at the actual boundary; its other effective zeros are
left unassigned. The ledger does not assert that a global element with this
full divisor or the displayed global generators exists.

## Norm and discriminant at every listed prime

Take three distinct target curves \(\Gamma_0,\Gamma_1,\Gamma_2\), with
\(\Gamma_i=\pi(M_i)\), and retained zero component (H=(x=0)\) over
\(\Gamma_0\), (e_H=f_H=1\). For a degree-six extension ledger, complete
each target-divisor fiber with retained unramified primes so that the sums
\(\sum ef=6\): four additional degree-one primes over \(\Gamma_1\), three
over \(\Gamma_2\), and five over \(\Gamma_0\). These carry (v(x)=0),
and all remaining retained primes are unramified. This fiber completion is
bookkeeping only, not a claimed finite morphism.

| target curve | source-divisor terms | norm coefficient | discriminant coefficient |
|---|---|---:|---:|
| \(\Gamma_0\) | retained (H: v_H(x)=1, f_H=1) | +1 | 0 |
| \(\Gamma_1\) | missing \(M_1: q_1=1,e_1=2,f_1=1\) | -1 | +1 |
| \(\Gamma_2\) | missing \(M_2: q_2=2,e_2=3,f_2=1\) | -2 | +2 |

Thus the formulas of the actual-source norm/discriminant ledger read
\[
 \operatorname{div}_R N_{K_{\rm source}/K_0}(x)
   =[\Gamma_0]-[\Gamma_1]-2[\Gamma_2],\quad
 \Delta_\pi=[\Gamma_1]+2[\Gamma_2],
\]
and
\[
 \operatorname{div}_R(\delta_\pi/N(x))
   =2[\Gamma_1]+4[\Gamma_2]-[\Gamma_0].
\]
Since literal (R=\mathbb C[P,Q]) is factorial, for equations
\(h_i=0\) of these target curves these are realized at the level of rational
functions by
\(N(x)=h_0/(h_1h_2^2)\), \(\delta_\pi=h_1h_2^2\), and
\(\delta_\pi/N(x)=h_1^2h_2^4/h_0\). The signs and residue-degree weights
are exact; no actual-prime term is dropped. There is no polynomiality claim
for (N(x)), nor a bound at target infinity.

## Scope limit and outcome

The tables satisfy simultaneously the known codimension-one scalar
constraints: (q_i>0), (e_i\ge1), (f_i\ge1); the complete boundary
valuation of (x); exact-J derivative pole bounds; the monic-equation common
denominator inequalities; tame different/Fitting orders; trace-dual
attainment; and the signed norm/discriminant pushforward. The divisor class
constraints are kept as nonprincipality statements, not erased by assigning
\(D_b\) a unit or declaring a positive boundary combination principal.

No exact (P,Q\), ring (A\), or elements (g_\alpha,F_\alpha\) realize
these values here. In particular, valuation vectors alone do not prove that
the formal (g_1,g_2\) generate the actual radical ideal \(\mathfrak b\),
that their monic derivative orders extend to global equations over the same
literal (R\), or that the norm functions come from one finite map. The
attempt therefore falsifies only a proposed contradiction from the listed
scalar/divisor/denominator inequalities alone. It does not prove there is an
actual Keller source, and it does not prove the constraints are sufficient
for one. A source-specific relation coupling the full divisors of
\(F'_\alpha(g_\alpha)\), the generators of \(\mathfrak b\), and the target
curves would be additional input.

The first unsupported bridge remains: deducing from these inequalities that
some (D_b\) is a unit, that \(\delta_P\) or \(\delta_Q\) preserves (A) or
\(\mathfrak b\), or that a cross-prime class/divisor must vanish. None is in
the reviewed source-open, Fitting, norm/discriminant, or trace-dual ledger.
