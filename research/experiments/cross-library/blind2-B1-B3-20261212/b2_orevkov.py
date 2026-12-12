# B2 numerical test on Orevkov's mu=21 boundary tree (data from ../orevkov-flatness-control-20261109/check.py)
import sympy as sp
selfint = {11:-7,17:-3,19:-1,18:-2,16:-3,15:-2,14:-2,13:-2,12:-2,10:-3,9:-2,8:-2,7:-4,0:-1,1:-2,2:-2,3:-4,6:-1,5:-2,4:-2}
chain = [11,17,19,18,16,15,14,13,12,10,7,0,1,2,3,6,5,4]
edges = list(zip(chain,chain[1:]))+[(10,9),(9,8)]
pq = {11:(1,0),17:(7,1),19:(20,3),18:(20,3),16:(20,3),15:(40,6),14:(60,9),13:(80,12),12:(100,15),10:(120,18),
      9:(80,12),8:(40,6),7:(180,27),0:(600,90),1:(420,63),2:(240,36),3:(60,9),6:(0,0),5:(-20,-3),4:(-40,-6)}
E = sorted(selfint); n=len(E)
M = sp.zeros(n,n)
for i in E: M[E.index(i),E.index(i)] = selfint[i]
for i,j in edges: M[E.index(i),E.index(j)] = M[E.index(j),E.index(i)] = 1
m = sp.Matrix([max(pq[i][0],pq[i][1],0) for i in E])   # F^*H for a generic target line aP+bQ+c
d = M*m
k = M.inv()*sp.Matrix([-2-selfint[i] for i in E])      # K_X = sum k_i E_i from adjunction
r = k + 3*m
for i in E:
    I=E.index(i); print(f"E{i:2d} m={int(m[I]):4d} d={int(d[I]):3d} k={int(k[I]):5d} r={int(r[I]):5d}")
print("all d_i>=0:", all(v>=0 for v in d), " all r_i>=0:", all(v>=0 for v in r))
print("dicritical (m=0,d>0):", [E[I] for I in range(n) if m[I]==0 and d[I]>0])
print("sum m_i d_i =", (m.T*d)[0], "!= mu_inf = 21: the line system still has base points (on E19); further point blowups give a morphism")
print("K.E0 check, k_0 =", k[E.index(0)], " expected -3 on the strict line")
