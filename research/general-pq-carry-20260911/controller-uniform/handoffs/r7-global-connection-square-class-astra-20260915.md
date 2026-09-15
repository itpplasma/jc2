# R7 global connection handoff

Branch: `worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915`.
Mathematical checkpoint: `216ebabae9f9a363c41b04271b52c8c04343fce9`.
Status: AUTHOR PROOF, not independently reviewed; arbitrary sector OPEN.

Consumers: R7 mixed-origin rows, finite-colength, corrected-system contract,
and any CRT/profile worker. No dependency on H9/H10 is asserted.

Exact hypotheses: FULL corrected normalized scalar GGV solution over C,
m=c=0, b!=0, q monic degree d>=3, A degree 2d, q(0)=q'(0)=0,
A(0)=0,A'(0)=b,[y^2]A=0, both leading roots. Arbitrary complex locations
and all multiplicities retained. Let K be the coefficient field of reduced T.

New theorem: `L_T(A/b)=1+3yT` has unique rational solution. Linear algebra
over K gives A/b in K[y]; monic normalization then gives b,A,q over K.
Consequently T ALONE determines the normalized triple. A full m=0 lift is
exactly a rational solution V of that linear equation with V(0)=0 followed
by the monic-square test `4b[V(1-2yT)-y]=q^2`, b=a/lc(V).

New obstruction: with P=H^2 S, T=N/P, k=(ord_0(T)+2)/2,
tau=[y^(2k-2)]T, the unit `3(4k-3)tau N/(k S)` is a square in the
possibly nonreduced contact algebra K[y]/(H). Its norm must be a square
in K. This is an ACTUAL-field test, not a generic-specialization argument.

Fixed rational CRT profiles T=4y^2/((y-1)^2(y+1)) and
T=9y^2/((y-1)^2(y-1/4)) require rational squares 60 and -3240.
Thus they admit NO full m=0 lift, including exceptional CRT parameters.
These large profiles already violate R6's degree bounds; the new content
is the field obstruction, not a claim that these were viable full solutions.

Supersedes/enhances R6 uniqueness for fixed T,b: b and q are also determined,
and coefficient-field extension freedom disappears at a full solution.
Does NOT supersede the R6 CRT families as LOCAL/POLYNOMIALITY controls.
Does NOT claim m!=0 descent: forcing contains mq. Does NOT claim that
complex roots are real, or that square norm is sufficient.

Checker: check_r7_ggv_global_connection.py, 35 PASS, 0 FAIL, 0.397 s.
No repository-wide gate or independent review has been claimed.
