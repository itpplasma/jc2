# Independent Luna review: [3,1] D+1 continuation

**Verdict: PASS WITH SCOPE.** The algebra in `dplus1.md` is correct under its stated hypotheses: the selected `q_chart=1` carrier, the reviewed [3,1] profile, even `d>=4`, `gcd(h,k)=1`, and `h,k>=2`. It establishes a necessary divisibility consequence and common-root support constraints; it does not solve the supported convolution system, construct a full pair, or prove a contradiction/source admission.

## Reconstruction

Set `F=B^h-A^k=z^D G`, with `A_0,B_0` units in `K=C(s)` and `B_0^h=A_0^k`. For `V=F/A^k`, the selected formal branch is `B=A^(k/h)(1+V)^(1/h)`. Log differentiation gives exactly

`N=h*A*B_z-k*B*A_z=A*B*V_z/(1+V)`.

The coefficient of `z^(p+q-1)` in `N` is `(h*q-k*p)A_p B_q=0`, since `p=dh,q=dk`; thus `deg N<=D`. The exact identity makes `V=O(z^D)`, so `N=O(z^(D-1))`. Consequently `N=z^(D-1)(n0+n1*z)` (allowing either coefficient to vanish); there are no omitted intermediate or higher terms.

Writing `a1=A1/A0`, `b1=B1/B0`, `g1=G1/G0`, expansion gives

`n0=D*B0*A0^(1-k)*G0`,

`n1=B0*A0^(1-k)*G0*((D+1)*(g1-k*a1)+D*(a1+b1))`.

The first power row gives `b1=(k/h)*a1`; the corrected first-row relation gives `g1=(w/p)*a1+Z`. The coefficient of `a1` simplifies to `D/p`, using the displayed scalar identity, so both formulas in `dplus1.md` follow. Substitution of `A0=rho^h`, `B0=rho^k`, `G0=delta*rho^L*S` gives (N31).

The sign is consistent with the corrected continuation: for `S=sigma*x^3*(x-Delta)`, `2*S*(C/x^2)' + S'*(C/x^2)=sigma*Delta*C`, hence `Z=+eta/(sigma*Delta*x^2)`. The earlier `result.md` display has the opposite sign; the continuation explicitly supersedes it, and `dplus1.md` uses the corrected sign. This correction is necessary for the reviewed equations to agree.

Since `N` is formed from polynomial array entries, `n1` is polynomial in `s`. Also `S*Z=eta*(s-a)*(s-b)/(Delta)` is polynomial. With `D/p != 0`, (N31) therefore forces `S*A1/A0` polynomial. Since `A0=gamma^h*S^(dh/2)`, this is exactly `S^(dh/2-1) | A1` in `C[s]` (nonzero scalar factors are units). The exponent and coefficient field are correct.

For the `z^(D+1)` row, `D+1=p+q-1>max(p,q)`, so a term consisting of one positive-index coefficient and otherwise only leading coefficients cannot occur. The full convolution written in the candidate has the correct indices and signs; the row is a genuine supported-array constraint, not a free `A_(D+1)` or `B_(D+1)` variable.

For the common root, the unique formal `h`th root `Phi` of `A`, with constant `rho`, exists in `K[[z]]`. From `B^h=A^k mod z^D`, the unit `B/Phi^k` has constant 1 and `h`th power 1 modulo `z^D`; characteristic zero gives `B=Phi^k mod z^D`. Thus for `max(p,q)<m<D`, both `Phi^h` and `Phi^k` coefficients vanish by actual array support. The inclusive integer interval is `max(p,q)+1 <= m <= D-1`, of length `D-max(p,q)-1=d*min(h,k)-3>=5`; its nonemptiness is equivalently `D-max(p,q)=d*min(h,k)-2>=6`. The two displayed recurrences each have the stated linear leading term in `phi_m`; their lower terms depend only on earlier coefficients, leaving one compatibility condition. No contradiction is asserted.

## Arithmetic artifact

I reran `check_dplus1_identity.py`; its exact-rational output matches the checked-in output (`D=18`, `p=8`, `q=12`, `N[z^17]=144`, `N[z^18]=47`). The script uses `A1/A0=1/2`, and independently constructs the formal square root then directly convolves the powers and `N`; this checks the two coefficient formulas at one rational specialization. Its nonzero formal `B` coefficients beyond `q=12` correctly illustrate why the formal series is not a supported polynomial pair. This is an arithmetic oracle for the identities only, not evidence that a full pair exists or that the general support constraints are feasible.

## Scope boundary

No defect found in the continuation’s claimed derivations after its explicit sign repair. The frozen carrier/profile adapter and all remaining `R/J/H` equations are assumptions/constraints, not newly proved source facts here. The first unresolved bridge remains simultaneous satisfaction of the common-root support zeros, lower `H` rows, and terminal equations by the same finite arrays. No promotion or transfer beyond the stated scope follows.
