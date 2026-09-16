# R9-08 theorem: the v=2 collision branch with v(R)<0 is empty; the full next-band v=2 family is empty

Status: AUTHOR PROOF. This completes the collision trichotomy and, with checkpoints 22, 23, 25, 28 and 29, excludes every next-band v=2 stratum.

Let

    s=2k-2,
    theta^2=k+1/3,
    pi=theta^-1,
    z=1+w,
    R=B/A,
    rho=-v(R)>0,
    x=zR-1.

Write

    a=v_3(4k-3),
    c=v_3(k),

with `v(3)=2`, `v(pi)=1`.

The repaired quotient root is

    C=4/R+1+2z(3k-1)-2k*pi,
    r=(C-2z)/C.                                          (1)

Because R has negative valuation, `4/R` has positive valuation while

    1+2z(3k-1)= -1  (mod pi).

Thus C is a unit. Put

    lambda=v(r)=v(C-2z)>0,                               (2)

where positivity follows from `C-2z=0 mod pi` in the collision residue class.

## 1. Laguerre recurrence gives v(B)<0

The derivative identity is

    B'/B=[1/R-1+s*pi]/z,                                 (3)

with derivatives in delta. Since `1/R` has positive valuation,

    B'/B=-1  (mod pi).                                   (4)

For

    r_j=B^(j)/B,

the differentiated Laguerre equation is

    r_(j+2)
      =-[((1-z)/z+(j+1-s)pi/z) r_(j+1)
          +(s-j)pi/z r_j].                               (5)

Both coefficients have positive valuation on the collision disc. Starting from `r_0=1` and the unit `r_1` in (4), (5) shows

    v(r_j)>0 for every j>=2.                              (6)

Since `B^(s)=(-1)^s`,

    r_s=(-1)^s/B,

and s>=2. Therefore

    v(B)<0.                                               (7)

## 2. Source equation gives a strict lower bound on lambda

The exact scalar source equation is

    3 z^3 B^3 R (C-2z)^2
      =k(4k-3)x*pi^4.                                    (8)

Here `v(x)=v(R)=-rho`; this cancels the R valuation on the two sides. Taking valuations gives

    3v(B)+2lambda=2a+2c+2.                               (9)

By (7),

    lambda>a+c+1.                                        (10)

## 3. The cubic root equation gives lambda<=1+2a

Because `v(x)=-rho`, divide the normalized cubic Kbar by x. On the collision disc its coefficients have the following valuations:

- coefficient of y^2: valuation 0, residue 2;
- coefficient of y: strictly positive valuation;
- constant coefficient: `1+2a`, from `(4k-3)pi`;
- coefficient of y^3: rho>0.

The quotient root r has positive valuation lambda and satisfies Kbar(r)=0. If

    lambda>1+2a,

the constant term would be the unique term of least valuation. Hence

    lambda<=1+2a.                                        (11)

Combining (10)-(11) requires

    c<a.                                                  (12)

## 4. Arithmetic leaves only c=1 and a>=2

If c=0, then `4k-3` is a 3-adic unit, so a=0 and (12) fails.

If c>=2, write `k=3^c u`. Then

    4k-3=3(4*3^(c-1)u-1),

and the bracket is a 3-adic unit. Thus a=1<=c, again contradicting (12).

Therefore a hypothetical solution must have

    c=1,  a>=2.                                          (13)

In particular k>=3 and `s=2k-2=1 mod 3`.

## 5. The exceptional arithmetic case forces an impossible small collision depth

Let

    mu=v(w)>0.

The coefficient of y in `Kbar/x` is

    L=2w+pi(-4k+6)+pi(4k-1)/x.                          (14)

Under (13):

- `v(pi(-4k+6))=3`;
- `v(pi(4k-1)/x)=1+rho`;
- the quadratic coefficient is a unit.

Since lambda>a+2>=4, the quadratic term at r has valuation `2lambda` strictly above the constant valuation `1+2a`. Thus cancellation in Kbar(r)=0 is between the constant and linear terms, and if

    ell=v(L),

then

    ell+lambda=1+2a.                                    (15)

Substitute (15) into the source equality (9):

    v(B)=2(ell-a+1)/3.                                  (16)

Set

    eta=min(mu,1).

From (5), every recurrence coefficient has valuation at least eta, and the second coefficient has valuation at least one. Starting with unit r_0,r_1 gives the uniform bound

    v(r_s)>=(k-1)eta,

hence

    v(B)<=-(k-1)eta.                                    (17)

Also (14) gives `ell>=eta`. Combining (16)-(17),

    (3k-1)eta <=2(a-1).                                 (18)

But `3^a` divides `4k-3`, so a<k for k>=3, because `3^k>4k-3`. Therefore

    eta < 2/3.                                           (19)

Thus eta=mu and

    0<mu<2/3.                                            (20)

Now use the all-k translated Laguerre hull proved in checkpoint 17. Since `s=1 mod 3`, for `v(w)<2/3` the highest monomial `w^s` is uniquely dominant in the scaled polynomial

    b(w)=s! theta^-s B(theta(1+w)).

Hence

    b'/b = s/w + higher-valuation terms.                 (21)

Because s is a 3-adic unit in (13),

    v(pi z b'/b)=1-mu>0.                                (22)

But the exact contiguous identity is

    1/R=1-s*pi+pi z b'/b.                               (23)

Equations (22)-(23) imply

    1/R=1  (mod maximal ideal),

so R is a unit. This contradicts the branch hypothesis `v(R)<0`.

## Theorem: full v=2 next band is empty

The collision disc has now been exhausted:

- `v(R)=0`: checkpoint 28, empty;
- `v(R)>0`: checkpoint 29, empty;
- `v(R)<0`: this theorem, empty.

Together with

- nonintegral z: checkpoint 25;
- integral generic/unit residue: checkpoint 22;
- z=0 boundary and degree-three defect placements: checkpoint 23,

there is no full corrected `m=c=0`, one-contact, `s=2k-2`, `v=2` solution for any k>=2, either leading root, or any complex root/multiplicity configuration.

No rational Groebner basis, finite resultant, real-root assumption, or discriminant saturation is used.

## Persistence decision

**FOLLOW THROUGH TO v=1.** The next-band catalogue now has v=0,2,3 closed. Reconstruct the linear accessory factor `V=y-r` without assuming whether r is a new regular root or repeats an S-root; use `V|K` (or `V^2|K` on the repeated-S defect stratum), eliminate r through the contact equation, and derive the analogue of checkpoints 24/27 with the root condition retained from the start. Then attack it at the ramified prime before moving to higher excess pole mass.
