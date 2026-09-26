"""Integer witness: all counted constraints hold simultaneously with r>0.
One missing prime (f=1, Gamma a line k=1), one W (F=1, E=mu)."""
mu,k,a,q,f,m,F,E = 2,1,2,1,1,3,1,2
d = q*f*k + F*m                      # infinity identity
chi = mu - a*f*k                     # (E)
s = f*k + F                          # places of C_l at infinity
g2 = 2 - chi - s                     # 2g
cM = (d-3)*q - (a-1)                 # (A) at M places
cW = (d-3)*m + E + 1                 # (A) at W place
G = a*f*0 + 1                        # (G): chi(Gamma\S)=0 (n=1), mu-c_s=1
checks = {"m>=E+1": m >= E+1, "sum EF=mu": E*F == mu, "(U) chi<=0": chi <= 0,
          "g>=0 even-ok": g2 >= 0 and g2 % 2 == 0, "cM>=0": cM >= 0, "cW>=0": cW >= 0,
          "sum c = d(d-3)+chi+s": f*k*cM + F*cW == d*(d-3) + chi + s,
          "(G) mu-1": G == mu - 1}
print(f"d={d} chi={chi} g={g2//2} s={s} cM={cM} cW={cW}")
for n,v in checks.items(): print(n, v)
print("WITNESS CONSISTENT" if all(checks.values()) else "INCONSISTENT")
