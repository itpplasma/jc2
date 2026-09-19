# Independent native-pencil reference replay

19 September 2026.  This is a bounded independent replay of the fixed-source
construction in `../native_mate_pencil.py` and
`../native-mate-pencil-and-source-bridge-20260919.md`.  The repository was
fetched and checked at `c08f6584d34a7a11a6e8e36aaa8f3a0993d031cf` on `main`.
Only this directory is changed.

## Scope and first gap

**CLAIM.** For a literal QQ polynomial source P that passes an exact
submersion check, replay the claimed source-normal monomial ordering,
Jacobian-remainder matrix, cutoff `B=2D^2-D`, affine dependence on the fiber
parameter, trace-dual coefficient extraction, full-column-rank test after
deleting the constant column, and the normalized rational/polynomial outcome.

**SOURCE.** The current source-native pencil note and implementation on main;
the replay uses the same determinant-one shear convention but does not import
the author module or checker.

**INPUTS.** The QQ source and the exact submersion condition are checked for
each finite control.  The source-constant-field argument and the universal
cutoff proof remain hypotheses at this review scope; finite rank checks do not
promote them to a theorem.

**FIRST OPEN IMPLICATION.** Verify that the author’s coefficient order and
`J(P,-)` remainder map are literally the claimed map, and that the finite
cutoff is not an implementation truncation. No arithmetic or ordering
falsifier was found in the controls below. The first remaining gap is the
universal proof-level source bridge/cutoff implication, not a disagreement in
the finite matrix construction.

## Independent construction

`reference_native_pencil.py` does not import `native_mate_pencil.py`.  It

* canonicalizes QQ[x,y] input and checks `(P_x,P_y)=1` by an exact Groebner
  basis;
* chooses the first legal integer shear and forms the monic divisor
  `(P-z)/lc` in QQ[x,z][y];
* computes each `J(P,x^i y^j)` remainder by explicit monic y-long division,
  then extracts QQ[z] coefficients by the `(x^i y^j)` row order;
* cross-checks every stored column with a separate `Poly.rem` calculation,
  checks every z coefficient is affine, and checks the complete W_B row bound;
* rebuilds the constant column and verifies it is identically zero; and
* uses exact QQ(z) rank/RREF and a normalized left-null vector, then verifies
  `J(P,R)=1` after undoing the source shear.

The trace check independently divides `f(T)` by `T-y` to recover every `b_j`
and computes multiplication-matrix traces of `y^i b_j/f_y`; all tested
entries equal `delta_ij`.

## Exact replay

Command:

```text
python3 research/r30-general-polar-rules/104-native-pencil-reference/check_reference_native_pencil.py
```

Environment: Python 3.14.6, SymPy 1.14.0.  The command returned
`PASS_INDEPENDENT_SCOPED_REPLAY` in 11.3946 seconds.  The compact exact
receipt was:

```text
degree/cutoff/rows/columns/status
1/1/1/1                 POLYNOMIAL_MATE
2/6/13/12               POLYNOMIAL_MATE
2/6/13/12               POLYNOMIAL_MATE
3/15/48/44              POLYNOMIAL_MATE
3/15/48/44              RATIONAL_ONLY (z denominator)
4/28/118/109            NO_RATIONAL_MATE (dual certificate)
4/28/118/109            POLYNOMIAL_MATE
d=5 cutoff control: 45/235/219, all 219 remainders in W_B
trace-dual identities: 25
quadratic-backend common inputs: 3/3 rational-existence agreements
constant column: zero and deleted without rank change
common-power control: J(P,P^2)=0, hence not Keller
rejections: x^2+y^2, x^2+y^3 (non-submersions), one floating source
```

The seven matrix fingerprints from the replay, in case order, are:

```text
59ef1584e50aef5bc074407cf0c4f674c0d9c2d515cb63e5be736ad4c8b4bd85
fb21997be12baf7f49c7dc41ebb5caf1ee0e28acde8a84180b884bdf9a8eda1b
aa218876ed251ab48ee1afea6c645af577e1755c5f9378f3e631e77fe8bead9b
52fad9b0423a94ae19f36668c684ea3b9be7c90e95c4b9cf3519af5af1e6b6da
cd3b2716d3306841695a88051ad8639327ed686e28186f6f7ae5e96045c07380
6488433d364d8af61e26d0a2cfe9b60ab6f04e047e8c8717cce807ca649daf00
e03d2e40d42824979e089b44809b94155142e8c6f2c3c1e20b6105e089d4a02e
```

As a separate one-off agreement check (not a dependency of the reference
checker), the seven controls had `True` for source, column order, row order,
and every matrix entry when compared with the current author implementation.
This confirms literal agreement, not independent proof of the author’s
universal argument.

The quadratic comparison covers `x^2+y`, `x+x^2 y`, and
`(x+y^2)^2+y`; in each case both backends agree on rational existence and the
quadratic primitive independently verifies `J(P,R)=1`.  The `x+x^2 y` replay
has a genuine normalized z denominator, while `x+x^2 y^2` has a checked
left-null certificate with pairing one.

## Boundary

This is `EXACT-COMPUTATION-SCOPED` evidence only.  It verifies the finite
constructor, ordering, affine pencil, trace-dual identity, rank behavior, and
criterion on low-degree QQ submersions.  It does not prove the source
constant-field theorem, the valuation cutoff for every complex submersion,
universal nonvanishing of `[e_0]`, or any JC2 closure.  The common-power
shadow is deliberately non-Keller and is not fed into the Keller classifier.
