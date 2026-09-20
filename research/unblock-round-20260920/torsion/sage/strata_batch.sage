# Systematic strata sampler: p = xi (xi-1)...(xi-(r-1)) (fibre {0..r-1} over 0); q monic of degree s solved from linear conditions:
#  'T:a,b' tacnode on the pair (a,b): q(a)=q(b), q'(a)p'(b)=q'(b)p'(a);  'D:a,b,c' triple point: q(a)=q(b)=q(c);  'C:a' cusp at a: q'(a)=0 (needs p'(a)=0: use extra cusp roots via p variants)
#  'N:a,b' node: q(a)=q(b).  Remaining coefficients random. Reports singular length, group, and whether p' divides q'.
import sys, re, time, random
S.<xi> = QQ[]; R.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]
def impl(p, q): return R((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
random.seed(int(sys.argv[1])); r, s = int(sys.argv[2]), int(sys.argv[3]); conds = sys.argv[4:]
p = prod([xi - i for i in range(r)], S(1))
cs = var(['c%d' % i for i in range(s)]); qq = xi^s + sum(cs[i]*xi^i for i in range(1, s)) + cs[0]
eqs = []
for c in conds:
    kind, pts = c.split(':'); pts = [QQ(t) for t in pts.split(',')]
    if kind == 'T': a, b = pts; eqs += [qq(xi=a) - qq(xi=b), diff(qq, xi)(xi=a)*p.derivative()(b) - diff(qq, xi)(xi=b)*p.derivative()(a)]
    if kind == 'D': a, b, c3 = pts; eqs += [qq(xi=a) - qq(xi=b), qq(xi=a) - qq(xi=c3)]
    if kind == 'N': a, b = pts; eqs += [qq(xi=a) - qq(xi=b)]
    if kind == 'C': a, = pts; eqs += [diff(qq, xi)(xi=a)]
free = [c for c in cs[1:]]; sol = solve(eqs, free, solution_dict=True)
if not sol: print(f"== seed{sys.argv[1]} ({r},{s}) {conds}: no solution", flush=True); sys.exit(0)
sol = sol[0]; q = qq.subs(sol).subs({cs[0]: 0})
freevars = [w for w in q.variables() if str(w) != 'xi']
q = q.subs({w: random.randint(-3, 3) for w in freevars})
q = S(str(q))
F = impl(p, q); J = R.ideal([F, F.derivative(u), F.derivative(v)]); L = J.vector_space_dimension() if J.dimension() == 0 else -1
ok = F.degree() == s and F.is_squarefree()
divides = (q.derivative() % p.derivative()) == 0
name = f"st_{sys.argv[1]}_{r}{s}_" + "_".join(c.replace(':','').replace(',','') for c in conds)
if not ok: print(f"== {name}: degenerate (deg {F.degree()}, sqfree {F.is_squarefree()})", flush=True); sys.exit(0)
C = Curve(F); G = C.fundamental_group()
print(f"== {name}: q={q} length={L} (delta={(r-1)*(s-1)//2}) p'|q'={divides} group: {G.ngens()} gens {len(G.relations())} rels ab={G.gap().AbelianInvariants()}", flush=True)
if G.ngens() > 1:
    Gf = C.fundamental_group(simplified=False); rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in Gf.relations()]
    open(f"G_{name}_full.g", "w").write(f"F := FreeGroup({Gf.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n")
