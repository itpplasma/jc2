# Exact first-root system, with decomposability built in

Status: EXACT-SYSTEM, UNSOLVED. Scope: actual top weights (2,3), actual bottom weights (-4,-6), and the forced minimal angular common root of note 02. The functions below have NO imposed degree bounds.

Set T=w(w-1), z=2w-1, h=T*z^4. Let t,u,kappa be nonzero constants and L any constant. Let R,A,C,p,b,c,e,f be arbitrary polynomials in w. Require R(0)R(1)!=0 and the marked normalization/critical-value conditions in one-shot note 04 at 7574fda5ad0636b89e988bd2ee53bc2959aa42d2. In particular C(0),C(1) belong to {1,-1}.

Define D1=T*p, D2=T*b, D3=h*T*c and

    E3=3u*h*D1/(2t)+3u*T^2*c*b/(4t^2)
         -u*T^3*c^3/(16t^3)+(L/t)*D3,
    E4=3u*h*D2/(2t)+3u*h*T^2*c^2/(8t^2)+L*h^2,
    E5=3u*h*D3/(2t).

The actual coefficient arrays are

    F2=R^2, F1=2RA, F0=A^2+C,
    F_-1=D1, F_-2=D2, F_-3=D3, F_-4=t*h^2;

    G3=R^3, G2=3R^2 A, G1=R(3A^2+3C/2),
    G0=A^3+3CA/2+3R*D1/2,
    G_-1=T*e, G_-2=T*f, G_-3=E3,
    G_-4=E4, G_-5=E5, G_-6=u*h^3.

All other coefficients are zero. The replay verifies both negative-weight divisibility guards for every coefficient. Consequently F=sum q^i Fi and G=sum q^j Gj are literal elements of B2, and xi=F wedge G is automatically decomposable. No independent exterior-coefficient variables are introduced.

For every k=-5,-4,-3,-2,-1,0,1,2, impose the complete equation

    sum_(i=-4..2, j=-6..3, i+j=k-1)
       (i Fi dGj/dw - j dFi/dw Gj) - kappa*[k=0] = 0.   (S_k)

These are the eight remaining equations, not a necessary subset of them. Rows -9,-8,-7,-6,3,4,5,6 vanish identically from the displayed substitutions; no rows exist outside [-9,6]. The replay exports their fully expanded expressions to results/first_root_system.json. The compact machine-readable form is first-root-system.json.

The problem of solving all S_k for polynomial functions is still open in this packet. The source row is not assumed solved merely because individual coefficient constraints or Kummer exactness hold. The system retains arbitrary R,A,C and arbitrary polynomial degrees; the separate fixed-R exploratory run mentioned in README is not promoted to a universal reduction.
