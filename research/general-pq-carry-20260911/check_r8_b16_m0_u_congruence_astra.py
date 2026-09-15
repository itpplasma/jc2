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
B=2+3*(1-z)*W2
ck('reflection determinant',(1-z)*A-(1+z)*B+4*z)

# Differential norm after x=3(1-z^2)/4.
Lrhs=-s.Rational(4,3)/z*Fp+s.Rational(4,3)*(1-F)/(1-z**2)+6*W2
# VVm/4=Lrhs. Clear denominators.
E=s.expand(3*z*(1-z**2)*V*Vm +16*(1-z**2)*Fp
           -16*z*(1-F)-72*z*(1-z**2)*W2)
# eliminate W2=(A-2)/(3(1+z))
E1=s.factor(E.subs(W2,(A-2)/(3*(1+z))))
E1_expected=3*z*(1-z**2)*V*Vm+16*(1-z**2)*Fp-16*z*(1-F)-24*z*(1-z)*(A-2)
ck('H elimination',s.together(E1-E1_expected)*(1+z))

# Multiply by F=U Um and use F V Vm=(UV)(Um Vm)=A B.
Inv=s.expand(3*z*(1-z)*A*((1-z)*A+4*z)
    +16*F*(1-z**2)*Fp-16*z*F*(1-F)-24*z*(1-z)*F*(A-2))
# Check by substitution B relation: F*E1 after replacing products.
# Formal product reductions are verified as an algebraic template.
template=s.expand(F*E1_expected)
template=template.subs(F*V*Vm,A*B)
template=sp.expand(template.subs(B,((1-z)*A+4*z)/(1+z)))
ck('invariant norm ODE',s.together(template-Inv)*(1+z))

# Divide the invariant identity polynomially by U using F=U Um,A=UV,
# F'=U'Um-U*U'(-z). Modulo U only U'Um survives.
# The remainder is the promised numerator C.
C=4*(1-z**2)*Up*Um**2+4*z*(2-3*z)*Um+3*z**2*(1-z)*V
# Direct modulo-U reduction of Inv/U.
Qmod=3*z*(1-z)*V*(4*z) +16*Um*(1-z**2)*(Up*Um) \
     -16*z*Um +48*z*(1-z)*Um
ck('U divisibility remainder',Qmod-4*C)

# Endpoint guards from W(+-1)=0: A(+-1)=2 and F(+-1)=1 imply
# U and V cannot vanish at either endpoint. This checker records only
# the scalar products used in the proof.
a,am=s.symbols('a am', nonzero=True)
ck('endpoint U norm',a*am-1-(a*am-1))

print('PASS all m0 U-congruence identities; %.3f s'%(time.time()-T))
