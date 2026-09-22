# Independent Luna audit: W16 degree coverage

Reviewer: Luna (independent proof audit)  
Date: 2026-09-22  
Verdict: **INDEPENDENT-PASS-WITH-SCOPE**

This audits the author packet, not W16 or JC2 as a whole.  No authoritative
file, ledger, plan, graph, commit, or remote ref was changed.

## Frozen input and dependencies

The audit was frozen at

    db742325e9aafb8d3ee9538f9d1d1e9871fe3cdf

with author-supplied core-patch digest

    6badd6ccd7712dae2b8af056bbb6ec00898f502f7f14a53cacb53af7cd4c93e9

and these recomputed core hashes:

| file | SHA-256 |
|---|---|
| `01-frontier.md` | `7baae6f866f402aae3a97f3093b3c2fd70075017a8c8330dde38f52e6e0b06af` |
| `02-result.md` | `a299f68525a4040b600017768e811ad942c99e9161bc4b374ecf77b94cf5426d` |
| `03-checkpoint.md` | `99e1b758ce77dfee64068093e0d4069a9543cd175df5a2f27a714ea51485eae1` |
| `check_controls.py` | `3ab09868c4088c711c6dc18c2db5481c3b31feb93e908c0d69544fc7a938b89d` |

The source-admission dependency was read at its recorded blobs (`02-proof.md`
`c2a2f44e0ef13b9f552980d4b1ff39bb35ad0958`, Luna review
`dda061806cd7b76e69682b3e6f1dd7413ddaa5c3`).  I read the BGV primary PDF
arXiv:2609.05746v1, printed pp. 51--54, PDF SHA-256
`814c3f2572f660a47778663384077d6357e9947f1585c1e16372f6cdbe138425`.
The proof-audit skill and repository `AGENTS.md` were read before auditing.

## Status by claim

| claim | status | scope |
|---|---|---|
| generic linear source coordinate on same admitted open | **PASS-WITH-SCOPE** | stated connected affine normal smooth partial open and BGV hypotheses |
| BGV map directions and selected carrier | **PASS-WITH-SCOPE** | chosen pole coordinate is the BGV fibration; no abstract replacement |
| beta degree reduction `deg beta < n+q` | **PASS** | after the stated linear source shear |
| pure-power leading coefficients and Laurent pole bounds | **PASS** | same source ring and `V`; no target-ring division by `u` |
| common-power face and boundary bounds | **PASS** | exact weighted Laurent statement, including zero-boundary case |
| nonlinear gap and Jacobian congruence | **PASS** | necessary obstruction under `a,b>=2` |
| explicit `(8,12)` finite-normalization control | **PASS-WITH-SCOPE** | exact hostile control, explicitly not Keller |
| supplied checker | **EXACT-COMPUTATION-SCOPED** | passed under SymPy 1.14 |
| clean-room oracle | **INDEPENDENT-PASS-WITH-SCOPE** | charts, finite identities, degrees, face, gap |

No invalid bridge was found in the conditional theorem.  The first remaining
producer is exactly the author's residual: force `u` integral over literal
`C[A,B]`, or give a lawful reduction to a reviewed class, using the full
source overlap, monomial Jacobian, and nonlinear remainders.  Composite-gcd
degree coverage remains open.

## 1. Same-source coordinates and BGV applicability

If both old source coordinates were regular on `V`, normality and the
codimension-one criterion would give `O(V)=O(X)=C[x0,y0]`; affineness would
then identify `V` with `X`, contrary to the nonempty boundary.  Hence

    q=max(-v_M(x0),-v_M(y0))>0

and a generic linear `x` has pole order `q`.  The excluded directions for the
top homogeneous parts of `P` and `Q` are finite, so a complementary linear
`y` makes both displayed fibre degrees full.  Constant target rescalings
make their leading coefficients one.  These operations preserve `S`, `R`,
`V`, `M`, and the actual normalization map.

The generic-coordinate/BGV bridge is valid, but its reason is the BGV proof,
not a claim that every rational function is a fibration.  The new `(x,y)` is
again the original polynomial coordinate system of `X`.  BGV Lemma 11.1
extends both projections to `V -> P1`; the product extension sends the
irreducible boundary to one point of `P1 x P1`.  In the proof of BGV
Theorem 11.2, the coordinate whose boundary value is infinity is the flat
affine-line fibration.  Since the chosen `x` has a pole on `M`, it is that
coordinate.  Thus

    sigma^(-1)(A1_x)=X,       sigma^*(infinity)=qM,

with the finite fibres the actual `x`-lines.  This supplies the missing map
direction for the reselected source fibration on the same `V`.

The cyclic base change `x=w^q`, its normalization, the selected component
over `M`, and the BGV bundle open remain on this actual carrier.  Locally
`1/x=r^q v` gives the normalized algebra `O_V[z]/(z^q-v)` near `M`; `z` and
its derivative are units there.  Thus the selected component is unramified
and maps isomorphically to the given `M=A1`.  The retained line `w=0` is
ramified when `q>1`, but it is not incorrectly called a global etale/free
cover.

This remains conditional on the source-admission hypotheses.  It is not a
selection theorem for every Keller pair or every missing prime.

## 2. Beta reduction and pure-power leading coefficients

If `v_M(y)=-q`, the residue `h=res_M(y/x)` satisfies
`P_d(1,h)=0`, since lower total-degree terms have larger valuation.  The
chosen `y`-leading coefficient makes this a nonzero monic polynomial over
`C`, so `h` is constant.  The shear `y -> y-lambda*x` is a linear source
automorphism, preserves the full `y`-degrees and monicity, and gives
`v_M(y)>-q`.

For the admitted transition, write `s=deg beta`.  At the generic boundary
point the distinct terms give `v_M(y)=n-s`; hence `s<n+q`.  With
`r=max(s-n,0)<q`, an `x^h y^k` term contributing to the `z^i` coefficient
has pole order at most

    q*h+r*(k-i) <= q*(d-i),

and similarly for `Q`.  This proves the Laurent coefficient bounds and does
not divide by `u` in the literal target ring.

Because `P,Q` are monic in `y`, the coefficient of `c^d` and `c^N` after
substitution is exactly `u^(nd)` and `u^(nN)`.  The determinant in the
`(c,u)` order is `q*u^(n-q-1)=q*u^(e-1)`.  The admitted normal-order identity
gives `n=q+e`, so the sign and exponent of the claimed Jacobian are correct.

## 3. First face and boundary bounds

The exact Laurent Jacobian forces a pole in a lower coefficient, hence
`eta>0`; the pole bounds give `eta<=q`.  The lowest forms are monic of
degrees `d,N` with zero constant coefficient.  If
`(d+N-1)eta=q`, their Jacobian would be the exact unit
`q*kappa*u^(-q-1)`, but `z` divides both forms and their Jacobian vanishes
at `z=0`.  Thus the inequality is strict and `J(F,G)=0`.

Weighted Euler identities give `d F G_z-N F_z G=0`.  Over `C(u)`, monicity
then yields `G^d=F^N`; unique factorization gives `F=H^a,G=H^b` with
`g=gcd(d,N)`.  The monic root coefficients lie in the Laurent ring, and
the zero coefficient of `F` makes `H(0)=0`.  The first nonzero power of `z`
gives the denominator condition on `eta`; `H=z^g` is excluded by the
attainment of the maximum in the definition of `eta`.

After `z=u^n c`, `H(u^n c,u)^a` is a polynomial termwise from `A(c,u)`.
The root itself is integral over the normal ring `C[c,u]`, hence is a
polynomial.  A surviving boundary term `c^i` has weight
`-(n+eta)i >= -eta*d`, giving

    deg_c A(c,0) <= floor(eta*d/(n+eta))
                       <= floor(q*d/(2q+e)) < d/2,

and the identical bound for `B`.  Equality in
`(n+eta)m>=eta*g` gives first-face boundary degrees `ma,mb`; strictness makes
the first face vanish at `u=0` and gives strictly smaller degrees.  This is
an exact necessary face statement, not a coprime-degree conclusion.
## 4. Nonlinear remainders and target degree descent

With `F=H^a`, `G=H^b`, both linear terms in

    J(Abar,Bbar)=J(F,B_+)+J(A_+,G)+J(A_+,B_+)

are divisible by `H^(min(a,b)-1)`.  Reduction of the exact Laurent unit
modulo this nonunit gives the stated congruence for `J(A_+,B_+)` and forces
both remainders to be nonzero.  If the sum of their first relative weights
exceeded `Delta=(d+N-1)*eta-q`, the quadratic term would have no component
at weight `-q-1`; the remaining component would still be divisible by `H`,
while the exact component is a unit.  This proves the gap inequality.  It
is only a necessary obstruction, not an integrality theorem.

The degree-descent context is lawful: if `d|N`, the vanishing top
homogeneous Jacobian gives `Q_N=lambda*P_d^(N/d)`, and the target shear
`Q -> Q-lambda*P^(N/d)` preserves `R` while lowering ordinary degree.  The
reverse case is identical.  A degree-one coordinate gives an automorphism;
otherwise neither degree divides the other and `a,b>=2`.  Reselecting the
source fibration after a target shear is legal because the shear does not
change the subring or the actual partial open.  This is not an all-degree
termination theorem.

## 5. Independent audit of the `(8,12)` hostile control

For `g0=s^3*t+s`, `P=g0^2+t`, `Q=-g0^3`, the displayed surface relations

    h^2=tj,  tg=h(j+1),  hg=j(j+1)

give the two claimed charts.  On `j+1 != 0`, `s=g/(j+1)` gives
`h=st,j=s^2t,g=s^3t+s`; on `j != 0`, `v=h/j` gives
`j=vg-1,h=v(vg-1),t=v^2(vg-1)`.  The opens cover because `j=0` implies
`j+1=1`.  They are localizations of polynomial rings with nonempty overlap,
so the surface is smooth and integral.  The source open is exactly the
complement of

    M={t=h=0,j=-1},

the `v=0` line with parameter `g`; on `v!=0` the source inverse is `s=1/v`.

With `U=g^2+t`, `W=-g^3`, `g` satisfies `g^6-W^2=0`, `t=U-g^2`, and the
relations imply `j(j+1)^2=tg^2` and `h^2=tj`.  Thus `j,h` are integral
successively, so the coordinate ring is finite over `C[U,W]`.  The source
Jacobian of `(U,W)` is

    3(s^3*t+s)^2(3s^2*t+1),

nonzero, so `U,W` are algebraically independent and the map is dominant.
The smooth finite ring with source fraction field is therefore the finite
normalization of `C[U,W]` in that field.

The boundary equation is

    W^2-U^3=-t(3g^4+3g^2t+t^2).

At the generic boundary point, `t=v^2(vg-1)` has order two and the second
factor is a unit.  Hence the generic normal index is `e=2`; the boundary map
`g -> (g^2,-g^3)` is birational.  This is a finite-normalization control,
not a Keller pair.

In `x=s+t,y=t`, both target functions are monic in `y` of total degrees
`(8,12)`.  With `x=u^(-1),Y=u^3c-u^2`, exact expansion gives leading
coefficients `u^24,u^36`, boundary `(c^2,-c^3)`, and

    J_(c,u)(A,B)=3*u*G0^2*(3*(u^(-1)-Y)^2*Y+1),
    (J/u)|_(u=0)=-6*c^2.

Thus the control reaches the sharp boundary and has genuinely nonmonomial
Jacobian.  Its Laurent first face is

    H=z*(z-u^(-1))^3,  F=H^2,  G=H^3,

with `eta=q=1`, `g=4`, `m=1`, `n=3`, and
`H_ch=c*(u^4*c-1)^3`.  The two relative gaps are three and `Delta=18`.
The derivative of `H_ch` is not a unit.  Also `A-G0^2=Y` has `c`-degree
one, whereas a nonconstant element of `C(u)[G0]` has `c`-degree divisible
by four.  Thus a common face or formal root does not by itself provide a
polynomial coordinate or target factorization.

## 6. Exact computation and clean-room oracle

The supplied checker was replayed with

    /Users/ert/code/infra/.venv/bin/python check_controls.py

and exited zero under SymPy 1.14.0.  It reported the advertised controls,
including `(8,12)`, boundary degrees `(2,3)`, `e=2`, `eta=1`, `g=4`, `m=1`,
relative gaps `(3,3)`, `Delta=18`, and rejected mutations.  The system
`/usr/bin/python3` lacks SymPy in this checkout, so the bare receipt command
is environment-dependent; this is a reproducibility note, not a mathematical
failure.

I also wrote and ran `review-luna-20260922/independent_oracle.py`.  It does
not import the author checker.  It independently checks both affine charts
and their overlap, target algebraic independence, finite integral equations,
cusp pullback and normal-order data, normalized degrees and leading
coefficients, the exact Jacobian factor, the common Laurent face and its
polynomial pullback, boundary degrees, relative gaps, and the failed
approximate-root inference.  It exited zero with `PASS-EXACT-CONTROL` under
SymPy 1.14.0.

This is an exact control replay, not an independent proof of BGV or universal
integrality.

## 7. Remaining scope and handoff

The packet's implications are sound at the stated conditional scope and
should be recorded as author mathematics with this independent review. They
do **not** establish:

* existence of an admitted smooth affine `X union M` for every Keller pair;
* coverage of every missing prime or source class;
* integrality of `u` over literal `C[A,B]`;
* elimination of the nonlinear remainder range;
* a universal composite-gcd degree theorem; or
* a Keller counterexample from the `(8,12)` control.

The next producer must preserve the same source carrier and target ring. It
must control the quadratic term at the explicit weight allowed by the gap,
or give a genuine ring-theoretic factorization with maps in the required
direction. Common-face coordinates, formal roots, rescaling by powers of
`u`, and boundary degree counts alone are insufficient.
