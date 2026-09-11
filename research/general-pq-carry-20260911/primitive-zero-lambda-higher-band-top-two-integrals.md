# Top two integral rows with a variable higher-band remainder tail

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This extends the beta-step top-integral mechanism beyond the first intermediate band. The higher-band variable-tail theorem confines all coefficient-field variation of R to degree `h=3s-2g`. The two highest variable coefficients are not free: depressedness of H makes the first two scalar-bracket rows exact derivatives, with the same source-character killing of integration constants as in the fixed-remainder ladder.

## 1. Setup

Keep the primitive lambda=0 square core

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,

with

    deg H=g,
    deg N=s,
    deg Q=2s-g,
    h=3s-2g>=0,
    M=3s-g-1.                                             (1)

Write H in depressed monic form

    H=t^g+h_2 t^(g-2)+h_3 t^(g-3)+... ,                 (2)

so the coefficient `h_1` of `t^(g-1)` is zero.

By `primitive-zero-lambda-higher-band-variable-tail.md`, write

    R=R_fix(t)+sum_(b=0)^h r_b(z)t^b,                    (3)

where all coefficients of `R_fix` are complex constants. Write

    R_fix=sum_l c_l t^l,

with c_l in C; source symmetry makes nonzero l multiples of beta. Terms with `l<=h` may be absorbed into r_l, so in the formulas below take `l>h`.

For N write

    N=sum_(i>=0)n_i t^(s-i),
    n_0=u,

and put

    C_j=sum_(a+b+c=j)n_a n_b n_c.                        (4)

Assume `M-j>0` for the rows used below; this holds in the stated frontier applications.

## 2. The first two coefficients of [N,Q]

Because H is monic and depressed, the first two coefficients of the Euclidean quotient Q are the first two coefficients of `N^2/t^g`. Thus the top-coefficient argument of `primitive-zero-lambda-top-beta-integrals.md` applies unchanged for j=0,1:

    [t^(M-j)][N,Q]=-(g/3) C_j',
    j=0,1.                                                (5)

No assumption that R is fixed is used here.

## 3. Variable-tail contribution to [H,R]

Use

    [H,R]=H_z R_t-H_t R_z.                               (6)

At degree `M-j=g+h-1-j`, a variable term `h_a t^(g-a)` of H and `r_b t^b` of R can contribute only when

    b=h-j+a.                                              (7)

For j=0, only a=0 is allowed because b<=h. Since the leading coefficient h_0=1 is z-constant,

    [t^M][H,R]
      =-g r_h'
       +sum_(l>h) l c_l h_(l-h)'.                        (8)

For j=1, the possible variable indices are a=0,1. But h_1=0 by depressedness, so again only the monic term survives:

    [t^(M-1)][H,R]
      =-g r_(h-1)'
       +sum_(l>h) l c_l h_(l-h+1)'.                      (9)

Thus the first two rows remain exact derivatives even though the lower remainder coefficients depend on z.

## 4. Integrated identities

The scalar right side has no positive t-degree. Combining (5),(8),(9) gives

    **(g/3) C_j
      +2 sum_(l>h) l c_l h_(l-h+j)
      -2g r_(h-j)
      =K_j in C,**                                       (10)

for j=0,1 whenever `M-j>0`.

These are genuine polynomial identities in the coefficient field; no division by a variable coefficient is used.

## 5. Source character of K_j

The coefficient C_j has source character

    zeta^(-alpha(3s-j)).                                 (11)

The variable coefficient r_(h-j) has character

    zeta^(-alpha(h-j))
      =zeta^(-alpha(3s-j))                               (12)

because `h=3s-2g` and `2g` is divisible by beta.

For a fixed term `c_l`, l is divisible by beta and the H coefficient index is `l-h+j`. Its character is

    zeta^(alpha(l-h+j))
      =zeta^(-alpha(3s-j)).                              (13)

Thus the entire left side of (10) has one character. A nonzero complex constant has trivial character, so

    **K_j=0 unless beta divides (3s-j).**                 (14)

This is exactly the source-character rule from the first-band ladder.

## 6. Cheapest higher-band application: beta=5,s=14

Take

    beta=5,d=4,g=20,s=14,
    h=3s-2g=2.

Write

    R=c15 t^15+c10 t^10+c5 t^5
      +r2(z)t^2+r1(z)t+r0(z),                            (15)

absorbing any complex constant into r0.

Here `3s=42==2 mod5`, so neither j=0 nor j=1 is the exceptional congruence. Hence

    K_0=K_1=0.                                           (16)

The two identities are

    **(20/3)u^3
      +10 c5 h3+20 c10 h8+30 c15 h13
      -40 r2=0,**                                        (17)

and

    **(20/3)C1
      +10 c5 h4+20 c10 h9+30 c15 h14
      -40 r1=0.**                                        (18)

Since `C1=3u^2 n1`, both highest variable remainder coefficients are algebraically determined by the square-root/top-N data. Only the invariant coefficient r0 remains genuinely unintegrated at this stage.

For example, if the fixed positive t-part vanishes, (17)-(18) reduce to

    r2=u^3/6,
    r1=u^2 n1/2.                                         (19)

These are the amplitude relations that also appear in the signed-strip boundary-cancellation analysis.

## 7. Beta=7,s=15 application

For beta=7,d=3,g=21,s=15 one has h=3. The same theorem determines r3 and r2 from the top data. Since `3s=45==3 mod7`, both j=0,1 constants again vanish. Thus the next beta7 higher band also loses two a priori coefficient functions before any elimination.

## 8. Frontier effect

Higher-band complexity should be counted after applying (10), not by the raw tail degree h. In the cheapest beta5 s=14 case, the two-function nontrivial-character tail `(r2,r1)` is forced, leaving one invariant function r0 plus the fixed beta-step coefficients. The next valid attack is to substitute (17)-(18) into the first endpoint/original-descent equations or derive the j=2 corrected integral; treating r2,r1 as independent search variables is obsolete.

## 9. Corrected `j=2` row at beta=5,s=14

At the cheapest slice, the corrected `j=2` row can be written explicitly. Put

    L=5 c5 h3+10 c10 h8+15 c15 h13,
    T=5 c5 h5+10 c10 h10+15 c15 h15.

The `j=0` identity gives `r2=u^3/6+L/20`. If

    E2=(20/3)C2+2T-40r0,

then the positive-degree `j=2` scalar-bracket row is exactly

    E2'=(40/3)(u^3 h2)'+(9/5)h2 L'-(1/5)L h2'.             (20)

The unequal coefficients in the last two terms are the explicit Wronskian
remainder; no total-derivative claim is made for them. The bounded symbolic
replay `check_higher_band_top_two.py` verifies the two exact derivative rows,
the unreduced `j=2` coefficient and (20). It is an exact regression only, not
independent mathematical review.

The intervening `j=3` row is also worth retaining. After the forced `r2,r1`
substitution it contains neither `r0` nor `r0'`, but its 22-term expression is
not the derivative of the corresponding fixed-tail top expression. Thus the
three-row package is `j=2` (the only row carrying `r0'`), an independent
`r0`-free `j=3` constraint, and `j=4` (the second `r0'` occurrence). The
replay records this negative integrability result explicitly.

The positive-degree `j=4` row contains `36 h2 r0'`, whereas the actual `j=2`
row contains `40 r0'`. Therefore the combination

    E4-(9/10)h2 E2

eliminates `r0'` without dividing by `h2`. With all three fixed coefficients
retained, the resulting first-order relation has 40 expanded terms in the
generic top-coefficient ring. This is a new exact constraint, not a closure;
the replay records it without promoting the relation to an author theorem.

## 10. Next-slice replay: beta=7,s=15

At `(alpha,beta,p,q)=(5,7,6,9)` and `s=15`, the variable tail has degree
`h=3`, so write

    R=c14 t^14+c7 t^7+r3 t^3+r2 t^2+r1 t+r0.

The two forced rows give

    r3=u^3/6+(7 c7 h4+14 c14 h11)/21,
    r2=u^2 n1/2+(7 c7 h5+14 c14 h12)/21.

The next positive-degree rows contain `42 r1'` at `j=2` and `38 h2 r1'`
at `j=4`. Thus

    E4-(19/21)h2 E2

eliminates `r1'` without dividing by `h2`. Unlike the beta5 `r0` row, the
combination retains the term `-2 r1 h2'`, because `H_z R_t` now sees the
nonconstant `r1 t` term. The exact replay
`check_higher_band_beta7_s15.py` verifies these six identities/checks. This
is a reusable corrected-row pattern, not a closure of beta7 `s=15`.

## 11. Non-claims

This theorem does not integrate the j=2 or j=3 rows, where the low variable
tail produces genuine non-derivative terms. It does not close beta5 s=14 or
beta7 s=15 by itself.
