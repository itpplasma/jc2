Route (B), continuation C5: a global pole-mass modulus on every c=0 stratum.

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, for the
necessary modulus and the independent no-contact exclusion below.
Full (Res_j)/(C_d): **OPEN**. No bc!=0 exclusion is claimed.

```
TERMINAL CLAIM: b=0 in every corrected normalized polynomial GGV solution,
  d>=3, both leading roots. This checkpoint treats b!=0,c=0, both m branches,
  with arbitrary mixtures and arbitrary multiplicities of contact roots.
ESTABLISHED: original corrected equation, reconstruction and C2's rational
  T identity; C3's origin order (also obtained directly below for m!=0).
FIRST GAP: the allowed mixed-contact pole mass is not excluded. On bc!=0,
  the attempted same modulus retains the explicit q' coefficient (9).
FALSIFIER: a full c=0 solution violating y(q-m)|D^3 J(T) or its degree bound.
FORBIDDEN INFERENCES: the c=0 cancellation at q=m for c!=0; coprimality at
  zero without checking it; a high pole-mass bound as emptiness; W=0 by fiat.
CHECK: check_r3_resj_uniform_astra_c5.py, square equation and generic
  rational-function jets, exact divisibility construction and asymptotics.
```

## 1. The modulus before any contact partition

Assume b!=0,c=0. Use C=q^2-2mq+4by, L=3q^2-3mq+2by and

    R=C/(4A)=1-2yT.

All are the quantities of C2 section 1. The full polynomial reconstruction
makes T rational with poles only at nonzero roots of q. At infinity,

    T=theta/y+O(y^-2), theta^2=d/3,
    theta=1/2-1/(8a), a=[y^(2d)]A.                       (1)

At zero T=O(y^2), for BOTH m branches. For m=0 this is C3 (4), since
ord_0 q=k>=2. For m!=0, the initial conditions give

    C=-m^2+4by+(q-m)^2, 4A=-m^2+4by+O(y^3),
    R=1+O(y^3), T=O(y^2).

Write T=N_T/D in lowest terms, D monic, deg D=h. Then D(0)!=0,
deg N_T=h-1, and h>=3. The latter follows from the zero of order at
least two at zero and the nonzero theta/y term at infinity.

Define the differential expression

 J(T)=m^2(2T-yT'-9yT^2+6y^2T^3)
                         +2by(T+2yT'+2yT^2).            (2)

**Theorem.** The following is a polynomial divisibility with multiplicities:

    y(q-m) | D^3 J(T),
    deg(D^3 J(T))=3h,
    [y^(3h)]D^3 J(T)=2b theta(2theta-1)!=0.               (3)

Consequently every such solution has

    d+1<=3h.                                            (4)

Proof. Substitute A=C/(4R) into the original square equation. Exactly,

 E=C/(8R^3) E_R,
 E_R=2yCR'-2yC'R+3CR-2LR^2+3q^2R^3.

Since C and R are nonzero rational functions, E=0 implies E_R=0.
Put z=q-m. Direct polynomial collection gives

 P:=2y(4by-m^2)R'-R(R-1)[4by-3m^2(R+1)] = z B_R,
 B_R=4yq'R-3zR+6qR^2-3(q+m)R^3-2yzR'.                  (5)

Before imposing E=0 the exact difference is P-z B_R=E_R.
Substitute R=1-2yT: the left side P is exactly -4y J(T).
The rational B_R has denominator dividing D^3. Moreover B_R=O(y^2):
q-m=O(y^2), q'=O(y), R=1+O(y^3), and the terms not containing yq'
cancel at R=1. Since D(0)!=0, D^3 B_R/y^2 is polynomial. Thus

    D^3 J(T)=-y(q-m) [D^3 B_R/(4y^2)],                  (6)

which proves the first assertion without a radical or simple-root shortcut.
No coprimality between D and q-m is required; m=0 is not discarded.

Finally (1) in (2) gives J(T)=2b theta(2theta-1)+O(y^-1).
Neither theta=0 nor theta=1/2 is compatible with theta^2=d/3, d>=3.
As D is monic of degree h, this proves the degree and leading coefficient.
Equation (4) follows. QED.

## 2. What (4) says about the remaining profiles

Let n_c be the total q-multiplicity at contact roots and let s be the
number of nonzero q-roots at which A has a simple root. The full C2
principal-part classification gives the exact denominator degree

    h=2n_c+s, so d+1<=6n_c+3s.                           (7)

There is a short independent exclusion when n_c=0. Then T is proper
and has only simple poles, each of residue 1. Hence T=S'/S, where S is
the squarefree product of those s roots; theta=s and h=s. Equation (1)
forces d=3s^2, while (4) forces 3s^2+1<=3s, impossible for every
integer s>=0. This recovers C1's no-contact/separated-sector conclusion
without assuming m!=0 or a squarefree q.

Together with C3, any surviving c=0 solution must have both contact and
noncontact nonzero roots. Equation (7) still permits such mixtures; it is
not the missing universal exclusion. For m=0, C4 further treats mixtures
whose contact roots are simple, retaining its nonconstant residual S.

## 3. The precise obstruction to the same step on bc!=0

The polynomial reconstruction still defines T and R=1-2yT when c!=0.
Now E=0 implies

    4AR=Cbar,
    Cbar=q^2-2mq+4by+(8mc/3)y^2/q+(16bc/3)y^3/q^2.        (8)

Indeed V=(3/8)q^2 Cbar and E=V-AM with
M=4yA'-6A+L=(3/2)q^2 R. These are direct square and reconstruction
identities, not a new assumption about polynomial solutions.

For m!=0, the coefficient of q' in the derivative Cbar' at q=m is

    [partial_q Cbar]_(q=m)
       =-8c y^2(m^2+4by)/(3m^3),                        (9)

which is not identically zero on bc!=0. In contrast, it was
partial_q C=2(q-m) on c=0. Thus the crucial cancellation of q' in (5)
fails on this stratum. Treating (5) as unchanged there would discard
exactly (9); the independent jet checker detects that error. The m=0
case of (8) has poles at q=0 and cannot be obtained by substituting m=0
into (9). No division by m is made to exclude that branch.

One could instead restrict to partial_q Cbar=0, whose cleared equation is
3q^4-3mq^3-4mc y^2q-16bc y^3=0. No small-degree modulus or polynomial
exclusion on that different divisor is proved here.

## 4. A tested global-residue closure returns only the leading equation

Another attempted closure was to sum the contact principal parts. Let R2
be the sum of residues of 1/q^2 over contact roots, and R1 the sum of
residues of 1/(yq) over those roots. C2's complete principal parts give

    theta=s-2n_c-(2b/3)R2+m R1.

Use the auxiliary rational function e=(M-3q^2)/(2by). At contacts,
e/q^2 has the principal part of
1/q^2-3m/(2byq)+3q'/(bq); at simple A-roots of q its residue is
-3/(2b); at regular A-values it is regular. At zero its residue is
-3/(4b), for both m branches, since e/q^2=3(R-2)/(4by) and R(0)=1.
The coefficient of y^-1 at infinity is (4d-3)a/b. The global residue
identity therefore gives

    (4d-3)a=b R2-(3m/2)R1+3n_c-3s/2-3/4.

Eliminating R1,R2 gives theta+1/2+2(4d-3)a/3=0. But exactly

    theta+1/2+2(4d-3)a/3 = -f_d(a)/(3a).

Thus this particular residue sum is the already imposed leading equation,
not an additional obstruction to a mixed profile. This does not exclude
other weighted or global arguments; it records the exact failed closure.

## 5. Check scope and predictions

The predictions were the exact identities E_R and (5), the factor -4y
in P=-4yJ, the nonzero constant at infinity in (3), and the surviving
q' coefficient (9) on bc!=0. These matched. The first run had one
FAIL in an added off-solution reconstruction oracle: it used +q*J3,
where J3=3yq'+2p-2yp'-q-m. Direct expansion gives
M-(3/2)q^2 R=3q*J3, so the correction is -3q*J3 in the zero test.
The identity on J3=0 used in the proof is unchanged. The final checker
returned 37 PASS, 0 FAIL in 0.494 seconds. A polynomial T=y^2 is also
retained as an exact control: it satisfies the required origin order but
is not proper at infinity, and must not be fed to the degree argument.
The derivative expression alone is not assumed to be divisible by q-m.
The theorem uses all rows of E and the normalized reconstruction.
No new fixed-degree solution decision, independent review, or repository
gate is claimed. The packet-wide target remains OPEN.

## First gap

Exclude the mixed-contact configurations still permitted by (7), and
supply an argument for bc!=0 that retains (9) and the m=0 branch. This
checkpoint neither sets the mixed residual to zero nor turns the failed
extension into a no-go theorem for other possible global arguments.

## Controls

Both leading roots, every contact multiplicity, the m=0 branch and all
reconstruction constants are retained. The known b=0 homogeneous and d=3
families are not contradicted: the leading coefficient in (3) then vanishes.
The arbitrary-b degree-zero family is outside d>=3. C3/C4's structural
non-solutions do not satisfy E and cannot be substituted into (6). No
perfect-power, untracked source/chart map, y-translation or fixed-degree
extrapolation occurs. The earlier Abhyankar and remaining hostile chart
controls retain their original hypotheses and exclusions.
