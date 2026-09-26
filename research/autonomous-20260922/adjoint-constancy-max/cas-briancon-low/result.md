# Briançon automorphism degree test

Status: EXACT-COMPUTATION-SCOPED for nine displayed maps; the all-automorphism
observation below is AUTHOR-PROOF, not independently reviewed.
Base commit: 6e2009f43879cb7ca42826fbc6b2611b4dae53b5.
Owner: briancon_degree_descent_cas_low. No authoritative files changed.

The reviewed full all-boundary space of the Briançon polynomial is
W=K-span(1,p,h), where s=xy+1, p=xs+1,
u=p²(s²+y)−5ps/3−s/3, h=6p²s−8p+4.
It is the full geometric space, not a selected module. It has no rational
Hamiltonian mate; it contains K and fails base-field avoidance.

For ANY polynomial automorphism (X,Y), put a=deg X and b=deg Y, both at
least one. Under simultaneous source substitution,

    deg s'=a+b,
    deg p'=2a+b,
    deg u'=6a+4b,
    deg h'=5a+3b.

Indeed s'^2 dominates Y strictly; p'^2s'^2 dominates every remaining term
of u' strictly; and 6p'^2s' dominates the remaining terms of h' strictly.
Products of nonzero leading forms cannot vanish in C[x,y]. Consequently

    deg u'−deg h'=a+b>=2.

All three transported generators already belong to the C-vector space of
polynomials of total degree at most deg u'−2. Their K-independence transports
under the automorphism. Its constant nonzero Jacobian rescales the relative
volume by a constant only, so the full transported geometric coefficient
space is exactly their K-span, with the entire boundary transported.
Therefore W'=K(W' intersect C[x,y]_{<=deg u'−2}) throughout this orbit.
No coordinate change in this orbit can supply the requested falsifier.
This elementary observation does not establish constancy for other sources.

Exact replay: `python3 research/autonomous-20260922/adjoint-constancy-max/cas-briancon-low/check.py`.
It exited zero. `results.json` records each explicit simultaneous map.

| Map | degrees (u',p',h') | cutoff |
|---|---|---|
| identity / swap / affine mixed | (10,3,8) | 8 |
| X=x±y²,Y=y | (16,5,13) | 14 |
| X=x,Y=y±x² | (14,4,11) | 12 |
| X=x+y²,Y=y+(x+y²)² | (28,8,22) | 26 |
| X=x−(y−x²)²,Y=y−x² | (32,10,26) | 30 |

All coefficients were exact rationals. The independent behavioral oracle
differentiates the transformed original source and checks
3 Jac(u',p')+Jac(X,Y)(p'h'+1)=0; the reversed sign is rejected for each
map. The incorrect degree mutation deg h'=deg u'−1 is also rejected.
The largest source degree was 32. Since every generator is already below
the cutoff, neither division by u'−U nor a rational row kernel was needed.
Distinct degrees 0,deg p',deg h' make the three constant coefficient vectors
independent. The reviewed carrier makes these their unique finite-carrier
coordinates; no parameter U occurs in them.
