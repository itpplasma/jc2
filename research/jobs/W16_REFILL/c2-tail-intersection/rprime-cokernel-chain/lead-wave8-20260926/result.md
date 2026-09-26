# R-prime cokernel chain: exact class, no propagation

For one shared row n, the power/Jacobian system is `M_n (a_n,b_n)^T=(R_n,tau_n)^T`, where

```text
M_n=[[-k a_0^(k-1), h b_0^(h-1)],[-n b_0', n a_0']], det(M_n)=n r'.
```

The n=1 row and kappa!=0 imply gcd(a_0',b_0')=1; thus the entries of M_n have gcd 1. Over C[s], its Smith form is diag(1,nr'), so coker(M_n)=C[s]/(r'). A representative is

```text
xi_n = a_0' R_n - (h/n)b_0^(h-1)tau_n mod r'.
```

This retains every root of r' with its full multiplicity, including roots shared with r; no cancellation is lawful. For n>w, `xi_n=-a_0'ell_n+(h/n)b_0^(h-1)j_n mod r'`. The lower-coefficient dependence gives no general propagation to a nonzero kappa multiple that cannot vanish. The known d=4 control satisfies the classes through n=w+1, then fails at the next power row; its gcd(r,r')=1, so it does not test common-root behavior.

No beyond-d=4 extension or full-array conclusion. Next test: derive propagation from an additional same-array identity while retaining all r' valuations. Worker `/root/wave8_lead3_integrality/wave8_rprime_cokernel`; no edits.
