# Exact angular logarithmic scalar and the one-scalar globalization target

Date: 2026-09-16. Status: **AUTHOR PROOF; independent review pending.**
This note sharpens notes 02,03,05. It proves an exact formula in the canonical
finite algebraic extension and reduces the Sol composition to descent of one
scalar. It does not yet prove that the complete marked source forces that
descent.

## 1. Two commuting target derivations

Retain the generically translated pair and notation of note 02. Choose integers
`a,b` with

    a*m+b*n=1,

and put

    r=P^a Q^b,                 zeta=Q^m/P^n,
    V=m*P*partial_P+n*Q*partial_Q,
    W=-b*P*partial_P+a*Q*partial_Q.                     (1)

Then

    [V,W]=0,
    V(r)=r,       V(zeta)=0,
    W(r)=0,       W(zeta)=zeta.                         (2)

In the canonical finite extension of note 02 there are exact elements `Z,T`
with

    psi(Z)=zeta,
    T^D=R0(Z)/r,
    Yhat=T^H,                                             (3)

where

    R0=h^a*k^b,       psi=k^m/h^n,
    D*(n*h'*k-m*h*k')=-H*kappa.                          (4)

The branch is normalized by `Z=z+O(tau)` and `T=tau+O(tau^2)`.

## 2. Exact formula for W(Z)

From `W(zeta)=zeta` and `psi(Z)=zeta`,

    psi'(Z)*W(Z)=psi(Z).                                 (5)

Equation (4) gives

    psi'/psi
      =m*k'/k-n*h'/h
      =(m*h*k'-n*h'*k)/(h*k)
      =(H/D)*kappa/(h*k).                                (6)

Therefore, exactly in the finite extension,

    W(Z)=D*h(Z)*k(Z)/(H*kappa).                          (7)

No series truncation or residue argument occurs here.

## 3. Exact angular logarithmic scalar

Differentiate the second equation in (3) by W. Since W(r)=0,

    D*W(log T)=(R0'/R0)(Z)*W(Z).                         (8)

Multiplying by H and using (7) gives

    W(Yhat)/Yhat
       =H*W(log T)
       =(a*h'*k+b*h*k')/kappa evaluated at Z.            (9)

Define the polynomial

    g0(z)=(a*h'(z)*k(z)+b*h(z)*k'(z))/kappa.             (10)

Then the canonical terminal eigenfunction satisfies the **exact identity**

    boxed:  ghat := W(Yhat)/Yhat = g0(Z).                (11)

If `deg h=mE`, `deg k=nE`, with nonzero leading coefficients `h0,k0`, then

    deg g0=(m+n)E-1=:rho,                                (12)
    lc(g0)=E*h0*k0/kappa !=0.                            (13)

Indeed the leading coefficient in the numerator of (10) is
`E*(a*m+b*n)*h0*k0=E*h0*k0`.

There is also the useful differential identity

    d log R0 = (g0/c) d log psi,        c=H/D.            (14)

Thus `g0` is the logarithmic angular connection coefficient of the exact
rank-one terminal eigenline.

## 4. Relation to the original polynomial key

R11/R10 give in original source coordinates

    V(y)=-c*(y+K),                                       (15)

where K is the finite polynomial terminal key. Put

    Uhat=Yhat/y,
    g_raw=W(y)/y in L.                                   (16)

Then, in the terminal completion,

    V(log Uhat)=c*K/y,                                   (17)
    W(log Uhat)=g0(Z)-g_raw.                             (18)

Since `[V,W]=0`,

    V(g_raw)=-c*W(K/y),
    V(W(log Uhat))=c*W(K/y).                             (19)

Equation (17) shows precisely why solving the radial recurrence is not the
remaining issue: its logarithmic derivative is already rational. Equation
(18) isolates the sole angular integration constant as `g0(Z)`.

## 5. One-scalar descent is enough for the Sol contradiction

Assume the independently reviewed R12-05 Sol scope after generic target
translation, in particular

    L^V=C(zeta).                                         (20)

If the complete marked terminal system implied only

    ghat=W(Yhat)/Yhat belongs to L,                      (21)

then (11) and `V(ghat)=0` would give `ghat in C(zeta)`. Reducing its terminal
pullback would therefore put

    g0(z) in C(psi).                                     (22)

But (22) is impossible. The mixed terminal fibre over
`Lambda=psi(infinity)` contains infinity and at least one finite unramified
point beta. The polynomial g0 is finite at beta and has a pole of order rho at
infinity by (12). If `g0=f(psi)`, finiteness at beta forces f to have no pole
at Lambda; then `f(psi)` has no pole at infinity either, contradiction.

This is the same-fibre pole/unit mechanism in the reviewed R12-05 theorem,
applied to the exact logarithmic scalar rather than to `R0^q`.

**Scalar Sol corollary.** At the R12-05 reviewed scope, any theorem

    complete marked terminal system
      => W(Yhat)/Yhat in C(x,y)                         (23)

already excludes the terminal state. It is strictly weaker than proving
`Yhat in C(x,y)` and strictly weaker than constructing the invariant
`Yhat^D0*r^H0` in the original field.

## 6. Why scalar descent is still a real theorem

Equation (18) does not prove (23). The first term on its right is the unknown
angular constant itself. Commuting V and W merely reproduces (19), so
integrating the rational radial equation (17) leaves exactly the V-constant
ambiguity `g0(Z)`.

Likewise, polynomiality of V,W on the original source ring does not force the
normalization of `L(ghat)` to be W-stable. Note 03 identifies genuine affine
ramification above `Delta=Q^m-Lambda P^n`; W is transverse to that divisor,
so its extension can have poles there. This is exactly the failure that a
stable-lattice or complete endpoint/source argument would have to remove.

The next target is therefore no longer the whole formal eigenfunction:
transport the complete H6/U1 endpoint and source marks to the angular
connection coefficient in (18), and prove that its V-constant integration
constant lies in the original invariant field. Any argument which only
re-solves (17) or differentiates it by W is tautological.
