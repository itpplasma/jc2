# Q3 source filter: an ordinary triple point at every embedding

**Status:** author proof and exact computation, pending independent review. This
repairs the first bad bridge in `bp1-r6-two-prime-filling/proof.md`. It is a
source-exclusion theorem for one algebraic orbit, not a statement about the
complement group or the full R6(c) class.

## Theorem and original source contract

Let `p=t^4+4t` and

```
q_a=t^14+14t^11+70t^8+140t^5+70t^2
    -(3a/10)(t^10+10t^7+30t^4+20t)
    +a(t^6+6t^3+6)+(70-6a)t^2.
```

Let `Phi6=53217a^6-3063960a^5+73045600a^4-922272000a^3
+6499200000a^2-24217600000a+37248000000`. For **every one of its six
complex roots** `a`, the image `C_a` of `(p,q_a):A^1->A^2` has a finite
ordinary triple point consisting of three distinct smooth transverse branches.
The normalization has intrinsic finite excess `I=2` (the two remaining
ramification parameters are multiplicity-two branches).

Consequently `C_a` cannot be the **complete irreducible nonproper divisor** of
an original-plane Keller pair `F=(P,Q):X=A^2->T=A^2` with the reviewed
actual-source interface: `Y` is the normalization of `T` in `C(X)`,
`mu=[C(X):C(P,Q)]`, and `e=sum a_j f_j>0`, `c=sum f_j>=1`,
`J=e-c`, `L>=0` are the actual missing-prime data on that complete divisor.
This conclusion allows arbitrary actual missing-prime indices and residue
degrees; in particular it rejects the proposed `e=4,c=2,J=2,L=0,mu=9`
two-prime ledger on **all six embeddings**. The original source `X=A^2`,
complete support, and actual prime markings are hypotheses of the source
identities; an anonymous cover or a selected subcurve is outside this theorem.

## Exact quotient-ring certificate

Work in `K=Q[a]/(Phi6)` and then `K[x]`. The polynomial is irreducible over
`Q`: its reduction modulo 11 is the irreducible polynomial
`a^6+9a^5+10a^4+a^3+4a^2+9`. Thus `K` is a field and every complex root
is an embedding of this same exact certificate. Division of `q_a(t)` by
`p(t)-x` gives `A+Bt+Ct^2+Dt^3`, where

```
A=6x^2-(9/5)ax+6a,                 B=-4x+(6/5)a,
C=x^3-(3/10)ax^2+ax-6a+60,       D=2x^2-(3/5)ax+2a.
```

Set `H1=BD-C^2` and `H2=C^4+4CD^3-xD^4`. Exact Euclidean division in
`K[x]` gives `gcd(H1,H2)=x-X` up to a unit, with

```
X=(-4629879a^5+235964745a^4-4752841200a^3+47168152000a^2
   -229946784000a+439305600000)/89120000.
```

Moreover `D(X)!=0` and `disc_t(p(t)-X)!=0`. Put `r=C(X)/D(X)` and
`Y=A(X)-D(X)(r^3+4)`. The two `H` identities imply `p(r)=X` and

```
q_a(t)-Y mod (p(t)-X)
    = D(X)[t^3+rt^2+r^2t+r^3+4]
    = D(X)(p(t)-X)/(t-r).
```

The quartic fibre is separable, so its three roots other than `r` are
distinct smooth parameter branches with the common target value `(X,Y)`.
The fourth value differs because substituting `t=r` gives
`D(X)p'(r)!=0`. Write `G(t)=(p(t)-X)/(t-r)`. For `u` a root of `G`, the
other two roots are cut out by `(G(v)-G(u))/(v-u)`. With
`J(u,v)=p'(u)q_a'(v)-p'(v)q_a'(u)`, exact elimination yields

```
gcd_K[u](G(u), Res_v((G(v)-G(u))/(v-u), J(u,v))) = 1.
```

Hence all three tangent slopes differ, so the point is an **ordinary**
triple point. Separately `gcd_t(p',q_a')=t^2-t+1` in `K[t]`. Its two simple
roots have `p''!=0`, giving exactly two multiplicity-two normalization
branches and `I=2`; all other parameter branches are smooth. To establish
that this parameter line really is the normalization, the divided-difference
resultant
`Res_v((p(v)-p(u))/(v-u),(q_a(v)-q_a(u))/(v-u))` is nonzero in `K[u]`;
there is no second generic parameter over the same image point. Every
nonvanishing and identity here is in the degree-six field and therefore
holds after **each** of its six complex embeddings. No root-by-root
exception occurs.

The executable certificate is `check.sage` (Sage 10.9). Its exact output is
in `check.log`. An independently formulated check, `check_resultant.sage`,
computes `Res_t(p(t)-X,q_a(t)-y)` directly over `K[y]` and factors it as two
distinct linear factors of multiplicities 1 and 3, while independently
checking the quartic-fibre discriminant. Its output is in
`check_resultant.log`. Both commands finish under the 120-second cap:

```
timeout 120 sage research/coord-20260922/bp1-r6-q3-source-filter/check.sage
timeout 120 sage research/coord-20260922/bp1-r6-q3-source-filter/check_resultant.sage
```

## Actual-source contradiction and remaining gap

The reviewed original-plane source identities in
`research/autonomous-20260923/r6-i2-sp-producer-low/proof.md` and its fresh
Luna review give, on one complete irreducible nonproper divisor,
`mu-1=e+IJ-L` and `n_y=mu-b_y e-Delta_y>=0`. At `I=2`,
`mu=1+3e-2c-L`. At our three-smooth-branch point `b_y=3` and
`Delta_y=0`, hence

```
n_y=1-2c-L <= -1,
```

contrary to the number of original-source points over `y` being
nonnegative. At the discarded ledger specifically, `n_y=9-3*4=-3`.
This uses the two-dimensional source Euler identity `chi(A^2)=1`; the
three-dimensional normalization control has no plane-branch ledger of
this form.

The reviewed scalar theorem is a necessary condition only, and the Q3
parametrization is not asserted to be a Keller source. The failed R6 packet's
cable arithmetic and Reidemeister--Schreier recipe survive only as a
conditional template for a different admitted carrier. The **first
remaining gap** for the proposed two-prime signed-filling attack is to find
an actual-source-admissible complete `I>=2` carrier with its actual prime
markings, then prove the nonprimitive multi-prime cap adapter before filling.
No such carrier or adapter is produced here; other R6(c) orbits and JC2 stay
open. The Q3 complement-group question is not decided.

Source pins: failed packet review base `578b8dcd95a5a1691793f8d6edc6cd1216dbfb2c`;
failed packet `bp1-r6-two-prime-filling/proof.md` SHA-256
`d7e27be6a31ea10380abd19ef53b9ecb9ddae770a0bbb9e090f47024427ca1bc`;
review `ebe4e44aea010932416033e785bbf3e4b6207b2a659cad64c8d494e52583409a`;
scalar proof/review `ca90540eeb06e7a79f251338f9952810d76b6ee07ce74061942814002c136d67` /
`bb1ad6d15becc40f0cae446bb643c17c94bec46728e60222182f712b97381da3`.
