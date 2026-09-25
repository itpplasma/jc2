# Common-root gap: exact second-Wronskian compression

25 September 2026. First-pass discovery; not independently reviewed.

## Scope and outcome

Work over C[s] with the marked coordinate s, the unchanged selected carrier,
even d>=4, coprime h,k>=2, p=dh, q=dk, D=p+q-2,
S=sigma*(s-a)^3*(s-b), rho=gamma*S^(d/2), a!=b, and nonzero scalars.
Use the normalized finite arrays and all R/J/H rows of the parent packet.
The reviewed D+1 consequence is T=S*A1/A0 in C[s].

**Outcome: a reusable exact compression, with the requested elimination
still blocked.** The common-root gap and full finite arrays force a second
Wronskian with exactly three possible coefficients. All but its constant-in-t
coefficient are determined. This reduces the remaining Jacobian conditions
to two polynomial eigenfunction equations. It does not force additional
root divisibility, prove a contradiction, or construct a supported control.
In particular the five-or-more zero coefficients of the two formal powers
are not an independent existence argument.

## Exact calculation

Retain the reviewed notation

    N=h*A*B_z-k*B*A_z=z^(D-1)*(n0+n1*z),
    n0=D*delta*S,
    n1=delta*((D+1)*S*Z+(D/p)*T),
    Z=eta/(sigma*(b-a)*(s-a)^2), eta=-2*kappa/(delta*d).

Define C=h*A*B_s-k*B*A_s. The full power relation implies ord_z C>=D:
with V=(B^h-A^k)/A^k, one has C=A*B*V_s/(1+V). Differentiation
in s preserves z-order. Finite support gives deg_z C<=p+q=D+2.
Consequently, exactly (not modulo a truncation),

    C=z^D*(c0+c1*z+c2*z^2),  ci in C[s].

There is no cancellation assumption on the bottom array coefficients.
In fact c2=h*A_p*B_q'-k*B_q*A_p'. It must be formed from the same arrays.

The parent R and J equations imply the original Jacobian J(P,Q)=kappa:
J(P,W)=h*Q^(h-1)*J(P,Q), and cancellation is valid in the domain C[s,t].
Here P=t^p*A(s,1/t), Q=t^q*B(s,1/t).
Writing K=A_s*B_z-A_z*B_s gives the two exact identities

    N_s-C_z=(h+k)*K,
    -d*C-z*K=kappa*z^(D+1).

The second follows by directly substituting P and Q into their Jacobian.
Eliminating K yields

    z*N_s-z*C_z+(D+2)*C=-(h+k)*kappa*z^(D+1).

Comparing its only possibly nonzero coefficients proves

    c0=-n0'/2,
    c1=-n1'-(h+k)*kappa.

The coefficient c2 cancels identically. No equation c2=0 follows here.
This cancellation is why the bottom endpoint cannot be dropped.

For an independent sign check, P=s,Q=t,kappa=1 gives
h*P*Q_t-k*Q*P_t=h*s and h*P*Q_s-k*Q*P_s=-k*t.
Taking n0=0,n1=-h*s gives c1=h-(h+k)=-k, as required.
This checks the general identity's sign; it is not a [3,1] control.

## Equivalent polynomial eigenfunction constraints

Put

    U=-n0*t-n1,
    V=-n0'/2*t^2+(-n1'-(h+k)*kappa)*t+c2,
    X=U*partial_s-V*partial_t.

Every full supported solution satisfies, exactly in C[s,t],

    X(P)=h*kappa*P,       X(Q)=k*kappa*Q.             (E)

Indeed U=h*P*Q_t-k*Q*P_t and V=h*P*Q_s-k*Q*P_s;
expanding X(P), X(Q) gives the stated equations. The divergence of X is
(h+k)*kappa, consistent with these eigenvalues and a constant Jacobian.
Neither E nor this divergence identity alone supplies J(P,Q)=kappa.
Conversely, if J(P,Q)=kappa and E hold, the coefficient matrix of the two
equations is invertible over C[s,t], and it recovers these same U,V.

Thus a precise remaining finite problem is to find or exclude polynomial
P,Q with the prescribed degrees and leading coefficients, the literal H
membership conditions, the delayed power order D and nonzero G0, and
J(P,Q)=kappa, whose associated X has the displayed coefficients.
The common-root gap remains enforced through the complete power identity;
none of its equations has been replaced by freely selected formal jets.

## Why this does not yet close the gap

The new polynomiality tests on c0 and c1 are automatic from the reviewed
D+1 divisibility: n0,n1 are already polynomials, hence so are their
derivatives. The only undetermined coefficient c2 is the genuine bottom
Wronskian of the same P,Q. Choosing c2 independently, or solving E in
formal series with coefficients beyond p,q, would not give a control.

The literal H rows still couple all coefficients under
F(1/u,u^3*c-u^2). They impose regularity at the marked infinity of s;
the displayed compression introduces no change of s or chart extension.
There is no derivation here taking those H rows plus the common-root gap
to impossibility of E, and no finite supported P,Q satisfying them has been
found. That specific polynomial eigenfunction existence/elimination step
is the remaining block. No inference to source admission or promotion is made.

## Frozen input note

The input dplus1.md claims its arithmetic specialization has A1=0, whereas
its independent review records A1/A0=1/2. The present proof uses neither
specialization and uses the general reviewed formula for n1 throughout.
