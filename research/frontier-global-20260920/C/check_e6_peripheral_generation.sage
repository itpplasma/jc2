B=BraidGroup(5)
a,b,c,d=B.gens()
L0=a*b*c*b**-1*a*b*c*b*a*b**-1*c*b
L1=d*c*a*d**-1*c*d*a**-1
L2=b**-1*c**-1*b*d*b**-1*c*b
L3=a*b*c*b**-1*d*b*c**-1*b**-1*a**-1
L4=a*d*c*a**-1*b*a*c**-1*d**-1*a**-1
L5=a*d*c*b*a*b*a**-1*b**-1*c**-1*d**-1*a**-1
E=b**-1*c**-1*d*c*b
V=d*c**2*d
beta=b*a*c*b
K=beta**-1
W=K*(b*a**2*b)*K**-1
checks={
 'L5=a':L5==a,
 'L2=E':L2==E,
 'L4=E':L4==E,
 'c*L1=V':c*L1==V,
 'K*a*K^-1=c':K*a*K**-1==c,
 'K*c*K^-1=a':K*c*K**-1==a,
 'K*d*K^-1=E':K*d*K**-1==E,
 'a E a=E a E':a*E*a==E*a*E,
 'E V E^-1=b c^2 b':E*V*E**-1==b*c**2*b,
 'K(b a^2 b)K^-1=a(b c^2 b)a^-1':W==a*(b*c**2*b)*a**-1,
 'K(b a^2 b)K^-1=(aE)V(aE)^-1':W==(a*E)*V*(a*E)**-1,
}
for i,L in enumerate([L0,L1,L2,L3,L4,L5]):
    checks['L%s commutes with c'%i]=L*c==c*L
for name,value in checks.items():
    print(name,value)
assert all(checks.values())
assert E*d*E**-1 != b*c*b**-1
assert (E*d*E**-1).permutation() == (b*c*b**-1).permutation()
print('Negative control: equal strand permutations do not imply E d E^-1=b c b^-1.')
assert W!=(E*a)*V*(E*a)**-1
print('Mutation control: replacing conjugator aE by Ea gives a false identity.')
print('All exact infinite-braid checks PASS.')
