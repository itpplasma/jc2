import sympy as sp
names = ["L","A","B","D0","E","C","M"]
selfint = {"L":0,"A":-2,"B":-3,"D0":-2,"E":-2,"C":-3,"M":-1}
edges = [("L","A"),("A","B"),("B","D0"),("D0","E"),("E","C"),("E","M")]
n=len(names)
idx={nm:i for i,nm in enumerate(names)}
Mat = sp.zeros(n,n)
for nm in names:
    Mat[idx[nm],idx[nm]] = selfint[nm]
for u,v in edges:
    Mat[idx[u],idx[v]]=1; Mat[idx[v],idx[u]]=1
print("Full 7x7 det:", Mat.det())
print("Full eigenvals:", Mat.eigenvals())

sub_names = ["A","B","D0","E","C","M"]
subidx=[idx[nm] for nm in sub_names]
Sub = Mat[subidx,:][:,subidx]
print("6x6 (no L) det:", Sub.det())
print("6x6 eigenvals sign check (all negative?):", [complex(v) for v in Sub.eigenvals()])

# Route 2: ray-based v(x),v(y) for L,A,B,C,D0 via (p,q)=(v(t),v(z)), v(x)=-p, v(y)=q-p
rays = {"L":(1,0),"A":(1,1),"B":(1,2),"C":(1,3),"D0":(2,5),"E":(3,8)}
for nm,(p,q) in rays.items():
    vx=-p; vy=q-p
    print(nm, "v(x)=",vx,"v(y)=",vy)
