import ast
v=ast.literal_eval(open('generic_data.txt').read())
F=FreeGroup(7)
rels=[F(w) for w in v['relations']]
a,b=[F(w) for w in v['triple']]
Q=F/(rels+[a*b/a/b])
iso=Q.simplification_isomorphism()
print('target',iso.codomain(),flush=True)
for j in range(7):
    print('strand',j,'component',v['labels'][j],'image',iso(Q(F.gen(j))),flush=True)
print('C1 triple images',iso(Q(a)),iso(Q(b)),flush=True)
# Avoid a general finitely presented-group word problem. In the displayed
# presentation, indices 2 and 4 are central (five explicit commutators).
# The only other relator is the braid relation on indices 1 and 3.
Simp=iso.codomain()
H=FreeGroup(2)
def normal_form(w):
    counts=[0,0]
    out=[]
    for k in w.Tietze():
        sign=1 if k>0 else -1
        if abs(k)==2: counts[0]+=sign
        elif abs(k)==4: counts[1]+=sign
        else: out.append(sign*(1 if abs(k)==1 else 2))
    return tuple(counts), H(out).Tietze()
central=normal_form(iso(Q(F.gen(1))))
assert central==((1,0),())
assert normal_form(iso(Q(a)))==central
assert normal_form(iso(Q(b)))==central
for j in [1,2,5]:
    assert normal_form(iso(Q(F.gen(j))))==central
assert normal_form(iso(Q(F.gen(4))))==((0,1),())
assert normal_form(iso(Q(a*F.gen(4))))!=central
print('MUTATION: adding one retained L meridian changes the marked value',flush=True)
print('PASS: marked C1 images collect to central x1; L remains central x4',flush=True)
# Negative control uses actual local triple group, not a Keller action.
S=SymmetricGroup(3)
u=S('(1,2)'); w=S('(2,3)'); l=(u*w)^-1
assert u*w*l==S.one()
assert u*w!=w*u
print('NEGATIVE CONTROL: triple relation permits noncommuting branch meridians without OB',flush=True)
