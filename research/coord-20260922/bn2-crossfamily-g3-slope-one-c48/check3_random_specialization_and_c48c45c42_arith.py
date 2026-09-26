import sympy as sp, random
random.seed(7)
T = sp.symbols('T')

def rrat():
    return sp.Rational(random.randint(1,20), random.randint(1,7))

for trial in range(3):
    b,beta4,z = rrat(), rrat(), rrat()
    S = T + beta4
    H = S**17*(b*S)          # a=0 case (forced), generic nonzero b
    K91 = z*S**26
    br = sp.expand(36*H*sp.diff(K91,T) - 55*sp.diff(H,T)*K91)
    print("trial",trial,"z!=0 => bracket91 nonzero poly (deg,lead):",
          sp.degree(br,T), sp.LC(br,T))

# weight-90: with a=0 forced, if d!=0 (random), bracket90 should be nonzero
for trial in range(3):
    b,c,beta4,d = rrat(), rrat(), rrat(), rrat()
    S = T + beta4
    H = S**17*(b*S)
    K = S**26*(c*S+d)
    br90 = sp.expand(2*H*sp.diff(K,T) - 3*sp.diff(H,T)*K)
    print("trial",trial,"d!=0 => bracket90 identically zero?", sp.expand(br90)==0, "  d=",d)

# Part 2(b): arithmetic check of the -72 bracket coefficient and in_w(Q)
val = 72*35 - 24*108
print("\n72*35 - 24*108 =", val)

# 2G=4d check for C42,C45,C48
for name,G,t24 in [("C42",42,-12),("C45",45,-6),("C48",48,0)]:
    d=24
    print(name, "2G=",2*G, "4d=",4*d, "equal?", 2*G==4*d, " 2G-4d=t24?", 2*G-4*d==t24)
