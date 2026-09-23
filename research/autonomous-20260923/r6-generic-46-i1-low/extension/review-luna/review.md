# Independent Luna proof audit: generic-infinity (4,6), I=1, extension to e=6,7,8,9

**VERDICT: PASS WITH SCOPE.** The frozen extension excludes the stated actual plane Keller source cell at each of `e=6,7,8,9`. Its odd-index argument also excludes every odd `e>=3` at this same source contract. The proof does not establish a global upper bound `e<=9`, and it does not close unrestricted JC2.

## Frozen input

The review target is `research/autonomous-20260923/r6-generic-46-i1-low/extension/proof.md`, at base `09c9d1867d959ce422b64fe24a1f92f0884e4b06`. The proof SHA-256 is `fa5d3dfd34eb386ad6aa53753457c4847a15493e0c64dcc03fd1ba8f78f16c31`; the candidate patch SHA-256 is `74e46bdd18ae4c96f78b0db73d93f59b0856ad57c82c3381da5b9180f39c83b0`. Both match `extension/freeze.json`. The frozen parent proof, parent Luna review, Bridge B proof, and Bridge B Luna review also match the input hashes in that manifest. I wrote only this review.

## Reviewed scope and source adapter

The claim concerns an actual plane Keller source with complete irreducible nonproper divisor, birational normalization of coordinate degrees `(4,6)`, generic infinity, intrinsic finite excess `I=1`, at least one finite multibranch point, and missing normal index `e` in `{6,7,8,9}`. The actual source identities give `mu=2e`, `c=1`, `L=0`; since `c=sum f_j`, there is exactly one missing prime of residue degree one and index `e`, and there are `e` retained sheets. These identities and the contact-unrestricted `I=1` source deduction are covered at arbitrary `e` by the cited Luna-reviewed source extension. No `e=5` point-count argument is extrapolated.

For the generic `(4,6)` end the corner has `m=2`, `(r,s)=(2,3)`, and first nonmultiple exponent `j=1`. The moving-tube separation uses the nonzero linear coefficient, so this is the two-pair case `gcd(m,j)=1`; the literal cable is `C_(2,11)(T(2,3))`. This step depends on the actual plane marked-cap construction (including the actual `S3` source boundary), not merely the abstract curve type. The cap adapter's needed hypotheses are supplied by the same smooth one-prime source and its actual compactification. Bridge B then gives the actual peripheral data

```text
c_inf=14, B=ma-c_inf=8,
pi_*(lambda)=-ell_1-14m_1, pi_*(m_M)=e m_1,
g=gcd(e,8), N=e/g, A=8/g, h_*=A m_M-N lambda.
```

The normal meridian and cap meridian remain distinct. The filling adds a cone of order `A` when `A>=2` and is regular when `A=1`. I find no change of carrier or unsupported framing inference in this transfer.

## Topological and covering lemmas

The one-boundary embedding fact is valid: for a connected compact orientable submanifold `W` of `S3` with torus boundary, Mayer--Vietoris gives `H1(W) direct-sum H1(W') ~= Z^2`; the fundamental-class map gives `H2(W)=0`, and `chi(W)=0` then gives `b1(W)=1`. Thus `H1(W;Z)=Z`. The one-boundary Seifert abelianization has free rank `2b+1`; two cone orders sharing a prime give extra mod-prime dimension and hence torsion. As all cones inherited from the trefoil cover have order two or three, an embedded one-boundary Seifert piece has genus zero and at most one of each order. Its possible orbifold Euler characteristics are exactly `{1,1/2,1/3,-1/6}`.

The even-degree trefoil-cover lemma follows. In a transitive degree-`D` action, centrality of `h=x^2=y^3` gives a common fibre cycle length `k|D`; the induced base orbifold cover has degree `d=D/k` and Euler characteristic `-d/6`. Embedding forces this to be `-1/6`, hence `d=1`, so `h` is one `D`-cycle. For even `D`, an even cycle cannot be the square of a permutation consisting of one cycle: squaring an even cycle splits it into two equal cycles, whereas a square root of a single even cycle would have to be one even cycle. This contradicts `rho(x)^2=rho(h)`.

The retained-leaf formula (2.2) also preserves the actual boundary maps. On an attached pure retained leaf, meridian `m_0` acts trivially and longitude acts transitively; since `h_0=6m_0+ell_0`, the lifted regular-fibre degree is the leaf degree. For a raw connected companion cover of fibre degree `n`, distinguished boundary degree `L`, and `r` such leaves, the total degree is `D=L+rn`. Its base-orbifold Euler characteristic is `-D/(6n)` before the `r` regular caps, so

```text
chi_orb(Q)=-D/(6n)+r=-L/(6n)+5r/6.
```

The S3 star decomposition ensures each filled `Q` is an actual one-boundary Seifert submanifold to which the preceding restriction applies. No unproved universal solid-torus filling rule is used.

## Case exhaustion

For odd `e`, `g=1`, `N=e`, and `A=8`. The cable equation has only `k=0` or `1`. At `k=0`, the actual missing filling leaves a one-boundary Seifert piece with cone orders two and eight, producing 2-torsion in `H1`, impossible. At `k=1`, the cable piece accounts for all `2e` sheets and is a collar, so the whole trefoil exterior lift is a connected degree-`2e` cover with one boundary torus embedded in the actual source `S3`. Since `2e` is even, the cover lemma excludes it. This covers `e=7,9` and, as stated, every odd `e>=3` under the same adapter.

At `e=6`, `g=2`, `N=3`, `A=4`; the equation is `4b+2t+v=4-k`. For `k=2`, the cable collar leaves a one-boundary connected degree-12 trefoil cover, excluded by the even-degree lemma. For `k=1`, the cap creates orders two and four, hence 2-torsion. For `k=0`, the `(0,1,2)` cone case has orders two, two, and four, again torsion. The sole remaining shape `(b,t,v)=(0,2,0)` has two outer boundaries of total degrees three each: the base degree is two, each outer base boundary has degree one, and the fibre degree is three. For each companion, (2.2) with `n|3` gives `D<=4`: if `n=1`, `6chi=-3+5r` and the only allowed solution is `r=1,D=4`; if `n=3`, `6chi=-1+5r` and the only allowed solution is `r=0,D=3`. Their total degree is therefore at most eight, contradicting the required `mu=12`. This counts every retained leaf through `rn`.

At `e=8`, `g=8`, `N=1`, and `A=1`, so cone-order torsion cannot be used. On every outer torus of the distinguished cable component, the actual relations `h_C=11m_0+2ell_0` and `h_0=6m_0+ell_0` give `h_C=2h_0-m_0`. Since `h_C` acts trivially on the entire distinguished cable orbit, the boundary action has `m_0=h_0^2` and `ell_0=h_0^{-11}`. Thus the peripheral orbit equals the `h_0` orbit and has one `h_0` cycle: its boundary degree `L` is the companion fibre degree `n`. Formula (2.2) now gives `6chi= -1+5r`; among `{6,3,2,-1}` only `r=0` is possible. Hence no companion has a retained leaf. By the reviewed star decomposition, no other cable component exists, all sheets lie in the distinguished cable cover, and its degree is `D_*=8+k=16`, so `k=8`. The cable equation forces a collar and leaves the connected degree-16 one-boundary trefoil cover, again impossible by the even-degree lemma.

## First bad bridge

None within the stated scope. The finite equations, fibre-cycle arguments, and outer peripheral calculation preserve all companion components and retained leaves.

## Conditional suffix and non-claims

The topological obstruction remains valid conditionally on the actual source-to-cap entrance. The proof excludes the specified generic `(4,6)`, `I=1` actual plane source cases at `e=6,7,8,9`; the odd argument extends to all odd `e>=3` within that same contract. It does not prove an upper bound on `e`, treat even `e>=10`, other degree types, `I>=2`, reducible support, singular normalization, or unrestricted JC2. No global `e<=9` coverage claim is supported by this review.

**REOPENING CONDITION:** a concrete failure of the arbitrary-`e` actual marked-cap adapter, the Bridge B peripheral data in the actual source frame, or the S3 incidence-star decomposition would reopen this extension.
