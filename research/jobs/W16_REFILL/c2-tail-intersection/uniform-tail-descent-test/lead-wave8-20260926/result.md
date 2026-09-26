# Uniform tail descent: precise block

**Disposition: precise block in the selected [3,1], delta=1, c2 nonzero, even d>=4 branch.** No H/R/J integer-valued invariant that strictly decreases at each nonzero correction, and no admissible cycle, was established.

For n>w the shared same-array recurrence is

```text
r' a_n = a_0' R_n - (h/n)b_0^(h-1) tau_n,
r' b_n = b_0' R_n - (k/n)a_0^(k-1) tau_n,
R_n=-ell_n, tau_n=-j_n.
```

Membership bounds and finite support provide necessary finite constraints, but they do not supply a monotone integer. The available d=4 control passes membership and these rows through n=7=w+1, then fails at n=8: `[t^8](Q^2-P^3)=2V-3s^2 rho^2 != 0`, since the second term has s-degree 18 and V has degree 12. Its J[t^7] also fails, so it is not a full control or a cycle.

**Next discriminator:** construct a source-compatible invariant from simultaneous complete rows, or a distinct full same-array control. No uniform tail contradiction or W16 conclusion follows. Worker `/root/wave8_lead3_integrality/wave8_uniform_tail`; no edits; independent review not requested for this scoped block.
