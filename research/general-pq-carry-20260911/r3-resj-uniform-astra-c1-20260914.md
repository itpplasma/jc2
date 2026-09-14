Route (B), continuation C1: the separated-gcd sector is empty for every d.

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, at the
explicit sector scope below. The full (Res_j)/(C_d) target remains OPEN.
This strengthens Theorem 4 of `r3-resj-uniform-astra-20260914.md` at parent
87e1f96ce7fd3994ef0da2cc602812892b676602; it does not replace its hypotheses.

```
TERMINAL CLAIM: mu2=0 for every corrected normalized polynomial GGV solution,
  d>=3, both leading roots. This checkpoint excludes only c=0, gcd(g,K)=1.
ESTABLISHED: parent note sections 1,3,4: polynomial reconstruction, g,K,
  W=0 equivalence, Z identity, and the necessary d=3r^2, r>=3, m!=0.
FIRST GAP: full bc!=0 exclusion and the c=0 shared-root/contact case.
FALSIFIER: a separated-sector full solution; a failure of identity (2).
FORBIDDEN INFERENCES: dividing by m without handling m=0; distinct-root
  vanishing as ideal divisibility; W=0 without its separated hypothesis;
  finite degree checks as the degree-independent proof.
CHECK: check_r3_resj_uniform_astra_c1.py; independently differentiate the
  eliminated identities; exact ideal division; leading-coefficient controls.
```

## 1. The new modulus

Use the parent's notation m=mu3, b=mu2!=0, c=[y^2]A=0,
q=gv, p1=gu, g monic, gcd(u,v)=1, r=deg g, K=p2*v-y*u.
Assume gcd(g,K)=1. The parent's Lemma 3 gives W=0. Its Theorem 4 gives
m!=0, d=3r^2, r>=3 and the negative leading root; the m=0 case is already
excluded there. These are necessary conditions, not existence statements.
Put D=g-2yg'. The exact parent identity (16) is

    Z=2gD(m-gv)v'+(g^2D'-3D^2g')v^2
                         -2m(gD)'v+4byD'=0.              (1)

**Theorem.** The separated-gcd sector has no polynomial solution at any
integer d>=3, retaining both leading roots and both m strata.

Proof. In C[y]/(q-m), g is a unit: q=gv and m!=0, so v/m is its inverse.
Consequently v=m/g in that quotient. Substitute in g^2 Z to obtain

    q-m divides F_g,
    F_g=g^2D'(4by-m^2)-m^2g'D(2g+3D).                    (2)

This is polynomial ideal divisibility, including multiplicities. Equivalently,
in the independent polynomial variables g,g',g'',v,v',y,m,b the expression
g^2 Z-F_g is divisible by gv-m. No assertion based only on the roots of q-m
is used. Since g is monic of degree r, D has leading term (1-2r)y^r.
The term 4by g^2D' is the unique contribution of degree 3r to F_g, and

    [y^(3r)] F_g=4br(1-2r)!=0.                           (3)

Thus deg F_g=3r, whereas deg(q-m)=d=3r^2>3r. This contradicts (2).
The parent's separate m=0 argument and leading-root calculation retained
both strata/roots before reducing to the m!=0 branch used here. QED.

In particular the previously surviving separated cases d=27,48,75,...
are excluded by one polynomial-degree argument, not by a finite computation.
The only remaining c=0 sector has gcd(g,K)!=1.

## 2. Independent algebra and prediction record

Before the computation, the prediction was (2) and the exact nonzero leading
coefficient (3). The checker starts with the parent's two eliminated equations
(15), differentiates their expression for K, reconstructs Z, and performs
polynomial division in v. All identities hold with independent jets. The
monic-g checks at r=1..7 are regressions; the proof of (3) is degree-independent.

The predecessor oracle was rerun: 122 PASS, 0 FAIL. The extension in the
combined local checker gave 145 PASS, 0 FAIL. C1's standalone oracle is also
run before publishing. No mathematical prediction failed. Two local edit-script
attempts failed to find the old delivery paragraph; they made no file changes
and were corrected before the successful test run. No repository-wide gate
was run: DNS blocks cloning, and only the packet's files are locally mounted.
No independent model review, graph registration or status promotion is claimed.

## First gap

For bc!=0 exclude the full normalized polynomial-solution locus. For c=0
exclude the remaining contact case (parent (9)--(13)). This checkpoint does
not establish either implication and does not claim a new complete degree
case. In particular d=7 is still undecided here.

## Controls

The original oracle still preserves both leading roots, the homogeneous and
d=3 families, the mu3=0 stratum, all reconstructed constants, GGV's equation-only
non-normalized example, the dense high-row non-solution, and the Abhyankar and
Jacobian-zero controls. The parent's explicit contact control has
 g=y-1, K=(y-1)^2/2, so gcd(g,K)!=1: it is not removed by this theorem.
All other chart controls retain the exact upstream exclusions recorded in the
parent Controls section; no untracked map to the scalar ODE is introduced.
No perfect-power inference is used. The proof never translates y.
