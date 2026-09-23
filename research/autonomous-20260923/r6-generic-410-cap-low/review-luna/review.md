# Independent review: generic `(4,10)`, `I=1`, `j=1`, marked-cap exclusion at `e=5,...,9`

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** The frozen argument excludes the stated actual-source marked-cap sector at normal indices `e=5,6,7,8,9`. The decisive `e=9` degree-15 companion cannot carry the actual retained and outer peripheral markings. I find no invalid bridge in the finite arithmetic exhaustion or in the fibre-shift character argument. This does not by itself establish an upper bound on `e`, close other `(4,10)` end levels, or imply the unrestricted Jacobian conjecture.

## Frozen inputs

Review target is base commit `cd38ce690f49f54f976d10c424cb0df70f7a04f8`, with `candidate.patch` SHA-256 `1062020254d53611b440b13fbc4e3d33a4b91996409ffddbfce2d02f4b9d7940`. The frozen proof SHA-256 is `78bdb3ec6f657b2d8d6dc37a52b91b4c5790a4bc91a1ddde2ffe010ddf454931`; the exact checker SHA-256 is `b83205f0bd4e436863c4f300c3731451155cb05b577b53abc8e2b81925903b25`. I verified the recorded candidate-patch digest and these input hashes against the packet.

The proof's actual-source inputs are the scoped results it names: the `I=1` R6 source entrance (including `mu=2e`, smooth normalization, and one residue-one missing `A^1` of index `e`), CAP-SI for the special end, and the reviewed Bridge B marked-cap/peripheral reduction. In this cell, the literal first odd exponent is `j=1`; CAP-SI gives `a=2*2*5-j=19`, `c_inf=26`, and `B=ma-c_inf=12`. For `e=5,...,9`, these imply exactly the cap data used in the proof: `G=gcd(e,12)`, `N=e/G`, `A=12/G`, cable fibre `h_*=A m_M-N lambda`, and the source boundary is the actual filled source `S^3`. These dependencies are inputs, not conclusions of this packet. If their reviewed scope is narrowed, the marked-cover deductions below remain conditional on that contract.

## Reconstruction of the marked-cover arithmetic

Write `h_C=19m_0+2ell_0` and `h_0=10m_0+ell_0`. The basis choice `d=h_0=10m_0+ell_0` has determinant one with `h_C`, and `m_0=2d-h_C`. On each outer boundary the cable fibre has order `N`; its lattice therefore has Hermite form `<(ell,beta),(0,N)>`, with outer degree `L=N ell`. The order of `d=(1,0)` in the quotient is `n=ell*N/gcd(N,beta)`, so `q=L/n=gcd(N,beta)` and `q|N`. This supports each use of `q` in the case split; it is not an assumed common slope formula.

The source-star decomposition and embedded `S^3` restrictions are used at their necessary scopes. Filling each purely retained leaf gives an actual one-boundary companion piece `Q_i` in the same `S^3`; homology forces its base genus zero and at most one cone of each order 2 and 5. Retained leaf fillings are regular because the retained meridian acts trivially and `h_0=10m_0+ell_0`. Comparing the raw `(2,5)` orbifold Euler characteristic with the filled base gives

`7r_i=3q_i+E_i`, with `E_i in {10,5,2,-3}`, and `D_i=n_i(q_i+r_i)`.

The ordinary one-boundary cover obstruction is also applicable: a connected cover with one boundary has base degree `q`; embedding its filled piece in `S^3` restricts the base Euler characteristic to `1,1/2,1/5,-3/10`. Since the source base characteristic is `-3/10`, only `q=1` remains. Its fibre is a full `D`-cycle. The relations `x^2=y^5=h_0` then require both a square and fifth root of that cycle, forcing `gcd(D,10)=1`. In particular such a cover cannot have even degree.

The four indices exhaust as follows:

* For `e=5,7`, `G=1`, `A=12`, and the cable equation with the `S^3` homology restriction gives `k=t=1`, `v=0`. The total degree equality forces no retained companion leaves; the single companion is an even-degree one-boundary cover of degree `2e`, which is impossible.
* For `e=6`, `G=6,N=1,A=2`, so `q_i=1`. The companion equation then forces `r_i=0`. For `e=8`, `G=4,N=2,A=3`; `q_i=2` has no permitted integral `r_i`, leaving `q_i=1,r_i=0`. In both cases `sum D_i=sum L_i` forces `k=G`; the cable equation gives one outer boundary and no cone. Its degree `2e` is even, contradicting the ordinary-cover obstruction.
* For `e=9`, `G=3,N=3,A=4`. Homology and the cable equation give `(k,t)=(1,2)` or `(3,1)`. The latter is an ordinary even-degree cover and is impossible. In the former, `sum L_i=12` and `sum D_i=18`. The equation allows only `q=1,r=0` or `q=3,r=2`. For `q=1`, `L=D` is a positive multiple of 3 below 12 and coprime to 10, hence 3 or 9. For `q=3`, `L=3n,D=5n`; the square-root parity rule forces `n` odd, and `D<=18` gives `n=1` or 3. Thus the only total-compatible pair is `(L,D,n,q,r)=(9,15,3,3,2)` together with `(3,3,3,1,0)`. The degree-15 record is the one ruled out by the following actual marking obstruction.

## The degree-15 fibre-shift obstruction

For that record, the degree-15 action of the companion has five cycles of length three for central fibre `h_0`. In the presentation `<x,y | x^2=y^5=h_0>`, the quotient by these fibre cycles has degree five. The single order-two cone and absence of an order-five cone give quotient cycle types `(2,2,1)` for `x` and a 5-cycle for `y`. Normalize the latter as one 15-cycle. The centralizer of `h_0` is `C_3 wr S_5`; an element induces a permutation of the five fibre cycles and a shift in `Z/3` on each one. The sum `tau` of the five shifts is a homomorphism, independent of the chosen origins on the cycles. Since `tau(h_0)=5=2 mod 3`, the relations imply `tau(x)=tau(y)=1` and hence `tau(m_0)=tau(xy^{-2})=2`.

The peripheral data require two retained boundary orbits, each a single `h_0`-cycle of length three on which `m_0` is the identity. The outer boundary has degree nine and contains the remaining three `h_0`-cycles. It has `q=3`, so `m_0` cyclically permutes these three cycles. On this outer orbit `h_0` and `h_C` both have order three and commute; `m_0=2h_0-h_C` therefore has order dividing three. The sum of the three shifts around the cycle of fibre cycles is consequently zero. Thus the outer part contributes zero to `tau(m_0)` as well. All five cycles have now been accounted for, forcing `tau(m_0)=0`, contrary to the group relation. This rules out the degree-15 record as a locally marked companion; the total source assembly is therefore impossible.

This argument uses the actual outer marking: merely ruling out some abstract T(2,5) cover would be insufficient. Here the slope and `N=3` boundary index establish the order-three cable fibre on that outer torus. The contradiction is exact and does not rely on the separate enumeration.

## Exact oracle and scope

I ran `check_monodromy.py`; it reports 135 actions satisfying the normalized `x^2=y^5=h_0` and cone quotient conditions, zero with the required meridian shape `(3,3,3,1,1,1,1,1,1)`, five relaxed controls where the outer cable-fibre marking instead has order nine, and 540 literal lattice-order checks. The enumeration is exhaustive after conjugating the full 15-cycle `y` to standard form: commuting `x` is exactly a permutation of the five `h_0`-cycles with shifts in `Z/3`, and the script checks every involutive quotient permutation with one fixed cycle and every compatible shift choice. Its output corroborates the symbolic character proof; the proof does not depend on the computation.

**Exact scope:** actual plane Keller sources with a complete irreducible A1-normalized nonproper curve in degree frame `(4,10)`, intrinsic `I=1`, the `j=1` marked `C_(2,19)(T(2,5))` end, a finite multibranch point, and the literal smooth one-prime residue-one marked-cap/Bridge B contract, at `e=5,...,9`. No conclusion here gives an upper bound on `e`, excludes other `(4,10)` levels, other R6 sectors, or proves unrestricted JC2. The three-dimensional control is respected: the argument depends on the actual source `S^3` homology and embedded companion pieces.
