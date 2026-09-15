# R7 nonzero-m critical-orbit handoff

Branch: worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.
Theorem/checker commit: 1f21a3c2477d3301faf2e0ccef1de5b95e9df01b.
Status: AUTHOR PROOF, unreviewed, using Epstein arXiv:math/9902158v1,
Theorem 1 at the exact scope checked in the preceding dynamics note.

## Exact hypotheses

FULL normalized scalar GGV solution over C, c=[y^2]A=0,b!=0,m!=0,d>=3;
q(0)=m,q'(0)=0,A(0)=-m^2/4,A'(0)=b, q monic and deg A=2d.
Write q=H J_R J_S with contacts H, regular noncontacts J_R and simple-A
noncontacts J_S, each retaining full q-multiplicities. Put h=deg H,
t=deg rad H,S=rad J_S,s=deg S,u_R=deg rad J_R,nu=ord_0 T>=2.
Retain both leading roots theta^2=d/3 and every complex root location.

## New critical portrait

For f=-Z=x-1/(2xT(x^2)), each lift of a regular noncontact of multiplicity r
has critical order r-1, NOT the m=0 value 2r-1. At a simple-A noncontact:
- r>=3: critical order exactly r;
- r=2: critical order at least 3 (constant J_T term cancels);
- r=1: critical order at least 1, rising to at least 2 on
  m=3*beta*q_1. This factor is never divided away.

Let S_2 contain simple-A locations of q-multiplicity exactly two,
n_2=deg S_2. Then
 Q_J=theta(2theta-1)y^nu (J_R/rad J_R) J_S S_2 G,
 Delta_m=deg G=5h+2s-d-nu-1+u_R-n_2.
Here gcd(G,y H J_R)=1 but G MAY meet S; this records the resonant excess.
Remove the FULL N*S-supported part from G, giving G_fin, and set
 g=deg rad G_fin,
 w=# regular noncontacts with r>=2 and N(beta)!=0.
With a_bad=# contacts where Re(e-Res T)<=0, epsilon=1 for theta<0:

 2h-t+a_bad+epsilon <= w+g,
 d <= 3h+2s+t+u_R+w-nu-1-n_2-a_bad-epsilon.

## Uniform exclusion

For q=H(y)(y-beta)^j, H squarefree degree n, all H-roots contact,
beta simple-A, and all marked conditions retained:
 j<=3n-1-1_{j=2}-epsilon.
For n>=2 this excludes j>=3n at both leading roots; the negative root also
excludes j=3n-1. Number of locations n+1 is unbounded. The range
3n<=j<=5n+2 passes the older R6 degree bound but is now excluded.

Consumers: R8 mixed full residual, R7 finite-colength/Hilbert and H10.
Supersedes any attempt to transfer the m=0 critical dictionary directly
into m!=0. It does not replace the full residual or prove arbitrary emptiness.

Control correction recorded in the note: dense H1/S1 m!=0 CRT families
have u_R=d-2 and Delta_m=2, NOT 8-d. The dynamics inequality alone need
not reject them; the retained R6 bound and exact T-only test do. A draft
omission of u_R was caught before publication and has a regression guard.

Files: r7-ggv-nonzero-m-dynamics-gpt-6-astra-pro-20260915.md and
check_r7_ggv_nonzero_m_dynamics.py. 1832 PASS, 0 FAIL, 2.596 seconds.
No independent review, repository-wide gate, or terminal promotion claimed.
