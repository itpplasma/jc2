# Independent review: weighted-Jacobian collar boundary

Date: 2026-09-21
Reviewer: fresh independent proof audit
Frozen base: `75bb57826125a4f2f0a4ff333660d36b38668f21` (`main`)
Packet: `WM-75bb5782-astra`

## VERDICT

**PASS, with scope** (`PASS-WITH-SCOPE` in repository status language).

Theorem W is correct under the actual SF hypotheses it states and consumes:
one actual missing prime, a legal polynomial source coordinate with simple pole,
the AP/SF collar expansion, the reviewed codifferent and trace-kernel inputs,
and the A0 algebraic trace-image/connecting theorem. The first nonzero weighted
class has coefficient `kappa*f*c_m`, not `kappa*a*f*c_m`; lower weights below
`m-1` are polynomial exact. The localized all-index model has constant
Jacobian and reproduces the logarithmic residue, but it is not a whole-plane
polynomial Keller source because `P=x^(-a)` has a pole at `x=0`. The
`dlog(x)`/`dt/t` correction is available only after localization and exactly
cancels the logarithmic trace there.

No actual Keller source is excluded, no trace regularity is proved, and no JC2
claim follows.

## REVIEWED SCOPE

I audited the weighted divergence identity; the codifferent threshold and
Theorem W lower-weight exactness; the first-weight simple-pole formula, residue
coefficient, and connecting class; the all-index localized collar control,
finite normalization, Kummer trace, source-translation behavior, and mutation
boundaries; and the distinction between the localized source and the original
polynomial source.

The actual SF hypotheses are retained literally. Write

    R=C[P,Q] subset B=C[x,y], J(P,Q)=kappa in C*, L=Frac(B), K=Frac(R),

with finite normalization `S` and exactly one missing prime `M`. Its normal
ramification index is `a`, residue degree over the irreducible nonproper curve
`D` is `f`, and a legal source coordinate has `t=1/x` and

    y=g(t)+t^(a+1) Z,  g(t)=sum_(j=2)^a c_j t^j,
    m=min{j:c_j != 0}, 2<=m<=a.

`Z` is the actual collar polynomial with nonconstant residue at `M`. Traces in
Theorem W are unnormalized field traces; `E=Tr/mu` is used only when stated.

## FROZEN INPUTS AND HASHES

| file | Git blob | SHA-256 |
|---|---|---|
| WM `01-weighted-jacobian-collar-boundary.md` | `f7382f154e0efb597b29654df23787e937649f2b` | `902a80f2235d3c30f1cbef7e34417956dae8efbc364e1b6b05bb3a610b85907f` |
| WM `check_weighted_collar.py` | `8aede99bb989a5bc7e968670d8695c6f36312e31` | `9e5a2bca2c94d806365f275d7f0ab698af25d796674edda50731d972006cbb10` |
| WM `handoff.md` | `19b77635d995866f455633ca1e2ce8b4e5eb5fb7` | `692755d3204fc002075f16f4325c94d5db5456164eef26f59962d4b5c315eeca` |
| SF `01-collar-coefficients-and-trace-kernel.md` | `4cabcd388a4a3fdbd9ed38429c130c5f030f32c7` | `de295277dc661b42185236f77c902ef35809895ac7a98b6ceececf80740319ff` |
| SF `02-source-translation-and-target-descent.md` | `a707dd48227da593f75f647d6f9ab9c2b7675a64` | `15d132b40b44e79d610a9735240c48784a795da6dacfe2e761adb7016e16a124` |
| SF independent review | `af93cb73a9c924f8028ade54b30c38e884535d2f` | `a67282f3dfc02f514f1d796d512f6148683be8eece61a6022d307842c0dbe8be` |
| TA `01-hamiltonian-average-control.md` | `dde08b0ad57ab1eaf5562249ee23597dcca08da1` | `99dd68468155ac10f33c33eaeb60788fa8e9e070e375e9c027d3945c0e39fb96` |
| TA independent review | `5e919e717c252d2560a416f8dbf3d64d1421982d` | `2f7be742563b2a5a8d34115c8131ac1cc79e91f15ccc7e68a66facf3bc29efea` |
| CA `02-two-traces-and-pole-order.md` | `aaf17185651227e94df1f8b9e243fb4db92508ff` | `63f1ce95ac5dd8d88628f379b50a23cc56ad0efdbac5f68eb70222d5cbbb7629` |
| A0 `13-algebraic-trace-image-and-kernel-cohomology.md` | `e4b81450ba115df3bc3d39889b0341d3f64fc940` | `797910eb4cf2399c55b8409ebbac1eceb58c4a4db26438f0b6db93c0eda8c839` |
| A0 review | `c9637a48ad586630afd2cce94297b545e6e792fc` | `0de221e932c54bf5b882c58b03ca67c3a4efaafe400241753586fbbd05c26b49` |

The pre-existing unrelated worktree changes were preserved. This review does
not promote any dependency or authoritative status.

## 1. WEIGHTED JACOBIAN IDENTITY

Let `delta=partial_x`, with `y` held fixed, and let `b` be a source
polynomial. The source one-form

    lambda_b=kappa*b*dy=-b*Q_x*dP+b*P_x*dQ

satisfies `d lambda_b=b_x*dP wedge dQ`. Writing a one-form in the target
coframe and using the lifted target derivations gives

    partial_U Tr(b*P_x)+partial_V Tr(b*Q_x)=Tr(b_x).

The signs are correct: for `A=-b Q_x`, `B=b P_x`,
`d(A dU+B dV)=(B_U-A_V)dU wedge dV`, so the second term is plus. Trace
commutes with lifted derivations in the finite separable field extension.

For a general nonzero Jacobian `J`, the same calculation for `b delta` gives

    div_T(F_*(b*delta))=Tr(b_x+b*delta(J)/J).

For the Keller pair, `J=kappa` and `delta(J)=0`. Trace nondegeneracy applied
to all weights could recover `delta(J)=0`, but supplies no equation involving
`c_m` after the Keller condition is imposed.

## 2. CODIFFERENT THRESHOLD AND LOWER WEIGHTS

The collar derivation is

    delta(t)=-t^2,
    delta(Z)=sum_(j=2)^a j*c_j*t^(j-a)+(a+1)*t*Z.

The lowest term has order `m-a`. In the Gauss valuation on `C(Z)(t)`,
`partial_Z` does not lower valuation and `-t^2 partial_t` raises it by at
least one. Hence for every `h` integral at `M`,

    v_M(delta(h)) >= v_M(h)+m-a >= m-a.

In particular `v_M(P_x),v_M(Q_x)>=m-a`. For `0<=r<=m-2`,

    v_M(x^(r+1)*P_x),v_M(x^(r+1)*Q_x)
      >= m-a-r-1 >= -(a-1).

These source polynomials are regular at every retained height-one prime. The
actual different has exponent `a-1` at the sole missing prime, so they lie in
the actual codifferent `S^vee`, and their traces lie in `R`.

For `T_r=Tr(x^r)` in `R`, choose polynomial `H_r` with
`(H_r)_U=T_r/mu`, and set

    beta_r=kappa*x^(r+1)/(r+1)*dy-H_r(P,Q)*dQ.

Then `d beta_r=(x^r-T_r/mu)dP wedge dQ`, and the traced coframe form is

    theta_r=-Tr(x^(r+1)*Q_x)/(r+1)*dU
      +(Tr(x^(r+1)*P_x)/(r+1)-mu*H_r)*dV.

For `r<=m-2` both coefficients are in `R`; the form is closed by the weighted
identity and exact because `R=C[U,V]` has polynomial de Rham `H^1=0`. This
proves Theorem W(1) under the actual SF hypotheses, without setting `f=1`.

## 3. FIRST WEIGHT, RESIDUE, AND NONTRIVIAL CLASS

At `r=m-1` the same valuation estimate gives

    v_M(x^m P_x),v_M(x^m Q_x) >= -a.

Multiplication by the defining equation `d` has valuation `a`, so
`d*x^m*P_x` and `d*x^m*Q_x` are in `S`. Their traces therefore lie in `R`.
The two coefficients of `theta_(m-1)` have at most a simple pole on `D`, and
there are no other finite poles under the SF retained-prime hypotheses.

The residue calculation can be made without choosing a one-Puiseux-pair
model. The singular part of the primitive is obtained from

    kappa/m * t^(-m) d(g(t)+t^(a+1) Z).

Its terms are

    kappa/m * [sum_j j*c_j*t^(j-m-1) dt
               +(a+1)*t^(a-m) Z dt+t^(a+1-m)dZ].

The first term with `j=m` is exactly `kappa*c_m*dt/t`. All terms with
`j<m` are absent by definition of `m`, and every remaining displayed term is
regular at the collar. Thus the source residue before trace is `kappa*c_m`.

The trace multiplier is `f`, not `a*f`. If `u` is a uniformizer below the
ramified parameter, then `u` is a unit times `t^a`, so
`dt/t=du/(a*u)` up to a regular differential. The ramification trace has
`a` conjugates and cancels the `1/a`; the residual extension contributes
`f`. Consequently the target residue is

    kappa*f*c_m,

and the logarithmic term is `kappa*f*c_m*dlog(d)`. This agrees with the
reviewed SF residue computation and rules out the tempting but incorrect
coefficient `kappa*a*f*c_m`.

The primitive used here differs from the SF primitive only by the exact form

    kappa/m * d(x^m*y).

The target correction `H_(m-1)(P,Q)dQ` is regular, so the two constructions
represent the same connecting/de Rham class. Applying the A0 trace-image
statement to the zero-residue remainder gives `dG` in the localized target.
If `G` had a pole of order `q>0` along `D`, then `dG` would have order
`q+1`, contradicting the already proved simple-pole bound. Hence `G` is
regular and

    theta_(m-1)=kappa*f*c_m*dlog(d)+dG,
    [b_(m-1)]=kappa*f*c_m*eta_D != 0.

This is a precise nonzero class statement under A0's connecting hypothesis;
it is not a trace-regularity or source-exclusion theorem.

## 4. ALL-INDEX LOCALIZED COLLAR CONTROL

For `a>=2`, take arbitrary nonzero
`g(t)=sum_(j=2)^a c_j*t^j` with first index `m`, and work on

    B°=C[x,x^(-1),y],
    Z=x^(a+1)y-sum_j c_j*x^(a+1-j),
    P=x^(-a),
    Q=-kappa*Z/a.

Using `t=1/x`, one has `J(P,Q)=kappa` directly. The finite chart is
`S0=C[t,Z]` over `R=C[t^a,Z]` (with the harmless scalar change
`V=-kappa Z/a`). It is free of rank `a`, with basis
`1,t,...,t^(a-1)`. The only missing divisor is `t=0`, of normal index `a`
and residue degree one; there are no retained sheets over `U=0`.

The Kummer automorphisms `t -> zeta*t` give the trace formulas directly:

    Tr(t^r)=0                 (1<=r<=a-1),
    Tr(dt/t)=dU/U,
    Tr(kappa*x^(r+1)/(r+1)*dy)=kappa*c_(r+1)*dlog(U).

The middle formula is normalized correctly: each of the `a` conjugates has
the same `dt/t`, while `dU/U=a*dt/t`, so the trace is `dU/U`, not
`a*dU/U`. This independently reproduces the first-weight logarithmic term
for every `2<=m<=a`, including arbitrary higher coefficients.

The lifted source derivation is `delta(P)=-a*t^(a+1)`. It is not invariant
under the Kummer deck action, so it does not descend as a target derivation.
For `m=a`, the induced derivation preserves `S0` but is not locally nilpotent:

    delta^j(t)=(-1)^j*j!*t^(j+1).

For `m<a`, the displayed formula for `delta(Z)` contains a negative power of
`t`, so the derivation leaves `S0` altogether. Thus this model checks the
all-index weighted calculation while explicitly blocking the stronger
Hamiltonian/flow inference.

## 5. WHY THE MODEL IS NOT A WHOLE-PLANE KELLER EXAMPLE

The localized model is deliberately not an actual polynomial Keller pair on
`A^2`. Since `P=x^(-a)`, it has a pole along the original line `x=0`, and
`t=1/x` is not in `C[x,y]`. Its source is `G_m x A^1`, not the original
whole plane; the target fiber `U=0` is entirely omitted. Therefore it cannot
be used to infer a nonproper Keller map or to refute a whole-plane trace
theorem.

It does isolate the exact local cancellation. The uncorrected first trace is
`kappa*c_m*dU/U`. Subtracting the localized source form
`kappa*c_m*dt/t` has trace
`-kappa*c_m*dU/U`, so the logarithmic trace cancels exactly. But
`dt/t=-dx/x` has a pole at `x=0` and is not a polynomial source form. The
correction is consequently unavailable in the whole-plane source complex.

Equivalently, localization changes the relevant de Rham sequence:

    H^1_dR(C[x,x^(-1),y]) = C[dt/t]
       -> H^1_dR(R[1/U]) = C[dlog(U)],

while the localized source has `H^2=0`. The whole-plane connecting
isomorphism used by the source argument cannot be transported across this
localization. This is exactly why the control is a warning against an
overstrong all-index implication, not a counterexample to JC2.

## 6. INDEPENDENT COMPUTATION AND MUTATION CONTROLS

The packet checker was replayed with

    python3 -B research/route-A-20260921/WM-75bb5782-astra/check_weighted_collar.py

and returned `PASS_FINITE_WEIGHTED_COLLAR_CONTROL`: 1,217 exact checks under
Python 3.14.6 and SymPy 1.14.0. I also wrote a clean-room oracle that does
not import the author checker or its helper routines. It uses direct Kummer
character selectors and symbolic differentiation, and checks the Jacobian,
finite-free chart, normalized differential trace, first residue, weighted
trace for `2<=m<=a<=8`, localized cancellation, translation threshold, and
non-local-nilpotence. It returned:

    PASS_CLEAN_ROOM_WEIGHTED_COLLAR_ORACLE
    checks: 644

The clean-room oracle is at
`review-independent-20260921-75bb5782/independent_oracle.py` with SHA-256
`f7889ff6b9e61929bbc97f9fbb2bd6dd9c1cc9baa6a73caeac3adfe935cc89de`.
The mutation controls include replacing the trace normalization by `a*dU/U`,
using `a*f` for the residue, removing the first nonzero coefficient, and
pretending that `P=x^(-a)` is polynomial; each is rejected by an independent
assertion. These computations support the formulas and their scope only;
they do not certify the symbolic proof or any global source adapter.

## FIRST BAD BRIDGE

There is no invalid bridge inside the stated Theorem W and localized-control
scopes. The first open bridge after the theorem is the attempted extension
from the localized collar to an actual whole-plane Keller source, equivalently
the assertion that the logarithmic correction can be represented in the
polynomial source complex. The model explicitly shows why that assertion is
false without an additional source hypothesis.

## EVIDENCE

The residue and codifferent steps agree with the independently reviewed SF
files, including the exact `f` multiplier and the threshold `r=m-1`. The
connecting-class step is conditional precisely on A0's trace-image theorem;
the A0 review was frozen in the hash table above. The localized equations and
all-index checks were reconstructed independently, and the whole-plane
boundary failure was checked symbolically rather than inferred from the
author output.

## REPLACEMENT ARGUMENT

No repair is needed for the claimed scope. A valid stronger theorem would
need a new source-faithful argument that controls the `x=0` boundary and
forbids the localized `dt/t` correction; neither the present packet nor its
finite checker supplies that.

## CONDITIONAL SUFFIX

If the SF hypotheses, the marked cap contract, and the reviewed A0
trace-image/connecting theorem hold for an actual Keller normalization, then
Theorem W supplies the exact first nonzero weighted class and polynomial
exactness below it. Any downstream use must retain the one-prime, legal-source,
finite-normalization, and target-descent hypotheses. The localized all-index
packet may be used only as a falsification/control of proposed universal
weighted implications.

## UNNECESSARY DEPENDENCIES

The TA Hamiltonian-average packet and the CA two-trace packet are contextual
comparators, not premises of Theorem W. They were checked for scope only. No
claim about local nilpotence, global flow averaging, trace regularity, or
whole-plane polynomial extension is imported from them.

## NON-CLAIMS

This review does not prove JC2, exclude an actual nonproper Keller map, prove
uniform polar-loss bounds, or promote the WM author packet. It does not treat
the broader marked-cap contract as independently reviewed merely because the
SF/A0 dependencies are reviewed. It also does not assert that every finite
normalization has one missing prime or that every source admits the displayed
coordinate.

## REOPENING CONDITION

Reopen if the SF cap hypotheses, the residue-extension convention, the A0
connecting statement, or the localization/whole-plane source complex changes;
otherwise this review remains reusable for the frozen WM packet.
