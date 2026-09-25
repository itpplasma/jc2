# Resonant simple-root branch: the fibre-line consumer is impossible

**Disposition:** exact no-go for using injectivity of `V(s-a)` to consume the resonant branch. A line-level control satisfies the complete fibre power identity, all literal chart-membership rows, and the Jacobian identity along that line, yet has a collision. It fails the first global power coefficient and the transverse Jacobian equation. This does not exclude the resonant full array.

## 1. Degree-divisibility no-go for actual solutions

Keep the reviewed same pair on the actual source plane

```text
S=C[s,t], T=C[u,c], u=1/s, c=s^3*t+s, I=S intersect T,
P,Q in I, J_(s,t)(P,Q)=kappa in C*.
```

Use only the resonant alternative in the reviewed simple-root packet:

```text
k*r_A=h*r_B, r_A=h*n, r_B=k*n, N=d-n>=1,
gcd(h,k)=1, h,k>=2, d even and d>=6.
```
The already-derived exact restriction degrees on the actual affine line `L_a=V(s-a)` are

```text
deg_t(P|L_a)=h*N,    deg_t(Q|L_a)=k*N.
```

These degrees do not divide one another: `hN | kN` would imply `h|k`, and `kN | hN` would imply `k|h`, both impossible for coprime `h,k>=2`.

Suppose `F|L_a` were injective. Gwozdziewicz Theorem 1.1, already checked against the local primary PDF and the exact actual-source hypotheses, would make the unchanged Keller map `F=(P,Q)` a polynomial automorphism. Therefore its restriction to `L_a` would be a polynomial embedding of the line. The Abhyankar–Moh Embedding Line Theorem forces one of the two positive coordinate degrees to divide the other, contradicting `hN,kN`. The theorem is recorded as `GBP12-ONE-PLACE-PENCIL-AND-EMBEDDING` in `docs/literature-statements.yaml` (Theorem 6.9 of García Barroso–Ploski, arXiv:1208.0913v1); its primary PDF is available at that arXiv URL, but is not currently in `literature/`.

Thus in every hypothetical solution of the resonant profile, `F|L_a` is necessarily noninjective. This is an exact obstruction to the proposed one-line consumer, independent of what further global `R/J/H` restrictions do. The higher rows could still eliminate the resonant pair, but cannot make this same-line restriction injective while its stated degree profile remains.

## 2. Explicit exact line-level control

The following instance meets `d=6,h=2,k=3,n=4,N=2`, so `p=12,q=18,L=1,w=8,D=28`. Let

```text
p0(t)=t^4+t^3-t+31/64,
q0(t)=t^6+(3/2)t^5+(3/8)t^4-(25/16)t^3+(1/16)t.
```
Then both values agree at `t=1,-1`:

```text
p0(1)=p0(-1)=95/64,
q0(1)=q0(-1)=11/8.
```
The line map is noninjective, has degrees `4,6`, and its exact restricted power difference is

```text
q0(t)^2-p0(t)^3
= -(249856*t^7+478208*t^6+12288*t^5-526144*t^4
    -77632*t^3+379904*t^2-184512*t+29791)/262144,
```
of degree `7=w-1`. Define

```text
A0(z)=z^12*p0(1/z), B0(z)=z^18*q0(1/z),
G0(z)=z^8*(q0(1/z)^2-p0(1/z)^3).
```
These are polynomials, `ord_z(A0)=8=hn`, `ord_z(B0)=12=kn`, `ord_z(G0)=1`, and the entire fibre-specialized power identity holds:

```text
B0(z)^2-A0(z)^3=z^28*G0(z).
```
So every power coefficient relation after restricting to `s=a` is met, not just a degree estimate.

The line map is also immersive with an exact Jacobian normal 1-jet. Set

```text
R(t)=-4*(876*t^2+1713*t+1052)/2641,
S1(t)=-3*(7008*t^4+17208*t^3+14392*t^2-571*t-3872)/10564.
```
Direct multiplication gives

```text
R(t)*q0'(t)-p0'(t)*S1(t)=1.
```
Thus with `P_s|L_a=R`, `Q_s|L_a=S1`, the restriction of the source Jacobian is exactly 1 at every point of the line, despite the collision.

## 3. Membership-realized 2D extension and first global failures

Take the selected chart generator `c=s+s^3*t` and define one polynomial pair

```text
P(s,t)=p0(t)+c*R(t)+s^6*t^12,
Q(s,t)=q0(t)+c*S1(t)+s^9*t^18.
```
This pair belongs to the literal intersection ring `I=C[t,st,s^2*t,c]`: the first terms are in `C[t]`, the `c` terms are in `(c)`, `s^6*t^12=(s^2*t)^3*t^9`, and `s^9*t^18=(s^2*t)^4*(st)*t^13`. Hence **all** literal membership rows `H_j^P,H_j^Q` hold exactly. Its `t`-leading forms are precisely `(s^3*t^6)^2` and `(s^3*t^6)^3`; on `s=0` it restricts to `(p0,q0)` and has `J|_{s=0}=1` identically in `t`.

This is not a full-system pair. Exact expansion identifies the first global power failure: `Q^2-P^3` has degree `28` in `t`, with coefficient of `t^28` exactly `-3*s^12`; its coefficients of `t^j` for `29<=j<=36` vanish. Since the required `W=Q^2-P^3=t^8 G(s,1/t)` has `deg_t W<=8`, this is the first forbidden high-`t` coefficient, equivalently the `z^8` term in `B^2-A^3` that must vanish because `D=28`. Meanwhile the full Jacobian is not constant off the line: the coefficient of `s*t^0` in `J(P,Q)-1` is `6852/2641`. The example therefore pinpoints the missing work: global off-line power/Jacobian compatibility, not another fibre-line injectivity argument. It does not satisfy the full `R/J` system and is not a Keller pair or source counterexample.

## 4. Scope

The resonant source-line restriction is provably noninjective whenever the stated resonant degrees hold. The explicit control shows that the complete fibre power identity, the full literal membership conditions, and the Jacobian restricted to the line do not repair that issue. The global full-array question remains: eliminate the resonant pair using off-line `R_n` and `E_n` (or another global consumer). No claim is made about injectivity on a different affine line, the full simple-root profile, W16 closure, or JC2.

## Sources

- Reviewed simple-root full-array and fibre result: `research/jobs/W16/delta-one-survivor-lifts/simple-root/result.md`.
- Gwozdziewicz, *Injectivity on one line*, arXiv:alg-geom/9305008v1, Theorem 1.1 and proof, pp. 1–2; local PDF `literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf`.
- García Barroso–Ploski, *An approach to plane algebroid branches*, arXiv:1208.0913v1, Theorem 6.9, p. 24, as recorded in `docs/literature-statements.yaml` under `GBP12-ONE-PLACE-PENCIL-AND-EMBEDDING`.
