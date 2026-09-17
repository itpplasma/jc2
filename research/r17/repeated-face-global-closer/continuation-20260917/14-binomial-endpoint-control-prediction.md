# All-r endpoint control: prediction before symbolic replay

17 September 2026. NEGATIVE-CONTROL prediction; terminal OPEN. This extends the slope-one test of note 12. It is not a claim about every coprime (r,s), and not a claimed new classification of critical-point-free polynomials.

Fix integers r>=2,m>=1,k>=1, alpha in C*, and define

    s=r*m+1, d=(m+1)*k, a=(r+s)*k,
    C=z-alpha, h=t^(-d)*C,
    p=C^r+t^a,
    q=sum_(j=0)^m binom(s/r,j)*C^(s-r*j)*t^(a*j).

Prediction: after P=t^(-rd)p and Q=t^(-sd)q and the literal substitution t=1/y,z=xy, one has

    P=[y^d(xy-alpha)]^r+y^(-k),
    Q=sum_(j=0)^m binom(s/r,j)*y^(sd-a*j)*(xy-alpha)^(s-r*j),
    J(P,Q)=k*binom(s/r,m) !=0.

Q should be an actual polynomial: its smallest y-prefactor exponent is k. P should violate original polynomiality at exactly one chart monomial, (i,j)=(a,0), exceeding the permitted inequality i<=rd+j by k. Both p and q are finite polynomial t-series. The complete log-chart bracket is predicted to have only its inhomogeneous endpoint at N=(r+s)d=a(m+1), despite the repeated leading face.

The normalized binomial derivative identity to test is

    r*C^(r-1)*q_w-q_C=-binom(s/r,m)*w^m,

where q(C,w)=sum_(j=0)^m binom(s/r,j)C^(s-rj)w^j. It is polynomial because s-rm=1. This should prove the whole bracket for every r,m,k, rather than extrapolating sample values.

For k=1 the polynomial Q is additionally predicted to have no affine critical point: away from y=0 the exact rational mate P is regular and has nonzero bracket; on y=0, Q_y=-alpha*binom(s/r,m)!=0. Q nevertheless has no polynomial mate by the already-ingested exchanged U2 source-line theorem, since Q(x,0)=0 and deg_x Q>0. This is a control of the inference, not a new family-exclusion campaign.

FALSIFIER: any failed exact native bracket, surviving chart coefficient outside the Q membership inequalities, vanished scalar, wrong endpoint index/sign, or finite critical point of Q for k=1. No rational P is to be called a polynomial Keller component. All-row corrected poles will be compared with the literal original polynomial Q before any global claim.

STOP-LIST TEST: this control addresses exactly failed shapes 1,2,3,13,14,15: rational descent, chart descent, finite-prefix extrapolation, corrected-series poles, special-(2,3) extrapolation, and common leading powers without all native polynomiality. It does not refute an argument retaining both original polynomial components, both native support wedges and every equation. Its exponents s=rm+1 are an explicit family, not arbitrary coprime r,s.

OPEN
