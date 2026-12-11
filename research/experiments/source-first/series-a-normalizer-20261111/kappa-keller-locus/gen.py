# Singular cross-check of ms.py for d <= 4: python3 gen.py d > d.sing; Singular -q d.sing
import sys
d=int(sys.argv[1])
us=[f"u{i}" for i in range(1,d+1)]; ks=[f"k{i}" for i in range(1,d+1)]
print(f'ring R=0,({",".join(us+ks)},c,r),dp;')
print("poly U=1+"+"+".join(f"u{i}*r^{i}" for i in range(1,d+1))+";")
print("poly K=1+"+"+".join(f"k{i}*r^{i}" for i in range(1,d+1))+";")
print("poly E=K^2-K-r-c*U*diff(r*U-r,r);")
print("ideal I=(1-2*c)*u1-1;")
print(f"matrix M=coeffs(E,r); int j; for(j=2;j<=nrows(M);j++){{ I=I+M[j,1]; }}")
print("I=I;")   # coefficient extraction: jet difference times r^j -> set r=1
print("option(redSB); ideal G=std(I); ideal el=eliminate(G,"+"*".join(us+ks)+"); print(factorize(el[1]));")
print("quit;")
