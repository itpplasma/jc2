# Independent Luna Max review: third inverse coefficient and GI4–GI7 repair

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** The GI3 exactness criterion and the marked-preserving finite repair through GI7 are correct on the stated first-free original-plane carrier. I found no bad bridge in those claims.

## Frozen inputs

- Source base: `ef5437ca228b6cdd1581662823d130f71e40a428`
- Candidate patch SHA-256: `3bce48baac67f62c80f247c6f16cce44577f84f5eb958399e179aa775b846d5e`
- Proof SHA-256: `4adb9c74615957399abb06adb461ea5321fb68524860c6a7269a739152d4d8cb`
- Independent oracle: `review-luna/independent_oracle.py`, run with `timeout 120 python3 ...`; exit 0.

## Scope and decisive bridge

The carrier is the original polynomial ring `C[x,y]`, in the chart `t=xy`, `B=x^3y^2`, `x=B/t^2`, `y=t^3/B`, with successive charts `E: B=1+ts` and `M: s=tw`. The actual-source hypothesis is an original polynomial pair `P,Q` with `J_xy(P,Q)=kappa != 0`, D0 pole `r=6`, and leading coefficient `a=B^6(B-1)^4`; at the named layers, the support cone and marked E/M contract in the proof apply.

The preceding GI2 theorem supplies the full-Jacobian implication: with `Z=P^(1/6)`, `K=C(B,u)`, and `t=sum v_n Z^(-n)`, the change of variables `(t,B)->(Z,B)` gives

\[
\partial_B Q\vert_Z=\frac{\kappa}{6}\sum_{n\ge1}n\frac{v_n}{B}Z^{-6-n}.
\]

Since an original polynomial `Q` has a Laurent expansion bounded above in `Z` with coefficients in `K`, each coefficient comparison makes `v_n dB/B` exact in `K`. I checked that this is the same original-source hypothesis recorded in the GI2 proof and its existing scoped review at the frozen base; it is not a formal-jet or chart-admission assertion.

For GI3 I independently solved `z=t/u (1+p1 t+p2 t^2+...)^(-1/6)` by truncated coefficient matching. This gives `v3=u^3(p2/6-p1^2/24)`. Substitution of `u=Bw^2`, `w^3=B-1`, `p1=h/[B^3(B-1)]`, and `p2=j/[B^4(B-1)^2]` gives

\[
\omega_3=\left(\frac{j(B)}{6B^2}-\frac{h(B)^2}{24B^4}\right)dB.
\]

Its only finite B-pole is at zero, with residue `j'(0)/6-[B^3]h^2/24`. The cover is unramified at the three points above `B=0`, so each has that same residue; infinity has the negative sum. Thus exactness in `C(w)` is equivalent to `4j'(0)=[B^3]h^2`. The displayed Laurent primitive in the proof verifies sufficiency directly. In particular, `j=1+([B^3]h^2/4)(B-1)` is polynomial and keeps `j(1)=1`, so GI3 can be tuned for every `h` without changing the named E/M data.

For the corrected `h=-(B+3)/2`, `j=1`, the positive primitive differentiates to the stated omega3. The marked mutation `j=1+lambda(B-1)` has residue `lambda/6`, so the residue obstruction is effective when the condition fails.

## GI4–GI7 calculation and support check

The separate oracle does not use Lagrange extraction: it builds the inverse series coefficient by coefficient with finite truncated-series convolution, then takes local Laurent coefficients. For the stated `p1,...,p5`, it reproduces the three-branch `B=0` residues and the `w=0` residues for `n=4,5,6,7`. The results match the four displayed GI equations; `w=0` contributes zero in every case. Solving them gives exactly

\[
K=29/729,\quad L=15883/839808,\quad M=-69853933/2754990144.
\]

All finite residues then vanish. The only finite poles are above `B=0,1`, so the residue theorem gives zero residue at infinity as well; on `P^1_w`, this is sufficient for a rational primitive. Direct coefficient matching also isolates the arbitrary `t^0` coefficient as `u g/6` in `v7`, hence `w^4 g(w^3+1) dw/2`, a polynomial differential.

The correction layers are original polynomials: at exponents `-3,-2,-1`, respectively, they are `K x^3y(B-1)^2`, `-L x(B-1)^2`, and `M x^5y^3(B-1)`. Their E orders `-1,0,0` and M orders `1,2,1` leave the E principal part and `P|_M=w^2` unchanged. The coefficients therefore show a marked-preserving polynomial P-layer set that passes GI1–GI7. They do not show that this P has a Keller mate.

## Novelty, first bad bridge, and limits

This extends the already reviewed GI2 obstruction by identifying the exact next residue condition and a finite triangular repair through GI7. The repair demonstrates that these finite inverse-coefficient tests can all be met while retaining the named local data. The argument uses the full two-variable Jacobian identity on the original plane; it asserts no dimension-free inversion step.

**First bad bridge:** none within the stated scope.

**Non-claims:** no actual Keller mate is produced; passing GI1–GI7 does not imply later inverse coefficients pass. The calculation gives no all-degree support bound, no arbitrary row-8c chart admission, and no consequence for unrestricted JC2.
