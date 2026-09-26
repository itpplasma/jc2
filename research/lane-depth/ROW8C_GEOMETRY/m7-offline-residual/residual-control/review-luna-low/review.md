# Independent review: m=7 equation-level residual family

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** The stated family and the degree \(4k\) calculation are correct over \(\mathbb C\), with multiplicities retained. The claim is an equation-level target-curve construction. It gives no actual Keller pair, actual normalizer prime, or source-ledger assignment.

## Freeze and evidence

The frozen base '1ff40d382b9ffa295d94fac0f0531bd9b5b7d024' exists and is the reviewed checkout base. The candidate digest matches freeze.json: '755e85a81f0b4bafc73d6184560c4838a89bdcf24960f4f5a794ee2ea3df18c9'. All frozen evidence/input digests checked here (prior result, source packet, full-residual result, source-bound review, and resultant review) match their recorded SHA-256 values. The source packet and reviews delimit the target-only control from the actual m=7 carrier and retain the complete \(T_{iB}\) ledger.

## Independent reconstruction

At the chosen frame, \(d=1\), \(A=3/4\), \(K=1/4\), and \(x_*=-K/A=-1/3\). Direct substitution of \(p=z^2,\ q=z^3+z\) gives
\[
h_0=2z^4+z^2,\qquad h_1=2z^4+\tfrac74z^2+\tfrac14.
\]
Thus after \(z=t^k\), \(H_{0,k}=t^{2k}(2t^{2k}+1)\) and \(H_{1,k}=2t^{4k}+\tfrac74t^{2k}+\tfrac14\), both of degree \(4k\). On \(\mathbb P^1\) their zero divisors on \(\mathbb A^1\) have degree \(4k\), equivalently their unique pole at infinity has order \(4k\).

For \(H_0\), the zeros have \(z^2=0\) or \(-1/2\); none has \(P=z^2=-1/3\). For \(H_1\), setting \(w=z^2\) gives \(8w^2+7w+1=0\), with roots \((-7\pm\sqrt{17})/16\). Substitution \(w=-1/3\) would imply \(\pm3\sqrt{17}=5\), impossible. Both roots are distinct and nonzero, so the four \(z\)-roots are distinct; under \(z=t^k\), each has \(k\) simple preimages. For \(H_0\), zero has order \(2k\) at \(t=0\), and the two roots of \(z^2=-1/2\) each contribute \(k\) simple preimages. Hence all \(4k\) zeros, counted with multiplicity, are off the line.

The map \(\mathbb A^1_t\to\mathbb A^1_z\), \(z=t^k\), is finite: \(\mathbb C[t]\) is free of rank \(k\) over \(\mathbb C[z]\) with basis \(1,t,\ldots,t^{k-1}\). The target parametrization is birational since \(z=q/(p+1)\) on \(p+1\ne0\), has coordinate degrees \((2,3)=(2n,3n)\) for \(n=1\), and satisfies the stated leading-ratio identity. The common-frame identities also persist by substitution, including \(H_1-H_0=\tfrac34\Delta_k\) and the stated resultant. At \(\Delta\) roots, \(H_0=H_1=-1/9\).

## Carrier and first gap

The finite cover and the stated Chau-normalized target-curve data suffice for the asserted abstract family: pulling back a degree-four zero divisor through this degree-\(k\) map gives degree \(4k\). They do not satisfy or instantiate Chau's original-source theorem as a Keller source; that theorem's Keller-map/nonproper-component hypotheses cannot be supplied by a parametrized target curve. The candidate explicitly respects this boundary, so **no bad bridge occurs within its claim**.

The first missing bridge for any source-level use remains an adapter from this equation-level curve and cover to one original polynomial Keller pair, its actual finite normalizer, and an actual prime \(B\to\Gamma_3\), followed by an estimate assigning/controlling all off-line zeros and every retained-source, other-missing, and exceptional term of \(T_{iB}\), with signs of \(a_B\) preserved. The reviewed source bound and resultant checkpoint do not provide that estimate.

**Surviving conditional suffix:** for every \(k\ge1\), this fixed m=7 equation frame admits the displayed finite degree-\(k\) cover, and each individual cubic restriction has exactly \(4k\) off-line zeros counted with multiplicity. This shows the equation-level degree scales with cover degree. No actual-source counterexample, full-ledger bound, normalizer-prime claim, or JC2 consequence follows.
