# Poisson construction: a multiplicity-four obstruction closes the first-root system

17 September 2026. **AUTHOR-PROOF; independent review pending.** Terminal JC2 verdict: **OPEN**.

This is an obstruction extracted from solving the integrated X3 construction equations. It excludes the ENTIRE eight-row first-root system of `research/r16-x3-minimal-poisson-20260916/03-first-root-system.md`, with no coefficient-degree bounds. It does not exclude higher common roots having no multiplicity-four zero, other composite depth pairs, or every Poisson producer.

## 1. Stronger precise statement

Let h be a nonzero polynomial which is not a square in C(w). Suppose finite Laurent polynomials F,G in C[w][q,q^-1] have actual minimum q-weights -4,-6 and

    F[-4]=t*h^2, G[-6]=u*h^3, t*u != 0.

Use the bracket `{F,G}=q^2(F_q G_w-F_w G_q)`. If h has a zero alpha of multiplicity FOUR, then `{F,G}` cannot be a nonzero constant.

There is no bound on the positive weights or the w-degrees. In particular this applies to actual B2 elements. The integrated first root h=w(w-1)(2w-1)^4 is nonsquare and has multiplicity four at alpha=1/2, so it is excluded in full, not just in a bounded specialization.

All regularity below is at alpha, in the DVR of rational functions regular there. Other roots, zeros of intermediate coefficients, and arbitrary higher Taylor terms are retained. Write ord for this valuation and ord(0)=infinity.

## 2. The complete lower expansion and all homogeneous constants

Scale F by 1/t and G by 1/u; the bracket remains a nonzero constant, denoted kappa. Thus their bottom coefficients are h^2,h^3. Formal powers are used only as Laurent series in q over C(w), never asserted to be polynomial coordinates.

Removing the series F^(3/2), a first residual term q^j c(w), with j<3, must satisfy

    -4*h^2*c' - 2*j*h*h'*c=0.

Hence c is a constant times h^(-j/2). For odd j it cannot be a nonzero rational function because h is nonsquare. For even j=-4,-2,0,2 the complete homogeneous terms are multiples of F, F^(1/2), 1, F^(-1/2). Subtract the polynomial multiple of F from G. There are constants M,N,O such that, through coefficient q^3,

    G = F^(3/2) + M*F^(1/2) + N + O*F^(-1/2) + q^3*rho(w) + O(q^4),

    -4*h^2*rho' - 6*h*h'*rho = kappa.                 (A)

Here O is a named scalar constant; the last O(q^4) is series notation. This lists every rational homogeneous ambiguity. There is no omission of an odd fractional mode.

Set v=-4*h^2*rho/kappa. Equation (A) is

    2*h*v' - h'*v=2*h.

At a multiplicity-four zero of h, a rational v has no pole and must have a simple zero with nonzero leading coefficient (in local coordinate w-alpha its derivative is -1). A zero of order >=2 cannot give the right-hand order four. Consequently

    ord(rho) = -7.                                  (B)

For the integrated first root explicitly v=2*w*(w-1)*(2w-1) and rho=-kappa*v/(4*h^2).

## 3. Solve successive rows; the two apparent escape branches die

Write F[-3]=c3,F[-2]=c2,F[-1]=p,F[0]=f0,F[1]=f1,F[2]=f2.
The coefficients of the formal expansion are literal necessary values of G[j]. All must be regular at alpha.

The coefficients at -4,-3 contain respectively

    (3/8)*c3^2/h,
    (3/4)*c3*c2/h - c3^3/(16*h^3),

with all other terms regular. The first forces ord(c3)>=2. If ord(c3)=2 or 3, the cubic term in the second has uniquely lowest order. Thus ord(c3)>=4. Set a=c3/h, regular at alpha, and

    D=c2-a^2/4.

The next two exact coefficients, after removing the multiple of F, are

    G[-2]=3*D^2/(8*h)+3*a*p/4+h*(M+3*f0/2),
    G[-1]=-3*D^2*a/(16*h^2)+3*D*p/(4*h)
           +M*a/2+3*a*f0/4+3*h*f1/2.                (C)

Thus ord(D)>=2. The coefficient at zero has the complete-square form

    G[0]=N+3*a*f1/4+3*h*f2/2+D*M/(2*h)+3*D*f0/(4*h)
          +3*(p-a*D/(2*h))^2/(8*h)-D^3/(16*h^3).    (D)

If ord(D)=2, regularity of G[-1] forces ord(a)>=2, so E=p-a*D/(2*h) is regular. In (D), -D^3/(16*h^3) has pole order six, whereas the square has pole order at most four and the other terms at most two. Contradiction.

If ord(D)=3, G[-1] forces ord(a)>=1, again making E regular. If E is a unit, its square in (D) has the unique pole of order four. Otherwise its pole is at most two and the cubic term has the unique pole of order three. Both possibilities contradict regularity.

Therefore

    D=h*B with B regular at alpha.

Now put E=p-a*B/2. Formula (D) becomes

    G[0]=N-B^3/16+B*M/2+3*B*f0/4+3*E^2/(8*h)
          +3*a*f1/4+3*h*f2/2.

Every term except E^2/h is regular. Therefore

    ord(E)>=2.                                      (E)

The zero cases D=0, E=0, a=0 are included; no division by these functions occurs.

## 4. The final pole syzygy

Define regular C=f0-B^2/4+2*M/3 and constant K=O-M^2/6. For the moment omit F[3],F[4],F[5]; their polynomial contributions are restored below. The exact homogeneous-series coefficients at 1 and 2 are

    H1=3*B*f1/4+3*a*f2/4+3*C*E/(4*h)-3*E^2*a/(16*h^2),

    H2=3*B*f2/4+3*E^2*a^2/(32*h^3)
       +(3*C^2/8+3*E*f1/4+K)/h
       +(-3*B*E^2/16-3*C*E*a/8)/h^2.

Let H3 be the coefficient at 3 of the same homogeneous series (excluding rho). Exact polynomial subtraction gives

    H3 + a*H2/(2*h)
      = (3*C*f1+3*E*f2)/(4*h)+3*a*B*f2/(8*h)
        -3*B*C*E/(8*h^2)+(3*B*E^2*a-2*E^3)/(32*h^3). (F)

This identity retains M and O through C and K; K cancels in the syzygy, rather than being set to zero.

H1 is regular. If k=ord(E)=2, its two possible singular summands force ord(a)>=2. If k=3 they force ord(a)>=1. If k>=4 there is no further restriction. Thus, whenever E is nonzero,

    k>=2, l=ord(a)>=0, k+l>=4.

H2 is also regular. The pole order of a*H2/(2*h) is at most four. On the right of (F), the only potentially worse terms have valuations bounded below by

    ord(B*C*E/h^2) >= k-8 >= -6,
    ord(B*E^2*a/h^3) >= 2*k+l-12 >= k-8 >= -6,
    ord(E^3/h^3) >= 3*k-12 >= -6.

All other terms have valuation >=-4. Hence ord(H3)>=-6. If E=0 the same bound is immediate directly from (F).

But actual G[3]=H3+rho must be regular, and rho has pole order SEVEN by (B). Its leading coefficient cannot cancel. This is the contradiction.

## 5. No hidden positive-support cap

For arbitrary positive support, the extra contributions from f3=F[3], f4=F[4], f5=F[5] are

    G[1]-H1 = 3*h*f3/2,
    G[2]-H2 = 3*a*f3/4+3*h*f4/2,
    G[3]-(H3+rho) = 3*B*f3/4+3*a*f4/4+3*h*f5/2.

They are all regular at alpha. Thus H1,H2 are still regular, and the pole-seven contradiction is unchanged. Coefficients F[j] with j>5 cannot enter the displayed orders. This proves the theorem without a positive-weight or coefficient-degree bound.

## 6. Construction consequences and falsifiers

The first two new rows alone do have polynomial escape branches. Local controls with ord(D)=2 or 3 survive them; the NEXT coefficient G[0] excludes them. They are retained in the checker as controls against stopping the argument too early.

Increasing positive support is explicitly covered in section 5. Increasing angular coefficient degrees and adding resonant zero coefficients does not alter any valuation bound. A different common root with no multiplicity-four zero is NOT excluded; at other root multiplicities the square/cubic pole orders can coincide. Changing the composite depths is also outside the theorem.

The exact first-root system on pinned main is therefore inconsistent over C for kappa != 0. This is a symbolic all-degree obstruction, not a finite unsuccessful search and not a claim that JC2 is proved. The construction attack now pivots to RNS.
