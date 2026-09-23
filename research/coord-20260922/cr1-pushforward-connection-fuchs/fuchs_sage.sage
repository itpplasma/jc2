# Function-field side (Sage, GF(p), p=10007): genus g of the line section C_l -> l, places over
# t=infinity, finite ramification.  Fuchs/c_1 prediction: T_fin + t_inf = mu + g - 1 with
# t_inf = (mu - #geometric places over infinity)/2.  T_fin is taken from connection_side.py.
p=10007; F=GF(p)
LINES=[(QQ(3/7),QQ(-2/5),QQ(5/11),QQ(1/3)),(QQ(-4/9),QQ(7/2),QQ(2/13),QQ(-6/5))]
TFIN={'fold':[3/2,3/2]}
for m in range(2,7): TFIN['pp m=%d'%m]=[QQ(3*(m-1))/2]*2
K.<t>=FunctionField(F); R.<Z>=K[]
allok=True
for name in ['fold']+['pp m=%d'%m for m in range(2,7)]:
    for i,(al,be,ga,de) in enumerate(LINES):
        uu=F(al)*t+F(be); vv=F(ga)*t+F(de)
        if name=='fold': G=Z^3+vv*Z-uu; mu=3
        else:
            m=int(name.split('=')[1]); G=Z^m-(uu-vv^2-vv^3); mu=m
        L.<w>=K.extension(G)
        g=L.genus()
        dec=L.maximal_order_infinite().decomposition()   # (prime, residue degree f, ramification e)
        ninf=sum(f for (P,f,e) in dec)
        assert sum(f*e for (P,f,e) in dec)==mu
        tinf=QQ(mu-ninf)/2
        # finite ramification from the different: deg(Diff) = sum (e-1) deg (tame, p large)
        Dfin=L.different(); dD=Dfin.degree()
        rinf=sum((e-1)*f for (P,f,e) in dec)
        rfin=dD-rinf
        ok=(TFIN[name][i]+tinf==mu+g-1) and (rfin==2*TFIN[name][i])
        allok=allok and ok
        print(name,'line',i,'mu',mu,'g',g,'n_inf',ninf,'t_inf',tinf,'r_fin(sage)',rfin,'2T_fin(conn)',2*TFIN[name][i],'c1=',1-g-mu,'OK' if ok else 'FAIL')
print('ALL OK' if allok else 'SOME FAIL')
