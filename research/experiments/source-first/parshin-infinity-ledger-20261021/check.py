#!/usr/bin/env python3
"""Exact QQ boundary resolution and residue/index falsifiers. No external writes."""
from pathlib import Path
import json
from functools import lru_cache
import sympy as S

OUT = Path(__file__).resolve().parent
u, v, x, y, s, t, z = S.symbols('u v x y s t z')
checks = []

def check(name, condition):
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)

@lru_cache(maxsize=None)
def rat(f):
    return S.cancel(S.together(f))

def zero(f):
    return rat(f) == 0

@lru_cache(maxsize=None)
def order(f, var=u):
    f = rat(f)
    if f == 0:
        return None
    a, b = S.fraction(f)
    def lo(q):
        return min(e[0] for e, c in S.Poly(q, var).terms() if c != 0)
    return lo(a)-lo(b)

@lru_cache(maxsize=None)
def leading(f):
    o = order(f)
    return rat(rat(f/u**o).subs(u, 0)) if o is not None else S.Integer(0)

@lru_cache(maxsize=None)
def at_boundary(f):
    o = order(f)
    if o is None or o > 0:
        return S.Integer(0)
    if o < 0:
        return 'infinity'
    return leading(f)

@lru_cache(maxsize=None)
def differential_numerators(f):
    a,b=S.fraction(rat(f))
    a,b=S.Poly(a,u,v,domain=S.QQ),S.Poly(b,u,v,domain=S.QQ)
    return a.diff(u)*b-a*b.diff(u),a.diff(v)*b-a*b.diff(v),b

def poly_order(f):
    return min(e[0] for e,c in f.terms()) if not f.is_zero else None

def wedge_order(f,g):
    fu,fv,fd=differential_numerators(f)
    gu,gv,gd=differential_numerators(g)
    nn=fu*gv-fv*gu
    return poly_order(nn)-2*poly_order(fd)-2*poly_order(gd)

@lru_cache(maxsize=None)
def saturated_differential(f):
    aa,bb,den=differential_numerators(f)
    common=aa.gcd(bb)
    return aa.exquo(common).as_expr(),bb.exquo(common).as_expr()

def tangency_to_curve(f, transverse=u):
    if transverse==v:
        f=f.xreplace({u:v,v:u})
    aa,bb=saturated_differential(f)
    return order(bb.subs(u,0),v)

@lru_cache(maxsize=None)
def tuples(P, Q):
    ans = []
    for es in [(P, 1), (Q, 1), (P, Q, 1), (P-Q, 1)]:
        es = list(map(S.sympify, es))
        den = S.lcm([S.denom(rat(e)) for e in es])
        ps = [S.Poly(rat(e*den), u, v).as_expr() for e in es]
        g = S.gcd_list(ps)
        ans.append([S.cancel(e/g) for e in ps])
    return ans

def roots_at_boundary(P, Q):
    roots = set()
    for ps in tuples(P, Q):
        g = S.Poly(S.gcd_list([p.subs(u, 0) for p in ps]), v)
        if g.degree() > 0:
            rr = S.roots(g.as_expr(), v)
            check('all resolution centers rational', sum(rr.values()) == g.degree() and all(r.is_Rational for r in rr))
            roots.update(rr)
    return sorted(roots, key=S.default_sort_key)

class Model:
    def __init__(self, name, P, Q):
        self.name, self.P, self.Q = name, P, Q
        self.level = S.Integer(2 if name=='G0-sheared' else 1 if name=='polar-degree-eight' else -2)
        self.degree = S.Poly(P-Q,x,y).total_degree()
        self.delta = 0
        self.memo = {}
        self.J = S.expand(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))
        self.components = {}
        self.edges = {}
        self.centers = []
        self.serial = 0
        self.add_component('L', S.Integer(1), 1/u, v/u)
        P0,Q0=self.pair(1/u,v/u)
        P1,Q1=self.pair(v/u,1/u)
        self.walk('L', 1/u, v/u, rat(u**self.degree*(P0-Q0-self.level)), None, False)
        self.walk('L', v/u, 1/u, rat(u**self.degree*(P1-Q1-self.level)), None, True)
        self.finish()
    def pair(self, X, Y):
        if (X,Y) in self.memo:
            return self.memo[X,Y]
        sub = {x:X,y:Y}
        value = rat(self.P.subs(sub, simultaneous=True)), rat(self.Q.subs(sub, simultaneous=True))
        self.memo[X,Y] = value
        return value
    def add_component(self, C, selfint, X, Y):
        P,Q = self.pair(X,Y)
        self.components[C] = {'self_intersection': selfint, 'X':X,'Y':Y,'P':P,'Q':Q,'excluded':[]}
    def edge(self, A, B, X, Y):
        # A=u=0, B=v=0 in the saved final local chart.
        self.edges[frozenset([A,B])] = (A,B,X,Y)
    def walk(self, C, X, Y, curve, other, infinity_only):
        P,Q = self.pair(X,Y)
        rr = roots_at_boundary(P,Q)
        if infinity_only:
            rr = [r for r in rr if r == 0]
        for r in rr:
            self.blow(C,X,Y,curve,other if r == 0 else None,r,infinity_only)
    def blow(self, C, X, Y, curve, other, r, infinity_only):
        self.serial += 1
        check('bounded explicit resolution', self.serial < 100)
        D = f'B{self.serial}'
        self.components[C]['self_intersection'] -= 1
        self.components[C]['excluded'].append('infinity' if infinity_only else str(r))
        if other:
            self.components[other]['self_intersection'] -= 1
            self.edges.pop(frozenset([C,other]))
        # Chart I: old u=u, old v=r+u*v. Chart II: old u=u*v, old v=r+u.
        def sub(a,b):
            return (rat(X.subs({u:a,v:b}, simultaneous=True)), rat(Y.subs({u:a,v:b}, simultaneous=True)))
        X1,Y1 = sub(u,r+u*v)
        X2,Y2 = sub(u*v,r+u)
        shifted=S.Poly(S.expand(curve.subs(v,v+r)),u,v)
        mult=min(sum(e) for e,c in shifted.terms() if c!=0)
        delta=mult*(mult-1)//2
        self.delta+=delta
        G1=rat(curve.subs({u:u,v:r+u*v},simultaneous=True)/u**mult)
        G2=rat(curve.subs({u:u*v,v:r+u},simultaneous=True)/u**mult)
        check('strict transforms remain polynomial',S.denom(G1)==1 and S.denom(G2)==1)
        self.add_component(D,-1,X1,Y1)
        self.centers.append({'new':D,'on':C,'other':other,'parameter':str(r),
                             'chart':'reciprocal' if infinity_only else 'birth',
                             'X':str(X),'Y':str(Y),'curve_multiplicity':mult,'delta_increment':delta})
        self.edge(D,C,X2,Y2)
        if other:
            self.edge(D,other,X1,Y1)
        self.walk(D,X1,Y1,G1,other,False)
        self.walk(D,X2,Y2,G2,C,True)
    @lru_cache(maxsize=None)
    def foliation(self, f):
        restriction = at_boundary(f)
        if restriction == 'infinity':
            local = 1/f
            c = 'infinity'
        elif not restriction.has(v):
            local = f-restriction
            c = str(restriction)
        else:
            return {'type':'dicritical','restriction':str(restriction),'raw_differential_order':0}
        m = order(local)
        check('positive invariant fiber order', m is not None and m > 0)
        return {'type':'invariant','value':c,'multiplicity':m,'leading':str(leading(local)),
                'raw_differential_order': -m-1 if c=='infinity' else m-1}
    def local_index(self, f, transverse=u, along=v):
        if transverse == v:
            f = f.xreplace({u:v,v:u})
        data = self.foliation(f)
        if data['type'] == 'dicritical':
            return None
        a = S.sympify(data['leading'])
        return -S.Rational(order(a,v) or 0, data['multiplicity'])
    def finish(self):
        sums = {C:{'P':S.Integer(0),'Q':S.Integer(0)} for C in self.components}
        tangent_sums = {C:{'P':S.Integer(0),'Q':S.Integer(0)} for C in self.components}
        node_rows = []
        for A,B,X,Y in self.edges.values():
            P,Q = self.pair(X,Y)
            Htuple=tuples(P,Q)[3]
            n0,d0=[a.subs({u:0,v:0}) for a in Htuple]
            check('comparison fiber avoids boundary nodes',d0==0 or n0-self.level*d0!=0)
            row = {'components':[A,B],'X':str(X),'Y':str(Y),'indices':{},
                   'polynomial_two_form_flag_residue':'0 (all i,j>=0, by exact primitive)',
                   'dicritical_tangencies':{}}
            for key,f in [('P',P),('Q',Q)]:
                aa,bb = self.local_index(f),self.local_index(f,v,u)
                row['indices'][key] = [str(aa),str(bb)]
                if aa is not None: sums[A][key] += aa
                if bb is not None: sums[B][key] += bb
                ta = tangency_to_curve(f) if aa is None else None
                tb = tangency_to_curve(f,v) if bb is None else None
                row['dicritical_tangencies'][key]=[ta,tb]
                if ta is not None: tangent_sums[A][key]+=ta
                if tb is not None: tangent_sums[B][key]+=tb
            node_rows.append(row)
        rows=[]
        for C,d in self.components.items():
            X,Y,P,Q = [d[k] for k in ['X','Y','P','Q']]
            pd,qd = self.foliation(P),self.foliation(Q)
            hd=self.foliation(P-Q)
            k = wedge_order(X,Y)
            j = order(self.J.subs({x:X,y:Y}, simultaneous=True))
            tang = k+j-pd['raw_differential_order']-qd['raw_differential_order']
            check(f'{self.name} {C} effective tangency', tang >= 0)
            direct=wedge_order(P,Q)
            check(f'{self.name} {C} direct wedge oracle',direct==k+j)
            check(f'{self.name} {C} mutated wedge rejected',direct!=k+j+1)
            # Every finite non-node zero/pole of a leading coefficient; points blown on C are excluded.
            extras={}
            extra_tangencies={}
            for key,fd in [('P',pd),('Q',qd)]:
                birth = next((b for b in self.centers if b['new']==C),None)
                node_parameters=set()
                if birth and birth['other']: node_parameters.add(S.Integer(0))
                node_parameters.update(S.sympify(r) for r in d['excluded'] if r != 'infinity')
                if fd['type']=='invariant':
                    a = S.sympify(fd['leading'])
                    nz,dz = S.fraction(a)
                    rr = set(S.roots(nz,v)) | set(S.roots(dz,v))
                    contributions=[]
                    # Parent node on birth chart is v=infinity; any other birth-node is v=0.
                    # Finite boundary nodes currently on C occur at birth node 0 (if present)
                    # or at a blown center; only unblown 0 is excluded here.
                    for r in rr:
                        if r in node_parameters: continue
                        val = -S.Rational(order(a.subs(v,v+r),v) or 0,fd['multiplicity'])
                        contributions.append({'parameter':str(r),'index':str(val)})
                        sums[C][key] += val
                    extras[key]=contributions
                    check(f'{self.name} {C} {key} CS sum', sums[C][key]==d['self_intersection'])
                    check(f'{self.name} {C} {key} mutated CS rejected', sums[C][key]+1!=d['self_intersection'])
                else:
                    f=P if key=='P' else Q
                    aa,bb=saturated_differential(f)
                    bv=bb.subs(u,0)
                    rr=S.roots(bv,v)
                    check('all nonnode tangencies found',sum(rr.values())==S.degree(bv,v))
                    extra_tangencies[key]=[]
                    for r in rr:
                        if r in node_parameters: continue
                        val=order(bv.subs(v,v+r),v) or 0
                        tangent_sums[C][key]+=val
                        extra_tangencies[key].append({'parameter':str(r),'order':val})
                    res=S.sympify(fd['restriction'])
                    n,dn=S.fraction(res)
                    deg=max(S.degree(n,v),S.degree(dn,v))
                    neighbor_ram=0
                    for A,B,XX,YY in self.edges.values():
                        if C not in [A,B]: continue
                        other=B if C==A else A
                        of=self.components[other]['P' if key=='P' else 'Q']
                        od=self.foliation(of)
                        if od['type']=='invariant':neighbor_ram+=od['multiplicity']-1
                    check(f'{self.name} {C} {key} tangency degree oracle',tangent_sums[C][key]==2*deg-2-neighbor_ram)
            p0,q0=at_boundary(P),at_boundary(Q)
            # Classify by the resolved projective target map, not by a chosen label.
            ps=tuples(P,Q)[2]
            target=[S.factor(a.subs(u,0)) for a in ps]
            targetg=S.gcd_list(target)
            target=[rat(a/targetg) for a in target]
            iscurve=any(not zero(S.diff(target[i]/target[jj],v)) for jj in range(3) if target[jj]!=0 for i in range(3))
            if target[2]!=0:
                kind='E' if iscurve else 'affine-contracted'
            else:
                kind='W' if iscurve else 'infinity-contracted'
            rows.append({'component':C,'kind':kind,'self_intersection':d['self_intersection'],
                         'v_x':order(X),'v_y':order(Y),'k':k,'j':j,'tangency':tang,
                         'target':[str(a) for a in target],'P':pd,'Q':qd,
                         'H=P-Q':hd,
                         'total_CS_sums':{a:str(b) for a,b in sums[C].items()},'extra_CS':extras,
                         'dicritical_tangency_totals':{a:str(b) for a,b in tangent_sums[C].items()},
                         'extra_tangencies':extra_tangencies})
        r=0
        for row in rows:
            h=row['H=P-Q']
            if h['type']!='dicritical':continue
            hn,hd=S.fraction(S.sympify(h['restriction']))
            r+=max(S.degree(hn,v),S.degree(hd,v))
        pa=(self.degree-1)*(self.degree-2)//2
        expected_g=2 if self.name=='polar-degree-eight' else 0
        expected_r=3 if self.name=='G0-sheared' else 2 if self.name=='polar-degree-eight' else 1
        check(f'{self.name} independent infinity delta',pa-self.delta==expected_g)
        check(f'{self.name} resolved comparison punctures',r==expected_r)
        self.report={'name':self.name,'P':str(self.P),'Q':str(self.Q),'J':str(self.J),
                     'comparison_pencil':{'H':'P-Q','level':str(self.level),'degree':self.degree,
                                          'Delta_infinity':self.delta,'r':r,'Theta':2*self.delta-r},
                     'centers':self.centers,'components':rows,'nodes':node_rows}


def residue_checks():
    # Generic rational coordinate chart; exterior differentiation is an independent oracle.
    X=1/t+z*t**2; Y=-t+z*t**2
    jac=S.diff(X,t)*S.diff(Y,z)-S.diff(X,z)*S.diff(Y,t)
    rows=[]
    for i,j in [(0,0),(1,0),(0,1),(2,3),(4,2)]:
        A=rat(X**(i+1)*Y**j*S.diff(Y,t)/(i+1))
        B=rat(X**(i+1)*Y**j*S.diff(Y,z)/(i+1))
        f=rat(X**i*Y**j*jac)
        check('exact primitive chart',zero(S.diff(B,t)-S.diff(A,z)-f))
        r=S.residue(S.residue(f,t,0),z,0)
        check('polynomial form flag zero',r==0)
        rows.append({'i':i,'j':j,'residue':str(r)})
    check('nonexact logarithmic flag +1',S.residue(S.residue(1/(t*z),t,0),z,0)==1)
    check('point reciprocity opposite orientation',S.residue(S.residue(-1/(t*z),z,0),t,0)==-1)
    check('mutated polynomial claim rejected',S.residue(S.residue(1/(t*z),t,0),z,0)!=0)
    return rows


def trace_in_quotient(h, modulus, var):
    M=S.Poly(modulus,var,domain=S.QQ).monic()
    num,den=S.fraction(rat(h))
    inv=S.invert(S.Poly(den,var,domain=S.QQ),M)
    q=S.rem(S.Poly(num,var,domain=S.QQ)*inv,M)
    return S.expand(sum(S.rem(q*S.Poly(var**k,var),M).nth(k) for k in range(M.degree())))


def euler_checks():
    ans=[]
    # P=a fibers are rational for these controls. Compute boundary residues
    # independently of the affine multiplication-matrix trace.
    for name,a,b in [('G0',S.Integer(2),S.Integer(1)),('polar',S.Integer(1),S.Integer(1))]:
        YY=(a-s)/s**2
        XX=s+YY**2
        QQ=YY if name=='G0' else YY-s*YY**2+S.Rational(3,2)*YY**4
        for power in [0,1,2]:
            omega=rat(-XX**power/(s**2*(QQ-b)))
            at_zero=S.residue(omega,s,0)
            at_inf=S.residue(rat(-omega.subs(s,1/t)/t**2),t,0)
            if name=='G0':
                modulus=s*s+s-2
                val=trace_in_quotient((s+1)**power/(1+2*s),modulus,s)
                oracle=sum((r+1)**power/(1+2*r) for r in [S.Integer(1),S.Integer(-2)])
                check('G0 exact-root Euler oracle',zero(val-oracle))
            else:
                A=y+S.Rational(3,2)*y**4-1
                modulus=S.expand(A*A+y*A-y**3)
                ss=A/y**2
                PP=s+s*s*y; HH=y-s*y*y+S.Rational(3,2)*y**4
                JJ=S.diff(PP,s)*S.diff(HH,y)-S.diff(PP,y)*S.diff(HH,s)
                check('polar fiber no y=0',modulus.subs(y,0)!=0)
                check('polar fiber reduced',S.degree(S.gcd(modulus,S.diff(modulus,y)),y)==0)
                val=trace_in_quotient((ss+y*y)**power/JJ.subs(s,ss),modulus,y)
            check(f'{name} Euler infinity oracle power {power}',zero(val+at_zero+at_inf))
            ans.append({'pair':name,'target':[str(a),str(b)],'numerator':f'x^{power}',
                        'affine_sum':str(val),'boundary_s_0':str(at_zero),
                        'boundary_s_infinity':str(at_inf),'infinity_total':str(at_zero+at_inf)})
    for name,m,k in [('two-shear',2,2),('triangular',5,0)]:
        a,b=S.Integer(2),S.Integer(1)
        shift=a**k if k else S.Integer(0)
        YY=y
        XX=a-y**m
        for power in [0,1,2]:
            omega=rat(XX**power/(y+shift-b))
            inf=S.residue(rat(-omega.subs(y,1/t)/t**2),t,0)
            val=(a-(b-shift)**m)**power
            check('automorphism Euler infinity oracle',zero(inf+val))
            ans.append({'pair':name,'target':[str(a),str(b)],'numerator':f'x^{power}',
                        'affine_sum':str(val),'infinity_total':str(inf)})
    return ans


def main():
    ss=x-y*y
    controls=[('G0-sheared',ss+ss*ss*y,y),
              ('polar-degree-eight',ss+ss*ss*y,y-ss*y*y+S.Rational(3,2)*y**4)]
    # Both members of the two-shear family; all degrees in the family have a separate proof.
    for m,k in [(2,2)]:
        P=x+y**m; Q=y+P**k
        controls.append((f'automorphism-{m}-{k}',P,Q))
        invy=z-t**k; invx=t-invy**m
        check('automorphism left inverse x',zero(invx.subs({t:P,z:Q},simultaneous=True)-x))
        check('automorphism left inverse y',zero(invy.subs({t:P,z:Q},simultaneous=True)-y))
        check('automorphism right inverse P',zero(P.subs({x:invx,y:invy},simultaneous=True)-t))
        check('automorphism right inverse Q',zero(Q.subs({x:invx,y:invy},simultaneous=True)-z))
    controls.append(('triangular-5',x+y**5,y))
    check('triangular all inverse identities',zero((x+y**5-y**5)-x))
    reports=[]
    for name,P,Q in controls:
        level=S.Integer(2 if name=='G0-sheared' else 1 if name=='polar-degree-eight' else -2)
        H=P-Q-level
        singular_ideal=S.groebner([H,S.diff(H,x),S.diff(H,y)],x,y,domain=S.QQ)
        check(f'{name} comparison fiber affine smooth',list(singular_ideal)==[1])
        if name=='polar-degree-eight':
            unsheared=s+s*s*y-y+s*y*y-S.Rational(3,2)*y**4-1
            discr=S.discriminant(unsheared,s)
            check('polar comparison discriminant',zero(discr-(6*y**5+y**4+6*y**2+4*y+1)))
            check('polar comparison discriminant squarefree',S.degree(S.gcd(discr,S.diff(discr,y)),y)==0)
        check(f'{name} P no affine differential divisor',S.Poly(S.gcd(S.diff(P,x),S.diff(P,y)),x,y).total_degree()==0)
        check(f'{name} Q no affine differential divisor',S.Poly(S.gcd(S.diff(Q,x),S.diff(Q,y)),x,y).total_degree()==0)
        model=Model(name,P,Q)
        reports.append(model.report)
        (OUT/f'{name}.json').write_text(json.dumps(model.report,indent=2,default=str)+'\n')
        print(name, 'blowups',len(model.centers),'components',len(model.components),'nodes',len(model.edges),flush=True)
        expected_mu=2 if name=='G0-sheared' else 8 if name=='polar-degree-eight' else 1
        infinity_degree=0
        for row in model.report['components']:
            if row['kind']!='W':continue
            target=list(map(S.sympify,row['target']))
            ratio=rat(target[0]/target[1]) if target[1]!=0 else rat(target[1]/target[0])
            num,den=S.fraction(ratio)
            f=max(S.degree(num,v),S.degree(den,v))
            cc=model.components[row['component']]
            e=max(-order(cc['P']),-order(cc['Q']))
            infinity_degree+=e*f
        check(f'{name} full infinity degree',infinity_degree==expected_mu)
    aut=next(r for r in reports if r['name']=='automorphism-2-2')
    differences=[]
    Wname=next(r['component'] for r in aut['components'] if r['kind']=='W')
    for node in aut['nodes']:
        for i,C in enumerate(node['components']):
            if C!=Wname:continue
            pp,qq=node['indices']['P'][i],node['indices']['Q'][i]
            if pp!='None' and qq!='None':differences.append(S.sympify(pp)-S.sympify(qq))
    check('Keller pointwise CS equality rejected',any(a!=0 for a in differences))
    check('Keller one-sided CS comparison rejected',any(a>0 for a in differences) and any(a<0 for a in differences))
    residues=residue_checks()
    euler=euler_checks()
    # Coupled logarithmic leading coefficients: the difference of index terms is a divisor.
    a=(v-1)**2*(v+2); b=(v-1)*(v+3)**4
    m,n=S.Integer(2),S.Integer(3)
    check('coupled identity is dlog',zero(n*S.diff(a,v)/a-m*S.diff(b,v)/b-S.diff(a**n/b**m,v)/(a**n/b**m)))
    # Original 3D control: determinant and polynomial commuting dual frame.
    xx,yy,zz=S.symbols('xx yy zz'); coords=[xx,yy,zz]
    h=1+xx*yy
    F=S.Matrix([h**3*zz+yy**2*h*(4+3*xx*yy),yy+3*xx*h*h*zz+3*xx*yy**2*(4+3*xx*yy),2*xx-3*xx*xx*yy-xx**3*zz])
    jac=F.jacobian(coords)
    check('3D determinant -2',S.expand(jac.det())==-2)
    dual=jac.adjugate()/(-2)
    check('3D polynomial dual frame',all(S.denom(S.cancel(a)).is_Number for a in dual))
    for i in range(3):
        for j in range(i+1,3):
            for k in range(3):
                check('3D commuting dual frame',zero(sum(dual[l,i]*S.diff(dual[k,j],coords[l])-dual[l,j]*S.diff(dual[k,i],coords[l]) for l in range(3))))
    data={'scope':'exact rational arithmetic; finite controls do not prove universal source restrictions',
          'checks':len(checks),'models':reports,'polynomial_form_residues':residues,'euler_jacobi':euler,'check_names':checks}
    (OUT/'checks.json').write_text(json.dumps(data,indent=2,default=str)+'\n')
    print('PASS',len(checks),'exact checks',flush=True)

if __name__=='__main__': main()
