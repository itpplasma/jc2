# End-degree continuation — 2026-09-25

This continuation refreshes the stale input freeze for the existing m=9 end-degree calculation. It preserves `result.md` and `freeze.json` byte-for-byte. The new manifest records the current parent inputs and every source pin used below.

## Exact input delta

The frozen `source-pins.json` SHA was `695bd7e5b5ab99b059ecbae98970b93a9b8ef382716abd7c24ab4766219b86fe`; its current SHA is `f05ee9444c35b3a0768d8b9614cde0f270107d573317690c70c8b657733c4ed2`. The file now includes the actual-prime-admission result, its freeze and independent review, and updates its scope to include reviewed actual-prime separation and the current finite-sheet, ample-intersection, and elliptic-fiber tests.

The frozen parent `m9-degree-ceiling/result.md` SHA was `5b5c52630de62ecfe21ad8ae730d73c608532bcec4f6d451d5b557d951b1e672`; its current SHA is `cf1ea67b79a7bb01cd689f1c8db0412ffd0b12901a3658ba7441fa3b252a2cde`. The parent now says that reviewed separation excludes the exact marked finite-crossing antecedent for two distinct actual missing primes. It keeps retained-prime, exceptional, and other no-crossing profiles open. It also records that the added capacity tests do not bound the complete source-wide contact sum or the ample-intersection input.

All other direct inputs in the original end-degree freeze retain their pinned hashes. The refreshed manifest records both those hashes and the complete current source-pin list.

## Mathematical impact

The end identity in `result.md` is unchanged. In the m=9 scope, take a generic smooth elliptic member \(\bar E_c\) of the target pencil and write \(s_c=|D\cap E_c|\), where \(D\) is the complete nonproper-value set. The affine base is

\[
E_c\setminus D=\bar E_c\setminus\bigl((D\cap E_c)\cup\{\infty\}\bigr),
\]

so its \(s_c+1\) punctures give \(\chi(E_c\setminus D)=-(1+s_c)\). The actual restriction of the same Keller map to this base is finite étale of degree \(\mu\). If the normalized projective source completion has components of total genus \(G_c\), has \(n_c\) components, and has \(r_c\) total omitted points, multiplicativity of Euler characteristic gives

\[
\mu(1+s_c)=2G_c+r_c-2n_c.
\]

Here \(r_c\) still counts every point over every component of the complete \(D\) and over target infinity. It includes all retained and missing primes and every exceptional branch in the completion. No connectedness assumption is imposed on the source fiber.

The separate \(\Gamma_3\) summand also remains an all-prime identity. A generic \(E_c\) meets \(\Gamma_3\) in four points. For each such point \(p\), avoid the finitely many branch values of all residue maps \(q_w\); for every prime \(w\mid v_3\), let \(\delta_w\) be its residue degree and \(\epsilon_w\) its curve ramification. Then

\[
\sum_{w\mid v_3}\epsilon_w\delta_w=\mu,
\qquad n_p=\sum_{w\mid v_3}\delta_w.
\]

Thus the four points contribute

\[
\sum_{p\in E_c\cap\Gamma_3}(\mu-n_p)
=4\sum_{w\mid v_3}(\epsilon_w-1)\delta_w
=4\left(\mu-\sum_{w\mid v_3}\delta_w\right)
\]

to the compactified curve-cover ramification. The sum keeps every prime, whether retained or missing, and every residue degree.

The old \(72\) figure was conditional on realizing the two marked degree-three slots as distinct actual missing primes with their specified finite incidences, which supplied \(\delta_w\ge3\) and \(\epsilon_w\ge4\). The refreshed separation result rules out that exact antecedent. Therefore this packet asserts no active source lower bound \(\mu\ge24\) from it. The all-prime sum still includes every term; the current inputs do not establish the same local \(3,4\) bounds for retained, exceptional, unmarked, or other no-crossing profiles.

The projective projection formula still retains every horizontal prime \(C_w\) and every component \(V\) contracted to a point:

\[
A^2=\mu,\qquad
A\cdot\phi^*\bar\Gamma_3=3\mu
=\sum_w\epsilon_w(A\cdot C_w)+\sum_Vm_V(A\cdot V)
=3\sum_w\epsilon_w\delta_w.
\]

The contracted terms are recorded and vanish because \(A\cdot V=0\); the horizontal terms are not dropped. This restates the same degree sum and supplies no independent capacity bound. The added finite-sheet, ample-intersection, and elliptic-fiber tests do not alter either end identity or bound the full genera, all other horizontal components of \(D\), the exceptional corrections, or the target-infinity ends. The m=9 chart therefore still yields no uniform upper bound for \(\mu\), and this result asserts neither an unbounded source family nor a source refutation.

## Frontier

**Disposition:** The end-degree derivation is unchanged. The source interpretation of the optional marked-prime cost is narrowed by the refreshed separation result.

**Exact scope:** Generic fibers of the literal m=9 cubic pencil for the same actual Keller source and complete nonproper set \(D\). This is not the historical central-fiber gate, the m=7 case, or unrestricted JC2.

**First gap:** The pinned data give no same-source bound on \((2G_c+r_c-2n_c)/(1+s_c)\) across every component of the complete \(D\), every prime over \(\Gamma_3\), all exceptional and contracted terms, and target infinity. The marked missing-prime crossing cannot fill this gap.

**Next test:** Constrain the simultaneous residue maps \(q_B\) of the retained primes in the same original polynomial source, allowing both \(B_0=B_1\) and \(B_0\ne B_1\). Put their finite-boundary contributions, all other horizontal components, every exceptional correction, and target-infinity ends into the complete generic-fiber ledger; test whether that ledger gives a uniform bound for \(\mu=(2G_c+r_c-2n_c)/(1+s_c)\). Do not use the excluded two-distinct-missing-prime crossing as a source antecedent.
