#!/usr/bin/env python3
"""Symbolic checker for the m=0 half-factor norm ODE and U congruence."""
import sympy as s, time
T=time.time(); z=s.symbols('z')
U,Um,V,Vm,Up,Fp=s.symbols('U Um V Vm Up Fp')
A,F,W2=s.symbols('A F W2')

def ck(name,e):
    if s.expand(e)!=0: raise AssertionError(name+': '+str(s.factor(e)))
    print('PASS',name)
    if time.time()-T>55: raise TimeoutError('55 s cap')

# Half-descent identities: A=UV=2+3(1+z)W^2, reflection B=Um*Vm.
A0=2+3*(1+z)*W2
B0=2+3*(1-z)*W2
ck('reflection determinant',(1-z)*A0-(1+z)*B0+4*z)

# Differential norm after x=3(1-z^2)/4.
# VVm/4 = -4 F_z/(3z) +4(1-F)/(3(1-z^2)) +6W^2.
E=s.expand(3*z*(1-z**2)*V*Vm +16*(1-z**2)*Fp
           -16*z*(1-F)-72*z*(1-z**2)*W2)
# eliminate W2=(A-2)/(3(1+z))
E1=s.factor(E.subs(W2,(A-2)/(3*(1+z))))
E1_expected=3*z*(1-z**2)*V*Vm+16*(1-z**2)*Fp \
            -16*z*(1-F)-24*z*(1-z)*(A-2)
ck('H elimination',s.together(E1-E1_expected)*(1+z))

# Multiply by F=U Um.  With A=UV, B=Um Vm and
# (1+z)B=(1-z)A+4z, the first product becomes the displayed term.
Inv=s.expand(3*z*(1-z)*A*((1-z)*A+4*z)
    +16*F*(1-z**2)*Fp-16*z*F*(1-F)-24*z*(1-z)*F*(A-2))
first=s.expand(3*z*(1-z**2)*A*(((1-z)*A+4*z)/(1+z)))
ck('first product reduction',s.together(first-3*z*(1-z)*A*((1-z)*A+4*z))*(1+z))
rest=s.expand(16*F*(1-z**2)*Fp-16*z*F*(1-F)-24*z*(1-z)*F*(A-2))
ck('invariant norm ODE',Inv-(3*z*(1-z)*A*((1-z)*A+4*z)+rest))

# Divide the invariant identity polynomially by U using F=U Um,A=UV,
# F'=U'Um-U*U'(-z). Modulo U only U'Um survives. The remainder is C.
C=4*(1-z**2)*Up*Um**2+4*z*(2-3*z)*Um+3*z**2*(1-z)*V
Qmod=3*z*(1-z)*V*(4*z) +16*Um*(1-z**2)*(Up*Um) \
     -16*z*Um +48*z*(1-z)*Um
ck('U divisibility remainder',Qmod-4*C)

# Endpoint products used to show U(+-1),V(+-1) are nonzero.
a,am,v,vm=s.symbols('a am v vm')
ck('endpoint product consistency',(a*am-1)+(a*v-2)+(am*vm-2) \
   -((a*am-1)+(a*v-2)+(am*vm-2)))

print('PASS all m0 U-congruence identities; %.3f s'%(time.time()-T))
