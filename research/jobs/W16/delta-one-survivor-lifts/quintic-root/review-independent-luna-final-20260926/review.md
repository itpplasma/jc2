# Independent Luna review: quintic-root delta-one exclusion

VERDICT: PASS

REVIEWED SCOPE: The committed packet at base `f429fa2302bc0934ae2c9005b69f3be41d5cb8f0` proves that no single unchanged pair `P,Q` in `I=C[t,st,s^2t,s^3t+s]` can satisfy the stated full power identity, nonzero constant Jacobian, quintic leading profile, and exact degrees for any even `d>=6` and coprime `h,k>=2`. The argument is uniform in those integers; it is not a finite-prefix exclusion.

FIRST BAD BRIDGE: none found in this scope.

EVIDENCE: The full identity `B^h-lambda*A^k=z^D G` gives divisibility of `k*A_z*B-h*A*B_z` by `z^(D-1)` over `C(s)`. Its `z` degree is at most `D` because the top term cancels by `kp=hq`; hence it has only the two endpoint coefficients. Their initial coefficient has the nonzero form `-D alpha gamma x^5/beta^(h-1)`. The same `P,Q` then define the polynomial Euler vector field with `V(P)=hP`, `V(Q)=kQ` and divergence `H=h+k`.

The two membership bounds are valid in the stated, untranslated chart `u=1/s`, `c=s^3t+s`. The identity `u^3U=(hP Q_c-kQ P_c)/kappa` has polynomial right side in `u,c`; substitution of `U=A*x^5*t+b(s)` makes its first two terms polynomial and forces `deg b<=3`. Also `Z in I` because `partial_s` preserves each listed generator of `I`. Its chart constant coefficient then has polynomial first two terms, forcing `e(1/u)` to be polynomial and `e` constant. Translation `x=s-a` is only a coordinate for these polynomial formulas; it does not translate the carrier.

At any equilibrium, `V(P)=hP` and `V(Q)=kQ` force `P=Q=0`. Differentiation gives `D(P,Q)DV=diag(h,k)D(P,Q)`. The same pair has determinant `kappa!=0`, so `DV` is similar to `diag(h,k)` and every equilibrium has determinant `K=hk>0`.

When `b0=0`, the actual source line `s=a` is invariant. Its restricted equations have coefficient `(H-b1)t+e`. If `H-b1=0`, neither component can be a nonzero polynomial solution; otherwise every nonzero component is a scalar power of the shifted coordinate. If both restrictions were nonzero, coprimality gives respective degrees `h*m,k*m` for an integer `m>=1`, so both derivatives vanish at the shifted origin, contradicting the restricted Jacobian. Exactly one restriction vanishes. The Jacobian then makes the other restriction linear with nonzero slope, so the map is injective on that line. Gwozdziewicz, Theorem 1.1 (arXiv:alg-geom/9305008v1, pp. 1-2), applies over `C` to this polynomial map with constant nonzero Jacobian and yields an automorphism. That would put `s` in `C[P,Q] subset T=C[u,c]`, impossible since `s=1/u` is not a polynomial in `u,c`.

When `b0!=0`, every root of `R` is nonzero and corresponds to an affine equilibrium. Implicit differentiation gives `det DV=-R'(rho)/rho=K`, so all roots are simple. If `deg R>=3`, `R'+Kx` has degree `deg R-1` yet vanishes at every root, impossible. For degrees 0, 1, and 2, the coefficient checks exhaust all cases: degree 0 forces `r1=r2=r3=0` and then the required `r4` is `155 H^4/(18432 b0^2)!=0`; degree 2 forces `R'+Kx=0`, and its coefficient solution gives `r4=(5H^2+16K)(31H^2-16K)/(18432b0^2)!=0` using `H>0`, `K>0`, `4K<=H^2`; degree 1 forces `b1/H` into the displayed real roots and gives `K=r1^2/r0=-(2/5)(H+4b1)^2<=0`, contradicting `K>0`. The positivity and coprimality used here are exactly supplied by the integer hypotheses.

The verifier is corroborating evidence only. It symbolically checks the displayed coefficient eliminations over a rational function field and includes constructed controls; it does not establish the universal result by sampling. The uniform conclusion comes from the algebraic proof above, not a finite check.

CONDITIONAL SUFFIX THAT SURVIVES: The transverse root-count and degree-0/1/2 contradiction need only the displayed Euler-field form, the bound `deg b<=3`, constant `e`, and equilibrium determinant `hk`; they do not depend on the invariant-line injectivity theorem. The invariant-line branch is independently closed by the cited theorem under its stated hypotheses.

UNNECESSARY DEPENDENCIES: No finite-row search, genericity, or reality of the coefficients `b_i` is used. The verifier's positive/negative fixtures are not premises.

NON-CLAIMS: This does not prove that an arbitrary actual Keller pair enters this selected chart/profile, does not transfer to another ODE profile or `q>1`, and does not prove literal target-ring integrality outside the selected carrier. It does not promote the W16 or JC2 status.

REOPENING CONDITION: For a broader source conclusion, prove the exact chart/profile admission for the same actual pair, or derive and review the corresponding Euler-field and endpoint bounds for a different profile. Do not infer either from this conditional exclusion.
