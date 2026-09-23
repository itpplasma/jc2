from pathlib import Path
import ast,json
R.<z>=PolynomialRing(QQ)
c=next(a for a,m in (81*z^2-296*z+272).roots(QQbar) if a.imag()>0)
S.<t,s>=PolynomialRing(QQbar)
p=t^4+(2*c-2)*t^2+4*c*t
q=t^6+(16-6*c)*t^3+(18*c-3*c^2-27)*t^2+(54*c-30*c^2)*t
A=(p-p(t=s)).quo_rem(t-s)[0]; B=(q-q(t=s)).quo_rem(t-s)[0]
U.<u>=PolynomialRing(QQbar)
N=U(A.resultant(B,s)(t=u,s=0))
pts=[]
for a,m in N.roots():
    h=U(A(t=a,s=u)).gcd(U(B(t=a,s=u)))
    for b,k in h.roots():
        if a!=b and not any(a==y and b==x for x,y in pts):pts.append((a,b))
pp=U(p(t=u)); qq=U(q(t=u))
nodes=0
for a,b in pts:
    pre=(pp-pp(a)).gcd(qq-qq(a)).roots(multiplicities=False)
    trans=pp.derivative()(a)*qq.derivative()(b)-pp.derivative()(b)*qq.derivative()(a)
    node=len(pre)==2 and trans!=0
    nodes+=node
    print('PAIR',a,b,'preimages',len(pre),'ordinary_node',node)
assert nodes==2
log=Path('../astra-ffc-id7/marked.log').read_text()
words=ast.literal_eval(next(s[7:] for s in log.splitlines() if s.startswith('BRAIDS ')))
F=FreeGroup(4); BB=BraidGroup(4)
rels=[list(((a*BB(w))*a^-1).Tietze()) for w in words for a in F.gens() if (a*BB(w))*a^-1!=F.one()]
assert rels==json.loads(Path('../astra-ffc-id7/relators.json').read_text())
print('BRAID_TO_RELATORS_MATCH',len(rels))
