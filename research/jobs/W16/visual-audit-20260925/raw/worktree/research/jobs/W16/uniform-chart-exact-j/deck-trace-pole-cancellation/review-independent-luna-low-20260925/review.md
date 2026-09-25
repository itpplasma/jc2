VERDICT: PASS
REVIEWED SCOPE: The trace, valuation, and differential identities in `result.md`, conditional on the specified common source frame `K_s=C(x,y)`, `E=K_s(z)`, `z^L=x` and its retained source divisor `z=0`. I also checked the frame conventions against the cited common-frame result. This review does not audit that result's geometric source-admission theorem.
FIRST BAD BRIDGE: none

EVIDENCE:

1. Since `x` is a polynomial coordinate, `T^L-x` is Eisenstein at `(x)` in `C[x,y]`; hence `[E:K_s]=L`, and the extension is Galois with automorphisms `z -> epsilon z` for `epsilon in mu_L`. For an integer `a`, the trace is
   `z^(-a) sum_epsilon epsilon^(-a)`. The character sum is zero unless `L|a`, and is `L` otherwise. If `a=L b`, then `z^(-a)=x^(-b)`, giving exactly `L*x^(-a/L)`.

2. The frozen frame gives `r_i=L/q_i`, `w_i=z^(r_i)`, and `u_i=w_i^(-1)=z^(-r_i)`. For `q_i>1`, `0<r_i<L`, so the character is nontrivial, `Tr_(E/K_s)(u_i)=0`, and `ord_(z=0)(u_i)=-r_i`. Also `u_i` is not in `K_s`: it is not fixed by the full deck group. For `q_i=1`, `r_i=L`, hence `w_i=z^L=x` and `u_i=1/x`; its trace is `L/x`, and its order at `z=0` is `-L`. Thus the chart reciprocal is generally `z^(-L/q_i)`, while `1/x=z^(-L)`; they coincide only for `q_i=1`. For `q_i>1`, `u_i^q_i=1/x` is in `K_s`, but `u_i` lies in the cover field `E`, not the source field `K_s`.

3. Pulling back the source polynomials gives `P(z^L,y),Q(z^L,y)`. The chain rule yields
   `dP=L*z^(L-1)*P_x dz+P_y dy`,
   `dQ=L*z^(L-1)*Q_x dz+Q_y dy`.
   Their wedge is `L*z^(L-1)*(P_x Q_y-P_y Q_x) dz wedge dy = L*kappa*z^(L-1) dz wedge dy`, with the stated sign/order. Dividing by `x=z^L` gives the displayed `dz/z` and `dy/z^L` terms. The pullbacks and `x` are deck invariant, so both rational differential forms are invariant; explicitly, `dz/z` and `dy/z^L` are invariant.

4. Evaluating the exact polynomial Jacobian identity at `x=0` shows that simultaneous identities `P_y(0,y)=0` and `Q_y(0,y)=0` would force `(P_x Q_y-P_y Q_x)(0,y)=0`, contradicting the nonzero constant `kappa`. Therefore at least one of `P_y(0,y),Q_y(0,y)` is a nonzero polynomial. Its corresponding coefficient `P_y(z^L,y)/z^L` or `Q_y(z^L,y)/z^L` has order exactly `-L` along `z=0` (over the generic point in `y`); the other coefficient may have higher order. This proves the stated pairwise noncancellation of the retained dy principal parts, not nonvanishing of each one separately.

5. In `P=x,Q=y`, the exact identities specialize to `dP/x=L dz/z`, `dQ/x=dy/z^L`; this checks the signs, exponent, and trace/pole distinction. It is only the stated trace algebra control. No missing-prime chart admission follows from this example.

REPLACEMENT ARGUMENT: none
CONDITIONAL SUFFIX THAT SURVIVES: The complete trace and principal-part calculation survives under the stated common-frame hypotheses. It shows that trace cancellation can coexist with a pole of the individual reciprocal, and exact `J` prevents both dy coefficients from losing their order-`L` principal part. It gives no trace-based integrality conclusion and no W16 conclusion.
UNNECESSARY DEPENDENCIES: The all-chart intersection and chart-covering conclusions are not needed for these field-theoretic identities. The common-frame result is needed only to interpret each `q_i` and `u_i` in the same Kummer extension and to identify `z=0` as the retained source divisor.
NON-CLAIMS: No integrality of `u_i` or `1/x`; no source-wide chart admission; no identification of `K_source` with `K_cover` when `q_i>1`; no inference from the `P=x,Q=y` control to an admitted W16 source; and no W16 contradiction, inverse, or JC2 result.
REOPENING CONDITION: Any stronger trace-based integrality claim needs an additional argument that controls the individual valuation at `z=0` or proves the reciprocal belongs to the source field/ring; trace regularity alone cannot do so. Any W16 claim additionally needs an admitted actual Keller source and a source-side implication not supplied by this calculation.
