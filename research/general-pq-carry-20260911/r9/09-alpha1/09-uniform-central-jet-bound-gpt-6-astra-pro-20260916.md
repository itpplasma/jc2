# R9-09: exact low-transverse jet bounds, uniform in the free label

Status: AUTHOR PROOF of the support lemma below, unreviewed. The proposed obstruction test is OPEN. Main provenance remains 2eee20e8262c66033c8242ba76061f175d71436d. This note does not promote any R8 claim.

## 1. All-depth support lemma

Use the actual alpha=1 notation of note 05: B>=3, a+c=B-1, e in {0,1}, PK=Ba-e, PL=Bc-1+e, m=KQ+a, n=LQ+c, R=BQ+P, P,Q>0. Every coefficient of r^i v^h in F or G satisfies Ri-Qh<=Pm or Pn, respectively. This includes the tied face monomials.

**Lemma 9.1.** A monomial of F with r degree at least a+1 has v degree at least

    h_F=e+B+ceil(P/Q).

A monomial of G with r degree at least c+1 has v degree at least

    h_G=1-e+B+ceil(P/Q).

In particular, every coefficient [v^h]F and [v^h]G with h<=B has r degree at most a and c. For F at h=0 when e=1 the bound improves to a-1; for G at h=0 when e=0 it improves to c-1.

Proof. Direct substitution gives

    Pm-Ra=-eQ, Pn-Rc=-(1-e)Q.

For i>=a+1, the F support inequality implies Qh>=R+eQ. Take ceilings; equality is possible arithmetically, so no stronger bound is presumed. The G assertion is identical. Since ceil(P/Q)>=1, the displayed thresholds exceed B. At h=0, e=1 makes i=a impossible, and similarly for G. QED.

**Corollary 9.2.** For every 0<=j<=B-1, the full coefficient [v^j]J(F,G) can be computed using only the coefficients [v^h]F,[v^h]G with h<=j+1, all having the degree bounds in Lemma 9.1. No term from a larger r-degree can enter those rows. The exact formula, for F=sum F_h(r)v^h and G=sum G_h(r)v^h, is

    [v^j]J(F,G)=sum_(h+k=j+1) (k F_h' G_k - h F_h G_k').

Proof. Direct differentiation gives the formula; it uses h,k<=j+1<=B. QED.

This is a necessary subsystem of the complete Jacobian, not a claim that a finite prefix suffices for completion. If it yields a contradiction, that contradiction is valid for the complete system. If it admits solutions, all higher rows and original descent remain necessary.

## 2. B=8 specialization without fixing Q

For B=8,a=2,c=5,e=1,P=5, every Q>=1 with 5 not dividing Q satisfies the lemma. In every row v^j with j<=7, F is quadratic in r and G is quintic in r; F_0 has degree <=1. Target translations put F_0=eta*r, and the leading face gives [r^2]F_1=x, [r^5]G_0=y with x*y!=0 and chi=-5xy.

The first radial source lifts of note 05 are bounded. Their central coefficients, derived by applying those vector fields to x*r^2*v and y*r^5, are

    [r v]F = (90/47)*x*tau,
    [r v^2]F = (45/23)*x*sigma,
    [r^4]G = (240/47)*y*tau,
    [r^4 v]G = (120/23)*y*sigma.

These are the corresponding pure first-source coefficients. To assert them as entire coefficients of an arbitrary completion also requires the complete-kernel weight exclusion and the nonlinear contraction: those ingredients are to be independently reconstructed, not inferred from the radial sector.

## 3. Prediction before the low-row calculation

PREDICTION 9.3: after keeping every allowed quadratic/quintic coefficient in the v<=7 subsystem and imposing only justified source/kernel constraints, the four r^3 v^h rows h=1,2,3,4 will yield an all-Q, all-tau B8 obstruction. Nuisance coefficients may need to be eliminated using other original low rows. No coefficient is set to zero merely because it vanished at Q=1.

FALSIFIER: a solution of the proposed reduced system with sigma!=0, or an unrestricted nuisance coefficient that cancels its alleged certificate. That falsifies the reduced obstruction, not the mission. The next repair is to add its exact missing weighted-lifting equations, including every source and kernel mode.

PREDICTION 9.4: the same jet construction is uniform in B and may expose an all-depth recurrence, but the lemma alone cannot provide it. In particular the B=3 central jets must be retained as a control: a low-degree local source lift need not obey the global top rows or polynomial descent.

NEXT EXECUTABLE STEP: construct the finite B8 jet equations by direct differentiation over exact rational coefficients, retaining all nuisance coefficients and both sigma,tau. Compare the smallest necessary subideal with the known Q=1 four-equation certificate. Then continue to the full all-depth recurrence rather than declaring fixed-B success terminal.

PERSISTENCE DECISION: FOLLOW THROUGH with this exact subsystem. If it is consistent, PIVOT to the missing full weighted equations; do not rebrand a formal or low-row solution as a polynomial completion.
