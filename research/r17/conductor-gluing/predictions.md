# Additional predictions, recorded before execution

E5 (17 September 2026). Strengthen E3 using h=y^4-x*y^2+1,
P=y^2 and q=h/(2*y^3) on y!=0. Predict J=1, finite etale degree two
onto p!=0, and a conductor component h=0 finite over the entire x-line.
Its normalization is C[y,y^-1], x=y^2+y^-2, involution y->-y.
Predict the antisymmetric chord action a=4*x*y-(8/3)*y^3 satisfies
da=2*y*dx=- (z-y) dx with z=-y. This tests the added action obstruction,
not a polynomial-plane counterexample.

E6. For every N>=1 put S_N(t)=sum_{k=0}^{N-1} binom(k+2,2)*t^k,
q_N=h*y^3*(x-y^2)^3*S_N(h)/2 + y*h^(N+1), P=y^2.
Predict: q_N is polynomial; q_N,y(x,0)=1, so Omega(A/B_N)=0;
h is an exact multiplicity-one conductor factor; J(P,q_N)-1 is divisible
by h^N; but J(P,q_N)(x,0)=0, so no q_N is a Keller mate.
The algebraic proof for all N uses y^2*(x-y^2)=1-h and the truncated
binomial identity (1-t)^3*S_N(t)=1 mod t^N. Finite checks are calibration.

E7. For polynomial P,Q with J=kappa, the polynomial chord action
G(x,z)-G(x,y), G_y=Q*P_y, should satisfy d(action)=-kappa*(z-y)*dx
on their actual equal-x collision scheme. Derive before using. E5 is a
falsifier of concluding impossibility from exact action plus antiunit chord,
even when the collision curve is finite over x.
