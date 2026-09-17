# R16-C0 checkpoint 5 — hostile delta review after S4

2026-09-16. Baseline controller checkpoint: `79376eb3c19144b9d9dd09cc75a1472a4f031cdc`. This review covers mathematics published after that checkpoint's S4 producer snapshot. Exact current refs are in `branch-sha-table.md`.

## R24 — later G1/D1/P3/X3/HC3 publications

### G1 arbitrary end and complete conditional consumer

Label: INDEPENDENT-PASS.

At G1 current head `908d3567363fadc37e9be13c14e543e670de2ed4`, choose a true completed uniformizer on an actual finite missing end so `x=t^-a`, `P(t^-a,Y(t,p))=p` and `Q=q0(p)+q_e(p)t^e+...`. Exact differentiation gives

    P_y Y_p=1,
    Q_t=kappa*a*t^(-a-1)Y_p.

Hence `ord(P_y)=-a-e`, `ord(Y_p)=a+e`, and the first coefficient is `e q_e/(kappa a)`. This is the finite-Q end index in the original geometric generic fibre, not projection ramification.

Label: CONDITIONAL.

G1's FE endgame is complete once FE is assumed. Geometric generic integrality and Riemann-Hurwitz give

    sum_finite(e_v-1)=n+r+2g-2.

If every finite missing end is unramified, the left side vanishes, forcing `n=1,r=1,g=0`. Thus `C(x,y)=C(P,Q)`. For a reduced rational inverse coordinate `a(P,Q)/b(P,Q)` that lies in `C[x,y]`, any nonconstant irreducible denominator factor would produce an affine divisor mapping dominantly to its target zero curve while the coprime numerator has valuation zero, contradicting polynomiality. Therefore denominators are constants. Polynomials A,B satisfy

    A(P,Q)=x, B(P,Q)=y,

and injectivity of `C[U,V] -> C[x,y]` separately gives

    P(A,B)=U, Q(A,B)=V.

Only after this inverse assembly does the generic affine fibre become `K[Q]`, eliminating unramified finite holes. The proof does not infer their absence from Riemann-Hurwitz alone.

Label: NEGATIVE-CONTROL.

G1's new Hermite/CRT polynomials realize `J(P,Q_N)=1` modulo arbitrary prescribed finite base thickenings while retaining an actual ramified end of index `e`. A coherent formal primitive exists in the completion but does not algebraize to one global polynomial mate. This rules out finite-truncation and formal-completion shortcuts.

Universal FE remains OPEN.

### D1 global boundary after the local obstruction

Label: NEGATIVE-CONTROL.

The local trace-dual model remains exact:

    O^vee=(e t^(e-1))^-1 O,
    O^vee dQ=O dt.

Thus the proposed inverse-different-to-P1-principal-part bridge is false at every ramified local branch, with no component cancellation needed.

Label: INDEPENDENT-PASS.

If `e>1`, no finite full-rank `K[[Q-a]]` lattice in the local field is stable under the normalized Hamiltonian derivation: repeated derivatives of a nonintegral character have valuations tending to minus infinity.

Label: OPEN.

The later D1 note does not construct the missing global object. The exact unproved implication is still that the integral closure B of `K[Q]` in the ORIGINAL field is derivation-stable, or admits an equivalent intrinsic finite full-rank stable lattice. If supplied, the local theorem would force zero finite different and activate the G1/degree-one/four-inverse consumer.

### P3 actual-source geometry upgraded from checkpoint-4 author scope

The full current files at `f3e71f95fe54acf27819e0e3b28585dfc9275492` were read, including the exact model, actual-source constraints, puncture audit and handoff.

Label: INDEPENDENT-PASS.

Tangent-exit theorem: given an actual polynomial Keller map with a suitable nonlinear finite-image boundary component E, choose a target coordinate tangent to its smooth image at a general unramified point. In local source coordinates the finite coordinate has the form `Q=gamma(t)+u^e` with tangent order at least two. The first forced blowup has

    a_new=e+1, m_new=e, b_new=a_new-m_new=1.

Further node blowups along E add the zero excess of E and preserve `b=1`. Thus the adapted simultaneous coordinate-zero SNC resolution can force a positive finite-contracted attachment. Local etaleness cannot exclude it.

Label: INDEPENDENT-PASS.

Finite-cluster theorem: for a connected cluster T contracted to one finite target point, with external neighbors noncontracted and hence `a=m`, subtraction of the fibre equation from adjunction gives

    M(b-1)=(-2-B_i^2+o_i+c_i)_i.

If every cluster self-intersection is at most `-2`, the right side is nonnegative and nonzero somewhere, while the connected negative-definite intersection matrix has strictly negative inverse. Therefore every integer `b_i<=0`. A positive exit requires a `(-1)` curve under these hypotheses; the exact model contains precisely such a forced leaf.

Label: INDEPENDENT-PASS.

Class-group theorem: for the finite normalization Y of `C[P,Q]` in the ORIGINAL field, Zariski Main identifies the actual Keller source `U=A2` with an open subset. If `D_i` are the missing prime divisors, localization of Weil divisors plus `Cl(A2)=0` gives generation, while a principal relation would restrict to a unit on `A2`; constant units force all coefficients zero. Hence

    Cl(Y)=direct_sum_i Z[D_i].

The localized model fails this realization condition because its source has a nonconstant unit and its missing divisor is principal.

Label: NEGATIVE-CONTROL.

The P3 explicit finite-image model itself is not a polynomial-plane Keller map; attempted plane coordinates have affine poles and the source is a cylinder/localization.

Labels: P3 universal attachment impossibility OPEN; P3 configuration exhaustion OPEN. The class-group theorem is a necessary realization constraint but does not itself produce the forbidden relation. P2's selected finite-image and `c_E>=2` guards remain intact.

### X3 all-coprime negative theorem and first surviving root

Label: INDEPENDENT-PASS.

At `afd41f02a629375e468125df7761e73b6d20ce49`, X3 independently proves that if the negative depths of an actual `B_2` pair are a,b, then `gcd(a,b)>1`. The lowest row gives common-power leading data over `C[w]`; for gcd one, the first full fixed-F coefficient would make the reciprocal of a polynomial vanishing at both marked endpoints have a rational primitive, impossible. This is the same unbounded obstruction as U4 by an independent derivation.

Label: INDEPENDENT-PASS.

Using the exact R14-X2 decoder, each line `q=0,w=0` and `q=0,w=1` is realized by actual escaping original-plane points. A coordinate restriction of degree at most one in r would give a closed affine-line component in the nonproper-value curve while the composed plane map has constant nonzero Jacobian, contradicting the cited affine-line-component theorem. Thus each coordinate has negative depth at least four. Equal depth four can be legally canceled; gcd excludes depth five. The first distinct surviving depths are `(4,6)`.

Label: INDEPENDENT-PASS.

At depths `(4,6)` the common root h has simple endpoint zeros and satisfies

    2h v'-h'v=2h,
    deg h=2 deg v.

Degree four is inconsistent with equal required endpoint derivatives; odd degree is impossible. At degree six the data are forced up to scale:

    h=w(w-1)(2w-1)^4,
    v=2w(w-1)(2w-1).

The identity is exact, and a subsequent bottom row forces additional divisibility of the next coefficient.

Label: EXACT-COMPUTATION.

The complete remaining eight weight equations are exported exactly but unsolved. No bracket-one pair results.

### HC3 current mathematics

Label: INDEPENDENT-PASS.

HC3 current core `03de20aa45f0318fdb711f45db23f8377d23c103` gives exact triangular bottom-row recurrences and excludes negative-depth families `(2,3)`, `(3,4)` and `(3,5)` without coefficient-degree caps.

Label: DUPLICATE.

The exact `(4,5)` six-row residual is no longer a live construction frontier. Current handoff `53d9a4fee3f39b298fac675f56ae61234c56ea70` correctly applies the stronger X3/U4 all-coprime theorem: an actual pair with bottom depths 4 and 5 cannot exist regardless of the remaining coefficient degrees. The prior lower-row equations and bounded `-48` certificate remain valid calculations.

Label: OPEN.

This does NOT establish U4's positive-maximal-weight JD, nor eliminate composite noncoprime negative depths such as `(4,6)`. The negative gcd theorem must not be used as positive divisibility.

## R25 — composition verdicts after the later heads

Label: OPEN.

Static U3/U4 route: the fixed-`B_2` termination consumer is valid if positive JD holds. A changing-source invariant is not additionally required if a universal STATIC plane-to-fixed-`B_2` coverage theorem is proved. Both static coverage and positive JD remain absent.

Label: OPEN.

Iterative U3/U4 route: if source/weight models change, both universal legal coverage and a common well-founded invariant remain absent.

Label: OPEN.

G1/P1 route: the complete FE consumer is now explicit, but FE is not produced; P1's finite-p residue-field structure is a distinct ramification problem.

Label: OPEN.

D1 route: the local no-stable-lattice theorem tells what a global stable normalization would imply; the global stability theorem itself is missing.

Label: OPEN.

P3/P2 route: local marking can force the contracted attachment. A terminal argument must use a global actual-source contradiction and must still establish coverage of the guarded P2 configuration class.

Label: OPEN.

HC3/U4 route: all coprime negative depths are gone, but positive JD and composite noncoprime residual types remain. JD is a desired output, not a redundant premise imposed on HC3.

Label: OPEN.

X3/X2 route: X2 decoder/collision remains passed, but X3 has not produced an actual bracket-one pair.

## Review limits

Exact current refs were fetched through the authorized GitHub connector. Supporting P1, P2, X1 and X2 exact files were re-read where used. R15-U2 and both requested one-shot heads remained unchanged. This checkpoint does not claim a new full repository gate, a complete rerun of producer scripts, or a formal proof build. Checkpoint 4's 3,231 scoped controller assertions remain recorded evidence; the new promotions above are from independent written-proof reconstruction at the stated scopes.

No main or producer branch is written. No rational control is promoted to a counterexample, and no conditional consumer is promoted to a proof.

OPEN
