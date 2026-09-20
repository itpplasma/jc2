# B0 — Post-endpoint logarithmic resonance: exact identity, but no new constraint

20 September 2026. **CORRECTED AUTHOR ANALYSIS.** B0 remains OPEN.

This file supersedes its initial version at commit `7ed31233`. The no-log
identity is correct, but the initially suggested interpretation as an
additional source-global constraint was too strong. A direct native-degree
calculation shows that its scalar vanishes automatically for every finite
rectangular p,q of the stated degrees. It is therefore a consistency identity,
not a new B0 restriction.

## 1. Setup and correct no-log identity

Use R17 note 10:

    P=x^(ru) p(t,y), Q=x^(su) q(t,y), t=x^(-1),
    p=h^r, h(0,y)=a,
    K=h/a, z=t K^(-1/u),
    q=beta h^s+K^s Theta,
    Theta=sum_(j>=1) T_j z^j.

Put C=r+s and n=uC. For the canonical polynomial potential

    dS=rP dQ-sQ dP-C x dy,

set G=x^u h. Then P=G^r, Q=G^s F with
F=beta+a^(-s)Theta, and exactly

    rP dQ-sQ dP=r G^C dF.

Because G=a z^(-u),

    S_z = r a^r sum_(j>=1) j T_j z^(j-n-1).              (1)

A polynomial S pulls back to a Laurent series in z with finite lower bound,
so its derivative has zero z^(-1) coefficient. Hence

    T_n=0, n=u(r+s).                                      (2)

The identity itself is correct.

## 2. Native residue formula

Coefficient extraction under z=t K^(-1/u) gives

    T_n = Res_(t=0) (q-beta h^s) K^r
                    (1-(1/u)Dlog K) t^(-n-1) dt.          (3)

Since K^r=p/a^r and DlogK=(1/r)Dp/p,

    a^r T_n
      =[t^n]{ p q - q Dp/(ur)
               - beta h^C(1-(1/u)DlogK) }.               (4)

For the last term,
D(h^C)=C(DlogK)h^C and n=uC, so

    h^C(1-(1/u)DlogK)
      =h^C-(1/n)D(h^C).                                  (5)

The coefficient of t^n in (5) is identically zero.

For the finite native term, deg_t p<=ru and deg_t q<=su, so deg_t(pq)<=n.
At coefficient t^n, only the top product can contribute. If it is present,

    [t^n] q Dp/(ur)
      =(ru)/(ur) [t^n]pq
      =[t^n]pq.                                           (6)

If either top coefficient vanishes, both sides of (6) vanish. Therefore

    [t^n](p q-q Dp/(ur))=0.                               (7)

Equations (4)--(7) prove T_n=0 directly from the finite native degree bounds.

## 3. Correct interpretation

The homogeneous diagonal equation at j=n has kernel

    T_n=c a^(-r).

The canonical potential excludes c!=0, but finite native rectangular support
already forces the same c=0. Thus the no-log condition is not independent of
the original finite support.

It remains a useful internal consistency check connecting:
- the all-row generating series,
- the canonical one-form,
- and the finite endpoint degrees.

It must NOT be counted as a new source restriction, a new graph edge, or
evidence that B0 is closer to closure.

The symmetric highest-y identity is equally automatic.

## 4. What survives from the exploration

The calculation clarifies where genuinely new information must enter:
not at the first post-endpoint logarithmic channel, but in a higher/global
coupling that is not already implied by the finite x/y degrees.

The live candidates remain:
- the reviewed negative-face rational-time condition;
- complete repeated/resonant continuation;
- the equilibrium ideal and determinant congruence;
- a source-global intersection/residue calculation at infinity;
- or the reviewed finite-X-orbit endpoint.

No CAS/gate/Lean or independent review is claimed.