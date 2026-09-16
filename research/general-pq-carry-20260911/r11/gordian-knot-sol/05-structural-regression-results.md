# R11 structural regression result

2026-09-16. Predictions were frozen first in `04-checker-predictions.md`.

Executed the exact SymPy identities represented by `check_global_euler_torus.py` on four unrelated polynomial Keller automorphisms and `(m,n)=(2,3),(2,5),(3,7)`.

Result:

    PASS: 266 exact assertions

Covered:

- coordinate derivation frame identities;
- `[dP,dQ]=0`;
- `[V,dP]=-m dP`, `[V,dQ]=-n dQ`;
- exact Euler components and divergence;
- polynomial conformal-Hamiltonian potential reconstruction;
- Hamiltonian homological commutator sign;
- commuting second logarithmic torus derivation W;
- rational target coordinates `r=P^a Q^b`, `zeta=Q^m/P^n`;
- `V(r)=r,W(r)=0,V(zeta)=0,W(zeta)=zeta`;
- minimal-polynomial coefficient sign;
- formal cancellation showing `V(WY/Y)=0` when `[V,W]=0` and `VY=alpha Y`.

This is regression/sign evidence only. It does not prove global algebraization of the H9 formal eigenfunction, target integrality, the H10/I1 identification, H9, H10 or JC2.