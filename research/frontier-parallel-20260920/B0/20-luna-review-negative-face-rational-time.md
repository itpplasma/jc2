# Independent Luna review: B0 forced face and rational-time test

20 September 2026. **PASS WITH SCOPE / SCOPED REPAIR.** This review covers
B0 packets 13 and 14 at their literal centered RNS scope. It does not promote
the RNS source reduction, prove a finite spectral orbit, or close B0/JC2.

Frozen repository base: `772d0e4f6b662eb4f5d3a6bc957b929908cc25bc`.
The reviewed packet hashes are:

    research/frontier-parallel-20260920/B0/13-forced-negative-potential-and-dominant-face-slice.md
      f25a05899e0746a5ebca1cba474d165de976d090e70e461d1cdc393e9d722e95
    research/frontier-parallel-20260920/B0/14-negative-face-resonance-budget-and-exact-time-test.md
      b71d72e5953e8269454326591bf3d816dfbd470da2497a836fd2bc2b55457bda

The independent exact controls are in
`research/frontier-parallel-20260920/B0/check_negative_face_rational_time.py`
(SHA-256
`a83e5a0e603f5f8ec6414c19b84be849a76caa0841bf33204c3a28c658dfb479`).

    PYTHONDONTWRITEBYTECODE=1 python3 research/frontier-parallel-20260920/B0/check_negative_face_rational_time.py
    PASS: independent B0 negative-face rational-time controls

## Packet 13: source-forced negative face

The canonical one-form gives a polynomial potential `S` and

    X = (rP Q_y-sQ P_y)partial_x-(rP Q_x-sQ P_x)partial_y
      = Cx partial_x-J(S,-),
    X(P)=rP, X(Q)=sQ.

The affine-linear case is correctly separated: if `deg S<=2`, the linear
parts of `P,Q` form coordinates and the coprime eigenvalue equations force
both eigenfunctions to be linear, contradicting the literal RNS degrees.
For higher degree, the top ordinary homogeneous equation places `S_e` in
the kernel of `J(H^r,-)`. Since `H=M^d`, the polynomial kernel is `C[M]`,
not merely `C[H]`; homogeneity then gives one nonconstant power `gamma M^ell`.

For the angular degree

    n(x^i y^j)=(pj-qi)/(p-q),

the Hamiltonian of a level-zero term lowers degree by exactly one, while all
positive levels lower it by strictly less than one and `Cx partial_x` has
shift zero. The displayed falling-factor formula for the lowest term of
`X^k f` follows by induction. Its nonzero coefficient for a negative lowest
degree excludes a finite constant-coefficient `X`-annihilator. Applying this
to the eigenfunctions `P,Q` forces a negative angular monomial in `S`; the
missing linear source variable then contradicts `J(P,Q)(0,0)=1` if no such
monomial existed. The argument uses the same centered pair and allows
arbitrary positive-angular tails.

For a strictly lower face `h`, the finite target space `E_N` is killed by
the exact polynomial `chi_N(X)`, where `N=2D-2` and `D=max(deg P,deg Q)`.
The associated-graded dimension argument is valid: an adapted basis supplies
`(N+1)(N+2)/2` independent initial forms of ordinary degree at most `ND`,
whereas a nonzero polynomial derivation has at most `ND+1` invariants of
that degree (restriction to a noncharacteristic affine line is injective on
the invariant ring). The inequality is `D-1>0`. Hence one leading form is
non-invariant and the finite `chi_N` relation forces a later nilpotent
iterate of its lowest Hamiltonian symbol.

Taking consecutive iterates gives `delta g=k`, `delta k=0` and
`J(h,-g/k)=1`. The Euler contraction identity

    rho*h*dk = tau*k*dh

forces every irreducible factor of `k` to divide `h`; for the applied face
`rho<0`, the resulting time lies in `C[x,y,1/h]`. The note correctly does
not promote this to local nilpotence of the full source derivation.

## Packet 14: exact character and resonance analysis

For `p<q`, `D=pb-qa>0`, and

    h=x^a y^b f(T), T=x^p y^q,

the field calculation is correct. Choosing `pz-qv=1` gives
`C(x,y)=C(T,Z)` and
`Z^D=h/(T^m f(T))`; the `h`-adic valuation proves the cyclic extension has
degree `D`, including proper-power faces. Character averaging of a rational
time selects the `xy` eigenspace and yields the scalar ODE

    T B' + (rho+lambda*T*f'/f)B = 1,

with decoder `R=-xy B/(D h)`. Direct differentiation confirms the sign and
Jacobian normalization. The specialization from `C(h)(T)` to `C(T)` is a
linear-system rank argument over the constant field, after the pole support
has been bounded.

The pole audit is complete at ordinary finite points, `T=0`, repeated
nonzero roots, and infinity. A pole can occur only at a positive integral
resonance; regular nonzero roots are forced to be simple zeros with the
stated derivative. The value at infinity fixes the leading coefficient, so
`B=A/V`, `deg A<=L`, and every nonresonant root contributes a required zero.
Clearing denominators gives the literal linear polynomial identity (10), so
the finite test is stronger than the inequality `N_nr<=L`.

The independent checker replays both exact decoders, the nonresonant
two-root inconsistency, the resonant two-root solution, and the lowest-face
escape formula. It also checks the signs by evaluating the Jacobian in the
original `x,y` variables. The controls are deliberately face controls, not
polynomial Keller pairs.

## Scoped repair and first open bridge

Packet 13's opening contract originally said every dominant face has a time
whose poles lie on `h=0`. The proof establishes that localization only when
`rho!=0`; the forced RNS face has `rho<0`, so the consumer is unaffected. The
contract is now repaired to state the conditional pole claim explicitly.

The reviewed result therefore proves, at scope:

* a centered literal RNS Keller pair has a negative canonical-potential face;
* every strictly dominant face has a rational Hamiltonian time, and the
  forced negative face has one in `C[x,y,1/h]`;
* the face time is characterized by a finite exact resonance/polynomial test.

The first unsupported bridge is unchanged: resonant and monomial faces can
pass the test, and no argument here excludes their complete higher-row
continuations or forces a finite `X`-orbit. The packet also does not create
the upstream RNS rectangle/corner/source adapter; any application must retain
those hypotheses literally. Thus B0 remains open and the scope is
`INDEPENDENT-PASS-WITH-SCOPE / SCOPED REPAIR`, not a universal JC2 result.
