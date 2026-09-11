#!/usr/bin/env python3
import sympy as sp
x,y,z,p,M,T,m = sp.symbols("x y z p M T m")
E0=sp.sympify('-26880*pD*xD**8*zD**3 - 184320*pD*xD**5*zD**2 - 147456*pD*xD**3*zD - 221184*pD*xD**2*zD - 98304*pD - 36465*xD**18*zD**7 - 617760*xD**15*zD**6 - 576576*xD**13*zD**5 - 3747744*xD**12*zD**5 - 5854464*xD**10*zD**4 - 9757440*xD**9*zD**4 - 1935360*xD**8*zD**3 - 17418240*xD**7*zD**3 - 10160640*xD**6*zD**3 - 7741440*xD**5*zD**2 - 15052800*xD**4*zD**2 - 3010560*xD**3*zD**2 - 491520*xD**3*zD - 4423680*xD**2*zD - 1843200*xD*zD + 65536*yD**3*zD - 61440*zD',locals={"xD":x,"yD":y,"zD":z,"pD":p,"M":M})
E2=sp.sympify('262144*M*xD**3*zD + 524288*M - 17920*pD*xD**12*yD*zD**5 - 225280*pD*xD**9*yD*zD**4 - 278528*pD*xD**7*yD*zD**3 - 827392*pD*xD**6*yD*zD**3 - 1441792*pD*xD**4*yD*zD**2 - 851968*pD*xD**3*yD*zD**2 - 393216*pD*xD**2*yD*zD - 917504*pD*xD*yD*zD - 98304*pD*yD*zD - 29835*xD**22*yD*zD**9 - 669240*xD**19*yD*zD**8 - 734448*xD**17*yD*zD**7 - 5803512*xD**16*yD*zD**7 - 11227392*xD**14*yD*zD**6 - 24423168*xD**13*yD*zD**6 - 5031936*xD**12*yD*zD**5 - 59480064*xD**11*yD*zD**5 - 51254784*xD**10*yD*zD**5 - 42577920*xD**9*yD*zD**4 - 128522240*xD**8*yD*zD**4 - 49315840*xD**7*yD*zD**4 - 7864320*xD**7*yD*zD**3 - 96583680*xD**6*yD*zD**3 - 101744640*xD**5*yD*zD**3 + 65536*xD**4*yD**4*zD**3 - 17039360*xD**4*yD*zD**3 - 19660800*xD**4*yD*zD**2 - 53084160*xD**3*yD*zD**2 - 18677760*xD**2*yD*zD**2 - 524288*xD*yD**4*zD**2 - 983040*xD*yD*zD**2 - 3932160*xD*yD*zD - 1966080*yD*zD',locals={"xD":x,"yD":y,"zD":z,"pD":p,"M":M})
E3=sp.sympify('4718592*M*xD**5*zD**2 + 18874368*M*xD**2*zD + 12582912*M - 307200*pD*xD**14*yD*zD**6 - 4423680*pD*xD**11*yD*zD**5 - 4816896*pD*xD**9*yD*zD**4 - 20496384*pD*xD**8*yD*zD**4 - 34603008*pD*xD**6*yD*zD**3 - 33030144*pD*xD**5*yD*zD**3 - 9437184*pD*xD**4*yD*zD**2 - 53477376*pD*xD**3*yD*zD**2 - 11796480*pD*xD**2*yD*zD**2 - 12582912*pD*xD*yD*zD - 6291456*pD*yD*zD - 546975*xD**24*yD*zD**10 - 13281840*xD**21*yD*zD**9 - 13755456*xD**19*yD*zD**8 - 127711584*xD**18*yD*zD**8 - 236700288*xD**16*yD*zD**7 - 617278464*xD**15*yD*zD**7 - 100122624*xD**14*yD*zD**6 - 1483001856*xD**13*yD*zD**6 - 1570222080*xD**12*yD*zD**6 - 1043546112*xD**11*yD*zD**5 - 4115521536*xD**10*yD*zD**5 - 2000732160*xD**9*yD*zD**5 - 190709760*xD**9*yD*zD**4 - 3342090240*xD**8*yD*zD**4 - 4871454720*xD**7*yD*zD**4 + 262144*xD**6*yD**4*zD**4 - 1083555840*xD**6*yD*zD**4 - 825753600*xD**6*yD*zD**3 - 3495690240*xD**5*yD*zD**3 - 1912995840*xD**4*yD*zD**3 - 23592960*xD**4*yD*zD**2 + 6291456*xD**3*yD**4*zD**3 - 163184640*xD**3*yD*zD**3 - 660602880*xD**3*yD*zD**2 - 766771200*xD**2*yD*zD**2 - 12582912*xD*yD**4*zD**2 - 106168320*xD*yD*zD**2 - 6291456*yD**4*zD**2 - 1474560*yD*zD**2 - 31457280*yD*zD',locals={"xD":x,"yD":y,"zD":z,"pD":p,"M":M})
E4=sp.sympify('2621440*M*xD**7*zD**2 + 15728640*M*xD**4*zD + 12582912*M*xD**2 + 12582912*M*xD - 156800*pD*xD**16*yD*zD**6 - 2560000*pD*xD**13*yD*zD**5 - 2703360*pD*xD**11*yD*zD**4 - 14376960*pD*xD**10*yD*zD**4 - 24805376*pD*xD**8*yD*zD**3 - 32112640*pD*xD**7*yD*zD**3 - 7864320*pD*xD**6*yD*zD**2 - 59768832*pD*xD**5*yD*zD**2 - 23986176*pD*xD**4*yD*zD**2 - 23068672*pD*xD**3*yD*zD - 28311552*pD*xD**2*yD*zD - 3145728*pD*xD*yD*zD - 2097152*pD*yD - 294525*xD**26*yD*zD**10 - 7722000*xD**23*yD*zD**9 - 7893600*xD**21*yD*zD**8 - 81784560*xD**20*yD*zD**8 - 151299456*xD**18*yD*zD**7 - 448018560*xD**17*yD*zD**7 - 64358400*xD**16*yD*zD**6 - 1093404672*xD**15*yD*zD**6 - 1349208576*xD**14*yD*zD**6 - 796680192*xD**13*yD*zD**5 - 3696136192*xD**12*yD*zD**5 - 2189938688*xD**11*yD*zD**5 - 159744000*xD**11*yD*zD**4 - 3260547072*xD**10*yD*zD**4 - 5867806720*xD**9*yD*zD**4 + 65536*xD**8*yD**4*zD**4 - 1743728640*xD**8*yD*zD**4 - 979107840*xD**8*yD*zD**3 - 4995153920*xD**7*yD*zD**3 - 3823042560*xD**6*yD*zD**3 - 62914560*xD**6*yD*zD**2 + 1048576*xD**5*yD**4*zD**3 - 549519360*xD**5*yD*zD**3 - 1391984640*xD**5*yD*zD**2 - 2321285120*xD**4*yD*zD**2 + 4194304*xD**3*yD**4*zD**2 - 702545920*xD**3*yD*zD**2 - 62914560*xD**3*yD*zD + 6291456*xD**2*yD**4*zD**2 - 39321600*xD**2*yD*zD**2 - 314572800*xD**2*yD*zD - 141557760*xD*yD*zD - 8388608*yD**4*zD - 7864320*yD*zD',locals={"xD":x,"yD":y,"zD":z,"pD":p,"M":M})
F=35*x**8*z**3+240*x**5*z**2+192*x**3*z+288*x**2*z+128
S=x**3*z+2
assert sp.factor(sp.Poly(E0,p).coeff_monomial(p)/F).free_symbols==set()
psol=sp.solve(sp.Eq(E0,0),p)[0]
ABC=[]
for E in (E2,E3,E4):
    num=sp.together(E.subs(p,psol)).as_numer_denom()[0]
    P=sp.Poly(num,y)
    B=sp.factor(P.coeff_monomial(y**4))
    A=sp.factor(P.coeff_monomial(y))
    C=sp.factor(P.coeff_monomial(1)/M)
    assert M not in A.free_symbols|B.free_symbols|C.free_symbols
    ABC.append((A,B,C))
(A0,B0,C0),(A1,B1,C1),(A2,B2,C2)=ABC
a1=sp.expand(C1*B0-C0*B1); b1=sp.expand(C1*A0-C0*A1)
a2=sp.expand(C2*B0-C0*B2); b2=sp.expand(C2*A0-C0*A2)
D=sp.factor(a1*b2-a2*b1)
fac=sp.factor_list(D)[1]
H=[f for f,e in fac if sp.Poly(f,z).degree()==16]
assert len(H)==1
H=H[0]
assert any(sp.factor(f-S)==0 for f,e in fac)
assert any(sp.factor(f-F)==0 for f,e in fac)
assert dict((sp.factor(f),e) for f,e in fac)[z]==2
cc=sp.Poly(sp.Poly(H,z).all_coeffs()[0],x,domain=sp.QQ)
for c in sp.Poly(H,z).all_coeffs()[1:]:
    cc=sp.gcd(cc,sp.Poly(c,x,domain=sp.QQ))
assert cc.degree()==0
assert sp.Poly(H.subs(x,1),z).degree()==16
assert sp.Poly(H.subs(x,2),z).degree()==16
R1=sp.Poly(320*m**16 - 220*m**15 + 444*m**14 + 364*m**13 - 226*m**12 + 363*m**11 - 147*m**10 - 17*m**9 - 109*m**8 - 381*m**7 - 223*m**6 + 168*m**5 - 282*m**4 + 225*m**3 - 66*m**2 - 191*m + 50,m,modulus=1009)
R2=sp.Poly(287*m**16 + 374*m**15 + 334*m**14 + 130*m**13 - 453*m**12 + 305*m**11 + 30*m**10 - 448*m**9 + 151*m**8 - 384*m**7 - 346*m**6 - 289*m**5 + 93*m**4 - 435*m**3 - 74*m**2 - 44*m + 306,m,modulus=1009)
assert R1.degree()==R2.degree()==16
assert int(R1.LC())%1009==320 and int(R2.LC())%1009==287
assert sp.gcd(R1,R2).degree()==0
Dsp=96*x**2-688*x+241
P5=49152*x**5-339968*x**4+531968*x**3-364768*x**2+81228*x-4041
P7=5603328*x**7-34848768*x**6+37057536*x**5+16784640*x**4-57581040*x**3+36512933*x**2-5134788*x-272519
assert sp.gcd(sp.Poly(Dsp,x),sp.Poly(P5,x)).degree()==0
assert sp.Poly(P7,x).degree()==7
Fp=sp.Poly(35*z**3+240*z**2+480*z+128,z,modulus=1009)
Gp_rem=sp.Poly(-143*z**2+368*z-486,z,modulus=1009)
assert sp.gcd(Fp,Gp_rem).degree()==0
print("PASS beta5 s12 r5 e1 certificate")
print("generic resultant gcd mod 1009 =",sp.gcd(R1,R2).degree())
