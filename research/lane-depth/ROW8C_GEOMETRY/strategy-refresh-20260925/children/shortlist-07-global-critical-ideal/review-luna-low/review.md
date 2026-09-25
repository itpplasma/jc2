# Independent Luna Low audit: shortlist 07

25 September 2026. **PASS, scoped to the restriction identity and stated boundary.** The coefficient formula on (x=0), the sign, and the unit-ideal consequence are correct for any polynomial pair with constant Jacobian (1). The result is a necessary condition forced directly by (J=1), not a new obstruction. The frozen m9 boundary data do not determine or constrain the original-coordinate coefficients (p_1,p_0') through the cited common-ring surjectivity result. This audit does not establish a no-go for global critical-ideal methods.

## Independent derivation

Let (S=mathbb C[x,y]), (P=sum_{ige0}p_i(y)x^i), and (Q=sum_{jge0}q_j(y)x^j). With the convention
\[
J(P,Q)=P_xQ_y-P_yQ_x,
\]
we have
\[
P_x=\sum_{i\ge1}i p_i x^{i-1},\quad P_y=\sum_{i\ge0}p_i'x^i,
\]
and the analogous formulas for (Q). The coefficient of (x^n) in (P_xQ_y) is \(\sum_{i+j=n+1} i p_iq_j'\); in (P_yQ_x) it is \(\sum_{i+j=n+1} j p_i'q_j\). Hence
\[
[x^n]J(P,Q)=\sum_{i+j=n+1}(i p_iq_j'-j p_i'q_j).
\]
At (n=0), only ((i,j)=(1,0),(0,1)) occur, giving
\[
J(P,Q)|_{x=0}=p_1q_0'-p_0'q_1.
\]
Thus if (J(P,Q)=1), this polynomial is identically one. It belongs to the ideal ((p_1,p_0')\subseteq\mathbb C[y]), so that ideal is the whole ring. Equivalently (p_1,p_0') have no common complex root. This uses no support hypothesis; it holds for every pair in (mathbb C[x,y]) with exact Jacobian one. For constant (\kappa), the same calculation gives the packet's (n=0) value (\kappa), with all coefficients (n>0) zero.

The quotient identity also matches the restricted gradient ideal: modulo ((x)), (P_x=p_1(y)), (P_y=p_0'(y)), so ((P_x,P_y)S/(x)=(p_1,p_0')\subseteq\mathbb C[y]). Since (\mathbb C) is algebraically closed, a proper ideal in this one-variable polynomial ring has a common root (unless interpreted as the zero ideal, which also has roots); the unit-ideal conclusion is equivalent to absence of a finite critical point on this line.

## What the frozen boundary data constrain

The frozen common-ring result specifies (A=A_0\cap A_1\subset K=\mathbb C(x,y)), its two marked divisors (M_0,M_1), and the actual boundary maps \(\gamma_i(w_i)=(p_i(w_i),q_i(w_i))\). It proves arbitrary independent restrictions to (M_0,M_1) and arbitrary finite transverse jets in (A), preserving the seven target root values and contacts. Its restriction maps concern elements of the embedded chart ring (A) and the chart parameters (w_i).

The divisor (x=0\) is an ordinary affine source line, not either (M_i); indeed (w_i=x-t^{-2}) or (x-t^{-2}-t^{-1}) on the charts. The cited lifting/surjectivity statement neither identifies boundary values with (p_1,p_0') on (x=0), nor asserts the lifts lie in (S), nor imposes (J=1). Consequently it gives no forced common root on (x=0), and also no theorem that such a root can or cannot occur for all polynomial mates. The author's distinction between chart derivative pairs \((p_i',q_i')\) on (M_i) and the pair \((p_1,p_0')\) on (x=0) is correct.

## Novelty and consumer limit

The identity is exact and may be retained as a universal necessary coefficient condition for an exact Keller mate. It is just the (x^0) coefficient of (J=1), so it is not an independent invariant derived from m9 support or the two boundary maps. Since it rules out a common root for any exact mate, it cannot by itself yield the proposed obstruction; a contradiction would require an additional source theorem forcing such a root from the m9 constraints. The frozen boundary interpolation does not supply that bridge.

Accordingly, the author's checkpoint conclusion is valid only as a report that this proposed divisor restriction has not produced the desired tail-independent obstruction from these inputs. Do not promote it to a global no-go for critical-ideal methods, to an impossibility theorem for m9 mates, or to a classification of other divisors. The precise useful consumer is a bookkeeping necessary condition: any future m9-specific argument that forces a common zero of ((p_1,p_0')) would immediately contradict (J=1).

## Freeze and hashes

The author's freeze is internally consistent: base commit `52d985dbccd3bfedf415b08da0ffc47306dfb8f0`; tracked patch digest before the child artifact is the empty-patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The review was checked against the exact bytes named in that freeze. Input SHA-256 values:

| Input | SHA-256 |
|---|---|
| `theorem-shortlist.md` | `2150ef5a216000b0d82027ccc07379163473be08a4ed47a475f5cc10ef79495a` |
| `evidence-index.md` | `80ea263689f416407710d96c7b478ee1fbb1718d0ed9d73aa03251d4952b7d9a` |
| `sources.json` | `e50eaf7b1023fbc6983a50b044195b33c4b26a64481a4e9092293954115801a7` |
| `continuation-common-ring-20260925/result.md` | `2645fd3375256c8caebdfaccae86f309d7877274a8624397b318b62fd8c3cd6b` |
| `nonlinear-rh/continuation-20260925/result.md` | `2cd6cdf4456c95b04854f4ac6fcf17a9494873049d8aa1628dd9567d3b403e71` |
| `nonlinear-rh/review-independent-luna-20260925/review.md` | `2df7d61e2dd93ade2444849ca52214f77f52b3db6f6a83bb1ae3cce745e1cedc` |
| archived `row8c-multichart-support-low/proof.md` at `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` | `fa4a5afe6f85d0016fa791e0cc4e0744db19efb6af79b8e2a0045ec4e5a11c28` |
| archived `row8c-multichart-support-low/review-luna/review.md` at same ref | `ca519fa9d9dda8f21bd70777c252b360af269bbd139608c8a34e5afa52bab30d` |

Author artifact hashes at audit time: `freeze.json` `d652c5ab5e0664fd82016822c10ec2b29932452148ee4b94a2f4fefad7657ac5`; `result.md` `8d0cde8844947e6de196513d237e7bda544ff44430f89f0036a5b0b2b149f59e`. Review SHA-256 is to be computed after this file is written.
