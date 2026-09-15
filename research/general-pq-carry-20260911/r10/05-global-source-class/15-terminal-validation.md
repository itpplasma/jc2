# Terminal validation for note 14

2026-09-15. The terminal invariant checker was executed after correcting the
constant sign in the standard discriminant formula for z^e-q. The correction
does not affect any valuation, degree, logarithmic derivative or local-length
statement in note 14.

Committed checker:

    check_terminal_invariant.py

Observed result with SymPy:

    PASS: 45 exact terminal-invariant controls

The controls independently verify, for the displayed finite calibration
ranges:

1. disc_z(z^e-q)=(-1)^(e(e-1)/2+e-1) e^e q^(e-1), e=2,...,8;
2. the logarithmic discriminant derivative is (e-1)dq/q;
3. the local different model has dimension e-1;
4. squares of degree <=d span every coefficient vector of degree <=2d for
   d=1,...,6, confirming the additive B16 no-go controls;
5. on z^2=1+4y, even roots descend and odd roots carry the z-character in
   six independent polynomial controls.

Together with the previously pinned 748 controls in 13, the R10-05 packet now
has 793 exact finite controls. These computations check identities and hostile
examples; they are not a finite proof of unrestricted JC2.

Evidence status remains AUTHOR PROOF pending independent review. The terminal
mathematical outcome is note 14: the original additive source-class hypothesis
is rejected and Diff(P,Q)=Omega_(N_K/K[Q]) is proved to be the exact single
global replacement invariant, vanishing exactly when the four polynomial
inverse identities hold.
