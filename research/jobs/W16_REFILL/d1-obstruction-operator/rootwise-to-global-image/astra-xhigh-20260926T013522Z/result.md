# Exact second-layer image on the marked projective line

**AUTHOR-LEVEL — genuine uniform narrowing, pending independent Astra review.**
Worker 7.2, consumer `W16_INTEGRALITY`, 26 September 2026.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The two-cubic J2 primitive is already reviewed, as are the subsequent R4/R5
exclusions of its particular low-order families. Those mechanisms are not new.
The new statement is an exact all-profile local-to-global theorem: at layer
two, compatible finite-root and marked-infinity corrections always glue.
There is no additional global patching obstruction. The nonempty correction
fiber has dimension `3 min(p,q,w)-4`, independently of root multiplicities.
This is not an exclusion and does not solve the full source equations.

## Scope and theorem

Work over `C` in the unchanged carrier `u=1/s, c=s^3 t+s`. Retain the exact
finite-array R/J/H conventions of the strict-membership packet. Let

```
p=dh, q=dk, L=hk-h-k, w=dL+2, D=d(h+k)-2,
d>=1, h,k>=2, gcd(h,k)=1, kappa!=0,
A0=alpha*r^h, B0=beta*r^k, r!=0, G0!=0, deg(r)<=3d,
alpha,beta!=0, B0^h=lambda*A0^k, lambda!=0.
```

Fix **arbitrary** polynomial `A1,B1,G1` satisfying R1, J0, J1 and the top
two literal membership rows of each of P,Q,W. Thus
`B1=(k/h)B0*A1/A0`; J0 implies that at every root of r the orders of
`A0,B0,G0` are in proportion `p:q:w`. It also implies
`deg(G0)=w*deg(r)/d`. In particular `K2=r^L` is polynomial and
`G0/K2` is polynomial, with root orders `2 ord(r)/d`.
These conclusions follow by rational logarithmic differentiation, including
the constant-r case; no choice of an algebraic branch is used.

There exist polynomials `X=A2,Y=B2,F=G2` satisfying R2, J2 and the next
literal membership row for all three arrays **if and only if** the two
congruences below are soluble at every finite zero of A0 and, after the
displayed marked-chart transformation, at `u=0`. Local solutions here mean
regular power series with the entire repeated-root multiplicity retained.
There is no condition at any other finite point. If soluble, all global
solutions form the affine space described below.

## Primitive and exact local tests

The J2 equation used here, extracted from the full J identity, is
`(w-2)A0'F-p*A0*F'+(w-1)A1'G1-(p-1)A1*G1'
 +w*X'*G0-(p-2)X*G0'=h(h-1)*kappa*B0^(h-2)*B1`.
It retains the indexing repair in the reviewed square continuation.

Over `C(s)`, R2 and the correctly indexed J2 have exactly the solutions

```
Y=(k/h)*(B0/A0)*X + k(k-h)/(2h^2)*(B0/A0^2)*A1^2,
F=(w/p)*(G0/A0)*X + (w-1)/p*(A1*G1/A0)
  -w(w+p-2)/(2p^2)*(G0/A0^2)*A1^2 + C2*K2,   C2 in C.       (1)
```

In particular every rational forcing primitive exists; a residue-only J2
test is vacuous throughout this scope, not just for the two-cubic profile.
Polynomiality remains a separate, sometimes nontrivial condition.

For a short derivation put `H=A1/A0`, `Z=G1/G0-(w/p)H` and `U=X/A0`.
J0 gives `A0'/A0=p*r'/(d*r)`, `G0'/G0=w*r'/(d*r)`; J1 gives
`-p*A0*G0*(Z'+r'/(d*r)*Z)=h*kappa*B0^(h-1)`.
Using `w+p-2=dk(h-1)`, the corrected J2 integrates to

```
F=G0*((w/p)*U+(w-1)/p*Z*H+w(w-p)/(2p^2)*H^2)+C2*K2.
```

Expansion gives (1). The homogeneous equation is precisely
`(F/K2)'=0`, proving completeness. This derivation also works with a common
variable forcing in place of kappa; no derivative of that forcing is taken.

Set `M=A0^2`. At finite roots, (1) is polynomial precisely when

```
2hk*A0*B0*X = -k(k-h)*B0*A1^2                         (mod M),
2wp*A0*G0*X = -2p(w-1)*A0*A1*G1
               +w(w+p-2)*G0*A1^2                    (mod M). (2)
```

Here and below a modulus is made monic. This test does not invert A1, G1,
`w-p`, or a leading coefficient that might vanish. To implement its exact
exceptional strata, write the two equations as `a_i X=b_i mod M`:
first require `g_i=gcd(a_i,M)` to divide `b_i`; then invert `a_i/g_i`
modulo `m_i=M/g_i`. The resulting residues `x_i` must agree modulo
`gcd(m_1,m_2)`. When they agree their solution set is one residue class
modulo

```
U2=lcm(m_1,m_2)=A0/gcd(A0,B0,G0).                         (3)
```

For modulus 1 the equation is empty. Gcd failure is an actual obstruction,
not a discarded locus. This includes colliding or repeated roots and constant
r. The scalar divisions in (1)/(2) are only by nonzero integers.

At infinity use the actual literal H rows, not separate coefficient bounds.
For `(T0,T1,T2,n)=(A0,A1,X,p),(B0,B1,Y,q),(G0,G1,F,w)`, put

```
That0 = u^(3n) T0(1/u),
That1 = u^(3n-3) T1(1/u)-n*u^(3n-1) T0(1/u),
That2 = u^(3n-6) T2(1/u)-(n-1)*u^(3n-4) T1(1/u)
                                      +binom(n,2)*u^(3n-2) T0(1/u). (4)
```

The first two are polynomial by hypothesis. Apply (2) to the hatted first
coefficients, with unknown `Xhat=Ahat2`, in the local ring `C[[u]]`, modulo
`u^(2 ord_0(Ahat0))`. Its solvability is exactly the infinity condition.
Formula (1) commutes with (4): direct expansion cancels the mixed `u^2 A1`
terms and leaves `-(w-1)u^2 G1+binom(w,2)u^4 G0`, as required.
The homogeneous term transforms to `u^(3w-6)K2(1/u)`, which is regular.
Thus independent local integration constants never fix a bad congruence;
one common global C2 works once the congruences pass.

## Proof of gluing and the full correction fiber

Write `e=deg(r)/d` and `m*=min(p,q,w)`. Then `0<=e<=3` and

```
deg(U2)=e*(p-m*),
Ninf=min(3p-6, 3q-6-e(q-p), 3w-6-e(w-p))
    =e*(p-m*)+3m*-6.                                      (5)
```

These are integers even when e is not. A polynomial change `Delta X` of
degree at most Ninf changes none of the forbidden infinity coefficients in
(4): its changes in Y,F are respectively `(k/h)(B0/A0)Delta X` and
`(w/p)(G0/A0)Delta X`. This degree statement concerns their Laurent
expansions at infinity; it does not assume finite polynomiality.

Given an infinity-local solution, invert (4) formally and take the polynomial
part in s of its resulting X. Call it Xinf. The discarded `O(s^-1)` tail
cannot spoil any infinity row because `Ninf>=0` by (5). At finite roots,
the CRT in (2)/(3) supplies one residue `x0 mod U2`. Set

```
Delta X = remainder(x0-Xinf, U2),    Xstar=Xinf+Delta X.
```

If U2=1 take `Delta X=0`. Otherwise
`deg(Delta X)<deg(U2)<=Ninf`, since `m*>=2`. Consequently Xstar keeps all
infinity rows and satisfies every finite-root condition simultaneously.
The rational formulas (1) now have no finite poles, hence are polynomials,
and satisfy the infinity rows. This constructs one shared correction.
Necessity follows by localizing a shared polynomial correction.

If `(Xstar,Ystar,Fstar)` is one solution, all solutions are exactly

```
X=Xstar+U2*T,
Y=Ystar+(k/h)(B0/A0)*U2*T,
F=Fstar+(w/p)(G0/A0)*U2*T+C2*K2,
T in C[s], deg(T)<=3m*-6, C2 in C.                         (6)
```

Indeed finite regularity forces divisibility by U2; the homogeneous infinity
rows force `deg(Delta X)<=Ninf`. Equation (5) gives (6). The extra term
K2 cannot cancel a forbidden infinity coefficient: its degree is
`e(w-2)<=3w-6`. The two parameters are independent. The affine dimension
is therefore `(3m*-5)+1=3m*-4`. No generic-root or generic-rank assumption
enters this proof.

## Hostile controls and the surviving endpoint problem

`check.py` extracts raw coefficients from the original R/J identities and
evaluates literal H rows. Its finite tests are reproducibility oracles; the
symbolic argument above proves the quantified theorem.

* **Nontrivial finite cancellation:** `(d,h,k)=(3,2,3)`, `r=s^9`,
  `kappa=6`, `A1=6s^16+s^9`,
  `G1=s^10+2s^12+5s^13+(5/6)s^6`.
  Here `U2=s^3`. Taking `Xinf=15s^14+5s^7` leaves the G2 principal part
  `-5/(72s^3)`. The single correction `X=Xinf+1/12` removes it and passes
  R0--R2, J0--J2 and all top three P/Q/W membership rows. The predicted
  homogeneous degree boundary is also checked. This is only a layer-two
  control, not an alternative source or full array.
* **Infinity cannot be omitted:** same d,h,k but `r=1`, `kappa=3`,
  `A1=s^12`, `B1=(3/2)s^12`, `G1=-s+(5/6)s^12` pass the first layer.
  Every finite-root test is empty. The P second row forces `deg X<=12`,
  while `Y=(3/2)X+(3/8)s^24` cannot meet the Q bound `deg Y<=21`.
  Thus no common correction exists. This is an exact falsifier of
  finite-root-only gluing, with nonzero forcing preserved.
* **Reviewed two-cubic control:** the exact threshold family at n=2 passes
  the same low-layer R/J/H oracle. Its known later R4 failure is retained;
  nothing here revives it as a full-array survivor.
* **Separate corrections do not suffice even at one root:** take
  `(d,h,k)=(3,3,2)`, `r=s^9`, `kappa=6`, `A1=9s^25+s^14`,
  `B1=6s^16+(2/3)s^5`, `G1=s^10+5s^13+(5/9)s^2`.
  The first rows and caps pass. The R2 congruence forces
  `X=s/6 mod s^9`, whereas J2 forces `X=2s/9 mod s^9`.
  Each equation separately has a polynomial correction, but their common
  local locus is empty. The gcd compatibility test retains this stratum.

**First gap:** (6) does not enforce the intervening power rows, R_(D+2)
linking F to the same complete A/B arrays, polynomial termination, later
J/H rows, or the actual ordinary-t endpoint. All remain required with the
same kappa, same coefficients, and original support p,q,w. In particular
`a0'*b1-a1*b0'=kappa`, `g0=b0^h-lambda*a0^k`, and
`g1=h*b0^(h-1)b1-lambda*k*a0^(k-1)a1` remain imposed. Their chain identity
gives the high endpoint. When b0 is identically zero the high row is
vacuous; it never licenses dropping the low row.

**Surviving conditional suffix:** any full source array lies in (6) and
still satisfies every original endpoint and membership condition. A later
same-array exclusion can use this exact parameterization without losing a
root, resonance parameter, marked infinity condition, or exceptional stratum.

**Next discriminator / changed action:** retire a separate global-patching
or residue obstruction at J2. Profile workers can classify the saturated
local congruences (2), including the hatted infinity test, directly. For
`deg r=3d`, Ahat0 is a unit and infinity solvability is automatic. The
remaining common-mechanism target is a full-power/termination restriction
on the affine fibers (6) that couples to the retained low endpoint; a common
J2 formula or another passing row cannot supply it. Transfer this theorem
to the profile lead and its J2 residue consequence to the delayed-cohomology
lead, without claiming a higher-layer primitive or universal exclusion.

Exact input/output hashes and the additive worktree-patch digest are in
`freeze.json`; the patch contains only this result and its oracle. No source
translation, graph/queue edit, independent-review claim, or promotion is made.
