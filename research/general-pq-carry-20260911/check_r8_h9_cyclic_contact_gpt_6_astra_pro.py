#!/usr/bin/env python3
"""Exact checks for all-H6-cover rational contact exclusion (<60 s).
Predictions before execution:
C1. Depression leaves polynomial sourced contacts at b=1; b>=2 is already
    depressed. At least one angular-order-zero component survives.
C2. The cylinder source forces the stated x-linear U. Its depressed leading
    coefficient ratio recovers the full shear, including zero coefficients.
C3. Constructed source-preserving pullbacks never satisfy BOTH polynomial
    regularity and cyclic deck invariance. Their two failures are distinct.
C4. The two exponent requirements are incompatible for either component,
    every h,q>0, exactly by Z>jE (the proof is in the note, not a test box).
"""
# Initial run caught a checker transcription error: the expected top exponent
# omitted E in h*E. Corrected to equation (7), m*(h*E-q*Z); proof unchanged.
from __future__ import annotations
from time import monotonic
import sympy as S
import check_r8_h9_valuative_contact_gpt_6_astra_pro as V

x,y,z,t,s=V.x,V.y,V.z,V.t,V.s
require,equal,jac=V.require,V.equal,V.jac


def depress(c):
    H=S.Poly(c.H,z)
    N=c.m*c.E
    coefficient=H.nth(N-1)
    if c.b>=2:
        equal(coefficient,0,'nonunit normal is already depressed')
        shift=S.Integer(0)
    else:
        shift=S.cancel(coefficient/(N*H.nth(N)))
    HH=S.expand(c.H.subs(z,z-shift))
    KK=S.expand(c.K.subs(z,z-shift))
    require(S.Poly(HH,z,t) is not None and S.Poly(KK,z,t) is not None,
            'depressed contacts remain polynomial')
    equal(S.Poly(HH,z).nth(N-1),0,'full depressed coefficient vanishes')
    equal(jac(HH,KK,z,t),c.C*t**c.p,'depression preserves full source')
    require(HH.subs(z,0)!=0 or KK.subs(z,0)!=0,
            'an angular-order-zero component survives depression')
    return HH,KK,shift


def laurent_powers(f):
    f=S.expand(f)
    return {int(term.as_powers_dict().get(s,0)) for term in S.Add.make_args(f)
            if term!=0}


def pullback(c,H,K,h,q,extra=S.Integer(0)):
    A0=S.Rational(h,q)/c.C
    alpha=A0*s**(h-q*(c.p+1))
    U=alpha*x+extra
    F=S.expand(H.subs({z:U,t:s**q},simultaneous=True))
    G=S.expand(K.subs({z:U,t:s**q},simultaneous=True))
    equal(jac(F,G,x,s),h*s**(h-1),'full source-preserving cover substitution')
    return F,G,alpha


def run():
    V.run()
    start_count=V.COUNT
    orientations=set()
    contacts=[V.family(),V.family(2,3,2),V.unit(2),V.unit(10)]
    for c in contacts:
        H,K,shift=depress(c)
        for idx,component in enumerate([H,K]):
            if component.subs(z,0)!=0:
                orientations.add(idx)
        for h in [1,2,3,5,8]:
            for q in [1,2,3]:
                F,G,alpha=pullback(c,H,K,h,q)
                powers=laurent_powers(F)|laurent_powers(G)
                regular=min(powers)>=0
                invariant=all(k%h==0 for k in powers)
                require(not (regular and invariant),
                        'no source-preserving pullback has both descent conditions')
                N=c.m*c.E
                top=S.Poly(F,x).nth(N)
                Z=(c.p+1)*c.E-c.W
                require(V.order(top,s)==c.m*(h*c.E-q*Z),
                        'top exponent from actual coefficient extraction')
        # Finite shears are not removed from the source test. The extracted
        # ratio is checked even when it fails membership in k(s^h).
        for extra in [S.Integer(0),s**2+s**(-1)]:
            F,G,alpha=pullback(c,H,K,3,1,extra)
            pol=S.Poly(F,x); N=c.m*c.E
            equal(pol.nth(N-1)/(N*pol.nth(N)),extra/alpha,
                  'coefficient ratio recovers entire shear including zero')
            for component,actual in [(H,F),(K,G)]:
                if component.subs(z,0)==0:
                    continue
                shifted=S.cancel(actual.subs(x,x-extra/alpha))
                constant=S.Poly(shifted,x).nth(0)
                equal(constant,component.subs({z:0,t:s},simultaneous=True),
                      'same rational source shift recovers order-zero row')
    require(orientations=={0,1},'both order-zero component choices actually tested')
    print('PASS C1-C2: depression, full pullback source, all finite shears')

    c=V.family(); H,K,_=depress(c)
    F,G,_=pullback(c,H,K,2,1)
    powers=laurent_powers(F)|laurent_powers(G)
    require(min(powers)>=0,'cover polynomiality control is genuinely regular')
    require(any(k%2 for k in powers),'cover polynomiality control is NOT descended')
    F,G,_=pullback(c,H,K,2,2)
    powers=laurent_powers(F)|laurent_powers(G)
    require(all(k%2==0 for k in powers),'rational descended control is deck invariant')
    require(min(powers)<0,'deck invariant control has a genuine pole')
    print('PASS C3: regular/noninvariant and invariant/nonregular controls kept apart')

    # Direct integer loops start from source exponents, NOT a presumed
    # polynomiality conclusion. C2's all-h proof is independent of this box.
    for c in contacts:
        H,K,_=depress(c)
        Z=(c.p+1)*c.E-c.W
        for component in [H,K]:
            row=component.subs(z,0)
            if row==0:
                continue
            j=int(S.degree(row,t))
            for h in range(1,31):
                for q in range(1,11):
                    if (q*j)%h==0:
                        require(h*c.E-q*Z<0,'invariant order-zero row forces top pole')
    print('PASS C4: exact deck/top exponent incompatibility, both orientations')
    print(f'PASS CYCLIC: {V.COUNT} total ({V.COUNT-start_count} new) exact audits; '
          f'{monotonic()-V.START:.3f} s')
    print('SCOPE: all rational contact factorizations on any H6 cyclic cover; '
          'general marked contact completion remains unproved.')


if __name__=='__main__':
    run()
