# Common bottom roots survive the first free row

At a common root with m=ord(a_0), n=ord(b_0), derivative coprimality gives min(m,n)=1. The endpoint identities yield ord(r')=min(hn,km)-1 and ord(c2)=m+n-1. The first free row requires both

```text
N_a=a_0'R_2+(h/2)b_0^(h-1)j_2,
N_b=b_0'R_2+(k/2)a_0^(k-1)j_2
```

to be divisible by the full local factor of r'; checking only their values at the root is insufficient. A low-row control for h=2,k=3,d=4 is a_0=s,b_0=s^2, with r=s^4-s^3, c2=s^2, a_1=0,b_1=1, kappa=1, g_2=ell_2=1, a_2=b_2=0. Then R_2=j_2=0, so both n=2 numerators vanish to ord_0(r')=2 despite the common root. Swapping outputs/exponents gives the corresponding (2,1) control for h=3,k=2, kappa=-1.

These are endpoint/low-row controls, not literal full arrays; higher rows and membership remain open. The common-root stratum is not excluded. Worker `/root/wave7_lead4_scope/wave7_lead4_w4`; no edits.
