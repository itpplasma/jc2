# Both native endpoint completions admit bracket-one solutions

REPAIR / genuine source-adapter narrowing; author proof, fresh independent
Luna review and controller promotion required. Consumer:
`POISSON_CANDIDATE_ADMISSION`. No candidate admission or global mate is claimed.

## Claim and scope

Put

\[
B=\mathbb C[q,r,w]/(w^2-w-q^2r),\qquad T=w(w-1),
\]

with `{q,w}=q²`, `{q,r}=2w−1`, `{w,r}=2qr`. Let

\[
F=\lambda rw^2+q^3A^3+q^2A^2B_1+qAC+E,
\quad A=w-v,\quad B_1=aw+b,
\]

where `deg C<=2`, `deg E<=3`, and `λvC(0) != 0`. There is a single
`Ghat` in the native q-adic completion of B with `{F,Ghat}=1`. For every
integer `N>=1` there is an actual finite `G_N in B` such that

\[
\{F,G_N\}-1\in q^N B.
\]

The choices can satisfy `G_(N+1)-G_N in q^(N+1)B`. Each finite lift obeys
all literal negative-Laurent divisibility conditions at both endpoints.
These facts do not imply a finite exact native mate or a global Laurent
solution with polynomial w coefficients and bounded lower q support.

TERMINAL LOCAL CLAIM: the preceding universal quantified statement.
ESTABLISHED INPUT: only the stated ring, tensor, and cubic family.
FIRST GLOBAL GAP: algebraizing this completion element into one finite native
element; even rearrangement in a bounded-below global Laurent carrier is absent.
FALSIFIER: a failed branch recurrence, CRT lift, continuity estimate, or native
divisibility argument. FORBIDDEN INFERENCE: finite native jets imply a mate.
CHECK: the proof below, plus a bounded native-ring oracle independent of the
branch derivation formulas. No author no-go theorem is used in this proof.

## Exact carrier and continuity

The monic relation gives the free module
`B=C[q,r] + w C[q,r]`. Consequently its completion is
`R + wR`, where `R=C[r][[q]]`. Define

\[
s=(1+4q^2r)^{1/2},\qquad w_0=(1-s)/2,\qquad w_1=(1+s)/2.
\]

All coefficients belong to C[r], and `s` is a unit with constant term 1.
Since `(w-w_0)(w-w_1)=w²-w-q²r`, evaluation is an isomorphism

\[
\widehat B\longrightarrow R\times R,\qquad
U\longmapsto(U(q,r,w_0),U(q,r,w_1)).
\]

This retains both boundary components of the same native ring. For any
`u_0,u_1 in R`, its inverse is the literal expression

\[
U=\frac{w_1u_0-w_0u_1}{s}
       +w\frac{u_1-u_0}{s}.
\]

The derivation `D={F,-}` satisfies `D(q^k B) subset q^(k-1)B` for `k>=1`.
Thus it extends continuously to the completion despite not preserving the
individual ideals `(q^k)`. No derivation or Poisson bracket on `B/(q^k)`
is asserted. On branch i it takes the form

\[
D_i=a_i\partial_r+b_i\partial_q,
\quad a_i=(2w_i-1)\partial_q F_i,
\quad b_i=-(2w_i-1)\partial_r F_i,
\quad F_i=F(q,r,w_i).
\]

The partial derivatives here are taken after branch substitution. The
formula follows from `{q,r}=2w_i-1` and the Leibniz rule. It agrees on w_i
because implicit differentiation of its defining equation gives
`(2w_i-1)dw_i=2qr dq+q² dr`.

## Universal polynomial-coefficient recurrences

At branch 0, `w_0=-q²r+O(q^4)` and therefore

\[
F_0=E(0)-vC(0)q+O(q^2),\qquad
a_0=c+O(q),\quad c=vC(0)\ne0,\quad b_0=O(q^2).
\]

The last estimate is essential: the first two displayed coefficients of
F_0 are independent of r, so `partial_r F_0=O(q²)`. Write the unknown as
`u_0=sum_(n>=0) q^n g_n(r)`. Inductively let

\[
H_n=[q^n]D_0\left(\sum_{j<n}q^j g_j\right),\qquad
g_n(r)=\int_0^r\frac{\delta_{n0}-H_n(t)}{c}\,dt.
\]

Here `H_n` is polynomial in r. The omitted unknown term contributes exactly
`c g_n'` at order n; its b-term has order at least n+1. Thus induction
proves `D_0 u_0=1` as an exact formal identity with all `g_n in C[r]`.
In particular `g_0=r/(vC(0))`. Integrating polynomials is legitimate over
characteristic zero. The zero integration constants are a chosen normalization.

At branch 1, `w_1=1+q²r+O(q^4)` and

\[
F_1=\lambda r+E(1)+(1-v)C(1)q+O(q^2),\qquad
b_1=-\lambda+O(q),\quad a_1=(1-v)C(1)+O(q).
\]

Choose any polynomial initial coefficient `h_0(r)`; choose zero here. Given
`h_0,...,h_n`, set

\[
K_n=[q^n]D_1\left(\sum_{j=0}^n q^j h_j\right),\qquad
h_{n+1}=\frac{\delta_{n0}-K_n}{-\lambda(n+1)}.
\]

The new term contributes `-λ(n+1)h_(n+1)` at order n, with all its other
contributions of higher order. Hence every h_n is polynomial in r and
`D_1 u_1=1` exactly; for the chosen initialization, `h_1=-1/λ`.
This requires no restriction on v relative to 1, or on C(1).

Applying the inverse CRT formula to these two solutions constructs the
claimed single `Ghat`. There is no independent choice of global mate for
the two endpoint components.

## Common finite native lifts and literal Laurent membership

Write `Ghat=alpha+w beta` in the free module above. Truncate alpha and beta
through q-degree N to define `G_N`. It is a finite polynomial in q,r,w,
and `Ghat-G_N in q^(N+1)Bhat`. Continuity gives
`D G_N-1 in q^N Bhat`. Since the free-module description implies
`B intersection q^N Bhat=q^N B`, this is the asserted native congruence.
The same truncations give the stated compatible sequence.

The embedding `B -> C[q,q^(-1),w]` sends `r` to `T/q²`. A monomial of the
finite representative, `q^k r^d w^e` with k,d>=0 and e=0 or 1, becomes
`q^(k-2d) T^d w^e`. For a negative Laurent exponent `j=k-2d`, one has
`d>=ceil(-j/2)`. Every coefficient of q^j is therefore divisible by
`T^ceil(-j/2)`, simultaneously at w=0 and w=1, after summing like exponents.
Conversely any finite Laurent polynomial obeying those divisibilities is
native: replace each `q^j T^d` by `q^(j+2d) r^d` with
`d=max(0,ceil(-j/2))`. Thus the membership check is literal, not merely
an endpoint heuristic.

## First global gap and nonclaims

The map `r -> T/q²` does not extend continuously from Bhat to
`C[w]((q))`. Coefficients of higher q powers in C[r][[q]] can have increasing
r degree; substitution can give unbounded negative q exponents or infinitely
many summands in one Laurent coefficient. For example
`sum_(n>=0) q^n r^n` would become `sum_(n>=0) q^(-n)T^n`, which has no
bounded lower q exponent in that carrier. This example illustrates the
carrier issue, rather than proving any particular growth for the constructed
solution.

The result proves that all finite native endpoint jets can pass, with one
common representative at every order. It does not assert compatibility with
specified cubic residue classes at q=infinity, their collapse, any finite
Laurent/native exact mate, critical-freeness, rational-fiber exactness,
decoder admission, or a statement about unrestricted JC2. Conditional on an
independently proved global no-mate theorem, this completion solution must
fail that theorem's global carrier/termination hypothesis; there is no conflict.

NEXT DISTINCT ACTION: independently review the recurrences, order loss,
and CRT-to-native lift; combine only as a scope warning with the separate
global bottom-descent obstruction. Do not extend a finite jet cutoff.

## Exact finite controls and provenance

`certificate.py` uses QQ, variable order q,r,w, and the monic native relation,
with no localization or saturation. It sets λ=1,v=2,B_1=w+1,C=w²+w+1,
E=w³+2w. It constructs G_4 from the local recurrences, then checks its
bracket using the original three-generator Poisson tensor and polynomial
reduction, independently of the branch operator used to construct it.

The native residual vanishes modulo q^4. The zero mate, added-r mutation,
and reversed bracket sign are rejected. Omitting the extra q^4 coefficient
leaves the nonzero residual
`q³ w (4r^4-37r³+16r²-12)/2` modulo q^4, detecting the precise order loss.
All actual Laurent rows j=-5,...,4 pass literal T-divisibility. These bounded
controls support the algebra; the universal proof is the argument above.

Run: `python3 research/jobs/POISSON/cubic-residue-defects/bottom-source-coupling/astra-ultra-wave-20260926/certificate.py`.
Runtime was below one second; SymPy 1.14.0. Full finite witness and controls
are in `certificate.json`. `freeze.json` records the exact base, input and
output hashes, and an uncommitted worktree patch digest. No shared state,
rules, staging, commits, pushes, or protected hosts were touched.
