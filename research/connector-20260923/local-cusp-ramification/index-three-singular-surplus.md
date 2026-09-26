# Index-three singular boundary: exact quotient length and a surplus gap

23 September 2026. **AUTHOR-PROOF; independent Luna review required.** Original research base `15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5`. No authoritative status is changed. This is a separate actual-source restriction for the R5 one-prime e=3 window, not a solution of all singular-normalizer cases.

## 1. Exact source contract and conclusion

Keep the actual finite normalization pi:Y->A2 of a hypothetical noninvertible plane Keller map, with its original open X=A2. Let M be an original missing prime of normal index e=3 and global residue degree f=1. Assume Y is singular at a point of M.

The ADM B2-B3 chart contract already used in the R5 lane supplies:

- M is a smooth affine line and has at most one singular point z of Y;
- at that point the marked pair is (C2,{u=0})/{+1,-1}, with -1 acting on both coordinates;
- the cover is unramified off its origin, including generically on {u=0}.

For e=3, the quotient order is exactly two: ADM B3 gives 2<=g<=e-1 and gcd(g,e)=1. We do not derive the global ADM/BGV chart theorem here. This result inherits that exact source-admission scope; no arbitrary normal singularity is substituted for it.

Let ell(q) be the local finite degree of pi at q in M and beta(q)=ell(q)-3, since f=1 makes every local residue index one.

**Theorem S.** At the singular point, the selected image branch has type (m,2m-1), m>=2, and

    ell(z)=2m,          beta(z)=2m-3.                   (1)

At every smooth point q of Y on M,

    beta(q)=0 or beta(q)>=2.                            (2)

Consequently the entire component contribution satisfies

    W(M):=3+sum_(q in M) beta(q) is either 4 or >=6.    (3)

In particular W(M) is NEVER 5.

**Corollary R5-6.** An actual source with exactly one missing prime, e=3, f=1, and a singular Y cannot have field degree mu=6. The reviewed whole-boundary budget would require W(M)=mu-1=5, contradicting (3). Thus the recorded first lens/edge tuple with e=3, mu=6 is excluded at the stated ADM contract, not merely narrowed by another finite census.

If other missing primes occur, W(M)!=5 remains valid, but mu=6 need not be excluded by this argument alone: an extra index-one prime costs one. Likewise no assertion about e>=4 is made.

## 2. Smooth index-three germs: the required exact calculation

The calculation in `docs/cubic-ramification-and-residue-cover-bound.md` sections 3-4 was reconstructed in `docs/audits/cubic-ramification-luna-20260923.md`. We give the portion needed for (1)-(2) explicitly. Consider a finite smooth surface germ with smooth ramification R and Jacobian u^2 times a unit. Let k be its local residue degree and m the selected image multiplicity.

### Rank one

Choose a target coordinate whose pullback z has nonzero differential and use (z,w) as source coordinates. If z|R has nonzero differential, the germ is the cyclic smooth-branch form and k=1, ell=3, beta=0.

Otherwise R={z=h(w)}, with h(w)=c w^m+..., m>=2, c!=0. The second output G, after subtracting G(z,0), satisfies

    G_w=(z-h(w))^2 A(z,w),         A(0,0)!=0.

At z=0 its integral has order 2m+1, so ell=2m+1. Restricting to R gives leading coefficient proportional to

    integral_0^1 (1-t^m)^2 dt != 0

at the same order. The two image orders are m and 2m+1, which are coprime. Thus k=1 and beta=ell-3=2m-2>=2.

### Rank zero

Both outputs have order at least two. Because their Jacobian has a nonzero quadratic initial form proportional to u^2, their quadratic forms are independent and each has the common factor u. To check this, write the forms as Au^2+Buv+Cv^2 and Du^2+Euv+Fv^2: zero uv and v^2 Jacobian coefficients give AF=CD and BF=CE, while the u^2 coefficient gives AE-BD!=0; hence C=F=0.

A generic linear target coordinate is simultaneously generic on the selected image branch and a nondegenerate quadratic germ. Its two transverse zero branches give analytic source coordinates (a,b) with first output P=ab. The ramification curve is tangent to one axis and has equation a=H(b), H=c b^l+..., l>=2. H cannot vanish identically because P is nonconstant on the selected image branch. The second output obeys

    b Q_b-a Q_a=(a-H(b))^2 A(a,b),        A(0,0)!=0.

Subtract its convergent diagonal series in ab by an analytic target shear. With weights wt(a)=l, wt(b)=1, all lower non-diagonal terms vanish. The weight-2l part is

    A(0,0)*[-a^2/2 - 2c*a*b^l/(l-1) + c^2*b^(2l)/(2l)].

On a=H(b), its leading coefficient is

    -A(0,0)*c^2*(l+1)^2/[2l(l-1)] != 0.

Therefore

    ord(P|R)=l+1,       ord(Q|R)=2l.

Since P is generic on the selected image branch, l+1=k m. Restriction to the axes gives ord Q(a,0)=2 and ord Q(0,b)=2l. Thus the full local degree is

    ell=I_0(ab,Q)=2+2l=2k m.                            (4)

When k=1, m=l+1>=3, so beta=ell-3=2m-3>=3. Along with the rank-one case this proves (2).

When k=2, l+1=2m and l=2m-1; the normalized image orders are m and 2m-1. They are coprime, so there is exactly this one Puiseux pair, and (4) gives ell=4m. This is the branch used upstairs in section 3.

## 3. The quotient row is a degree-tower calculation

At the singular point of the ADM pair, take the ACTUAL uniformizing double cover

    q:(C2,0)->(Y,z)=(C2,0)/{+1,-1}.

Its reduced preimage Rtilde of M is a smooth coordinate line. The restriction Rtilde->M has local degree two: an invariant coordinate along the line is v^2. Since M->B^nu has local degree one, the composite Rtilde->B^nu has local degree k=2.

The composite Phi=pi o q is a finite smooth-to-smooth surface germ. The cover q is etale off its origin, so divisorial ramification is unchanged at a generic point of Rtilde: its index is three. Away from Rtilde there is no critical divisor. Consequently Jac(Phi)=u^2 times a unit. A nonunit extra holomorphic factor cannot have just an isolated zero on a smooth surface, so no point-supported Jacobian correction appears.

Because Phi is invariant under -Id, its differential at the origin is zero. The rank-zero k=2 calculation above applies and gives local degree 4m and image pair (m,2m-1). Degrees multiply under composition of finite germs, and q has degree two. Hence

    2 ell(z)=4m,       ell(z)=2m,       beta(z)=2m-3.

This proves (1). It supplies precisely the exact singular-row length/correction that the earlier Luna audit left conditional on the old QSE calculation. It does not expand that audit's existing verdict; this new degree-tower argument itself awaits review.

## 4. Sum the local costs in the original carrier

The singular point is unique on M. Its surplus in (1) is a positive odd number. If it is at least three, sum beta>=3. If it is one, every other nonzero surplus is at least two by (2), so sum beta is either one or at least three. It can never equal two.

Therefore W(M)=3+sum beta is either four or at least six, proving (3). With a single original missing prime the reviewed whole-boundary source identity is mu-1=W(M), which proves Corollary R5-6. All sums concern the original M and finite normalization; no partial carrier is relabelled as A2 and no auxiliary cover is used in the global budget.

## 5. Controls and source-scope boundaries

For every m>=2 put l=2m-1 and take upstairs

    P=ab,
    Q=-a^2/2 - 2*a*b^l/(l-1) + b^(2l)/(2l).

Then Jac(P,Q)=(a-b^l)^2. Both outputs are invariant under (a,b)->(-a,-b), since l is odd. They descend to the quotient marked pair of section 3. On the critical line the quotient parameter is b^2, the image pair is (m,2m-1), the upstairs local degree is 4m and the downstairs degree is 2m. Thus the positive odd surplus in (1) really occurs; the theorem does not forbid singular cusp germs.

For m=2 this gives a legitimate local e=3, ell=4, beta=1 quotient germ. It does not give a global Keller map with mu=5 or mu=6. The obstruction in Corollary R5-6 is the impossibility of completing its cost to the exact SINGLE-prime whole-source budget at mu=6.

If the global residue degree is greater than one, local k need not be one, and smooth points can have beta=4m-6, including two. Our source theorem assumes f=1 explicitly. If there are more missing primes or a different quotient type, do not reuse (3) outside the stated contract.

## 6. Dependencies and review boundary

Pinned inputs read at `198efd13f2b79602555aac1172ecb3fc59363f64`:

- `docs/audits/cubic-ramification-luna-20260923.md`: its smooth rank-zero reconstruction and exact warning that the singular-row ell,b were not yet supplied by ADM D2;
- `research/unblock-round-20260920/torsion/workers-20260921/ADM-singular-residue/02-result.md`, B2-B3: marked quotient pair, unique singular point, g bounds and diagonal action;
- the original-source budget replacement listed in that audit, not an unreviewed wholesale import of the 8 September notes.

The ADM/BGV source admission is an inherited premise, not re-audited here. The exact quotient length and surplus gap are proved in sections 2-4. A fresh reviewer should check the generic target coordinate in rank zero, the k=2 lift along the marked quotient line, multiplicativity of local degrees, and that the R5 tuple indeed has exactly one ORIGINAL missing prime. No numerical census can replace those checks.
