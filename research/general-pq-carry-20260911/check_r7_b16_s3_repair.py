#!/usr/bin/env python3
"""Predictions: full-square contact jets force the principal parts;
the s=3 two-orbit profile forces 2*t^2-6*t+7=0 and
49*w^2-22*w+9=0. Both signs of theta are retained.
This is an exact symbolic certificate, not a finite-degree scan.
"""
import time
import sympy as s
start=time.monotonic(); checks=0

def check(label, truth):
    global checks
    if not truth: raise AssertionError(label)
    if time.monotonic()-start>55: raise RuntimeError('budget')
    checks+=1; print('PASS:',label)

def z(e): return s.cancel(e)==0

# Independent local oracle: type the original square equation, not a
# preassigned contact-principal-part formula. y=1+h retains the marking.
h=s.symbols('h'); y=1+h
b,q1,q2,q3,a2,a3,a4=s.symbols('b q1 q2 q3 a2 a3 a4',nonzero=True)
q=q1*h+q2*h*h+q3*h**3
A=a2*h*h+a3*h**3+a4*h**4
E=s.Poly(s.expand(6*(A-q*q/4-b*y/6)**2-4*y*A*s.diff(A,h)-b*b*y*y/6+b*y*q*q),h)
a2sol=s.solve(E.nth(2),a2)[0]
a3sol=s.solve(E.nth(3).subs(a2,a2sol),a3)[0]
check('square coefficient h^2 gives contact top jet',z(a2sol-3*q1*q1/4))
check('square coefficient h^3 solved',z(E.nth(3).subs({a2:a2sol,a3:a3sol})))
As=A.subs({a2:a2sol,a3:a3sol})
T=(1-(q*q+4*b*y)/(4*As))/(2*y)
lead=s.cancel(T*h*h).subs(h,0)
res=s.diff(s.cancel(T*h*h),h).subs(h,0)
check('square-derived double-pole coefficient',z(lead+2*b/(3*q1*q1)))
check('square-derived simple-pole coefficient',z(res-(4*b*q2/(3*q1**3)-2)))

# The rational function in the cyclic variable is forced by origin and
# infinity, with one contact orbit and one simple-A orbit.
r,theta,t,w=s.symbols('r theta t w',nonzero=True)
zv=s.symbols('z')
tau=theta*zv**2/((zv-1)**2*(zv-t))
contact_lead=s.limit((zv-1)**2*tau,zv,1)
contact_res=s.diff(s.cancel((zv-1)**2*tau),zv).subs(zv,1)
simple_res=s.cancel((zv-t)*tau).subs(zv,t)/r
check('simple-A orbit residue',z(simple_res-theta*t*t/(r*(t-1)**2)))
# Pullback T(y)dy=tau(z)dz/r implies simple residues divide by r.
contact_res_y=contact_res/r
contact_lead_y=contact_lead/(r*r)
check('pulled-back contact residue',z(contact_res_y-theta*(1-2*t)/(r*(1-t)**2)))
yp=s.symbols('y',positive=True)
k=(3*r+1)/2
qactual=yp**k*(yp**r-1)*(yp**r-t)
qprime=s.diff(qactual,yp).subs(yp,1)
qsecond=s.diff(qactual,yp,2).subs(yp,1)
check('direct polynomial-profile first jet',z(qprime-r*(1-t)))
check('direct polynomial-profile second logarithmic jet',z(qsecond/qprime-(4*r+2*r/(1-t))))
bforced=s.solve(contact_lead_y+2*b/(3*qprime*qprime),b)[0]
check('contact leading jet forces b',z(bforced+3*theta*(1-t)/2))
required_res=(2*b*qsecond/(3*qprime**3)-2).subs(b,bforced)
residual=s.cancel((contact_res_y-required_res)*r*(1-t)**2)
check('full contact residue equation',z(residual-(theta*(7-6*t)+2*r*(1-t)**2)))
residual_w=s.cancel(residual.subs(theta,r*w)/r)
relation=s.factor(residual_w.subs(w,(t-1)**2/t**2))
check('contact and simple residues force quadratic in t',z(relation-(t-1)**2*(2*t*t-6*t+7)/t**2))
result=s.resultant(2*t*t-6*t+7,w*t*t-(t-1)**2,t)
check('symbolic resultant at all r',z(result-(49*w*w-22*w+9)))
check('quadratic in w has negative discriminant',s.discriminant(result,w)==-1280)
check('positive complete square',z(result-(49*(w-s.Rational(11,49))**2+s.Rational(320,49))))
k0=s.symbols('k',integer=True,positive=True)
check('all-contact contradiction polynomial',z(4*(4*k0-1)*(4*k0-3)-9*(2*k0-1)**2-(28*k0*(k0-1)+3)))
print(f'PASS: {checks} exact checks; {time.monotonic()-start:.3f} seconds')
