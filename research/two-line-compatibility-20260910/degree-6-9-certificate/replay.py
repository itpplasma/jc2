from sage.all import *
import pathlib,json,hashlib,time,argparse
ap=argparse.ArgumentParser();ap.add_argument("--output-dir");args=ap.parse_args();export=pathlib.Path(args.output_dir).resolve() if args.output_dir else None
if export is not None:export.mkdir(parents=True,exist_ok=True)
b=pathlib.Path(__file__).resolve().parent;start=time.time();d=json.load(open(b/'certificate.json'));assert hashlib.sha256((b/'geometric-premise.md').read_bytes()).hexdigest()==d['geometric_premise_sha256'];ep=[(i,k-i) for k in range(1,6) for i in range(k,-1,-1)];eq=[(i,k-i) for k in range(1,9) for i in range(k,-1,-1)];names=['p%d%d'%e for e in ep]+['q%d%d'%e for e in eq];assert names==d['variables'];R=PolynomialRing(QQ,names);pc={(4,2):R.one(),**{e:R('p%d%d'%e) for e in ep}};qc={(6,3):R.one(),**{e:R('q%d%d'%e) for e in eq}};J={(0,0):-R.one()}
# Independent monomial-bracket determinant computation.
for (i,j),a in pc.items():
 for (k,l),c in qc.items():
  v=i*l-j*k
  if v:J[i+k-1,j+l-1]=J.get((i+k-1,j+l-1),R.zero())+v*a*c
J={e:g for e,g in J.items() if g};assert set(J)==set(map(tuple,d['source_monomials']));current=[J[tuple(e)] for e in d['source_monomials']];active=set(R.gens());counts={};coverage=[]
def substitute(v,h):
 global current,pc,qc
 current=[f.subs({v:h}) for f in current];pc={e:f.subs({v:h}) for e,f in pc.items()};qc={e:f.subs({v:h}) for e,f in qc.items()};active.remove(v)
def apply(s):
 j=s['original_generator_index'];g=current[j];assert tuple(s['source_monomial'])==tuple(d['source_monomials'][j]);kind=s.get('kind','rational_constant_pivot');counts[kind]=counts.get(kind,0)+1
 if kind=='rational_constant_pivot':
  v=R(s['variable']);h=R(s['replacement']);c=QQ(s['pivot']);assert v in active and c!=0 and v not in h.variables();assert g==R(s.get('premise_polynomial',s.get('equation_after_previous_steps'))) and g==c*(v-h);substitute(v,h)
 elif kind=='radical_pure_power':
  v=R(s['variable']);c=QQ(s['nonzero_rational_coefficient']);k=s['exponent'];assert v in active and c!=0 and isinstance(k,int) and k>=1 and g==R(s['premise_polynomial']) and g==c*v**k;substitute(v,R.zero())
 elif kind=='radical_squarefree_part':
  c=QQ(s['unit']);fs=[(R(z['polynomial']),z['exponent']) for z in s['factors']];assert c!=0 and all(f and isinstance(k,int) and k>=1 for f,k in fs);assert g==R(s['premise_polynomial']) and g==c*prod(f**k for f,k in fs);root=prod(f for f,k in fs);assert root==R(s['replacement_polynomial']);current[j]=root
 elif kind=='invertible_row_replacement':
  assert g==R(s['premise_polynomial']);own=sum(R(z['coefficient']) for z in s['combination'] if z['row']==j);assert own and own.is_constant() and own==QQ(s['self_coefficient']);h=sum(R(z['coefficient'])*current[z['row']] for z in s['combination']);assert h==R(s['replacement_polynomial']);current[j]=h
 else:raise AssertionError(kind)
for phase in d['phases']:
 if phase['name']=='geometric_orbit':
  A=PolynomialRing(R,['x','y']);x,y=A.gens();P=sum(f*x**e[0]*y**e[1] for e,f in pc.items());Q=sum(f*x**e[0]*y**e[1] for e,f in qc.items());wp=max(e[0]+2*e[1] for e,f in pc.items() if f);wq=max(e[0]+2*e[1] for e,f in qc.items() if f);H=y*(x**2+R('q44')/3*y);assert wp==8 and wq==12;assert sum(f*x**e[0]*y**e[1] for e,f in pc.items() if e[0]+2*e[1]==8)==H**2;assert sum(f*x**e[0]*y**e[1] for e,f in qc.items() if e[0]+2*e[1]==12)==H**3
  # Exact obstruction: with c!=0 the primitive H admits no nonzero-lambda weighted slice.
  B=PolynomialRing(QQ,['aa','bb','cc','lam']);aa,bb,c,lam=B.gens();F1=3*bb;F2=-aa+6*bb*c-lam;F3=c*(2*aa-lam);assert 2*c*F2+F3-4*c**2*F1==-3*c*lam
  def shifted(i,j,a,bb):return sum(f*binomial(e[0],i)*binomial(e[1],j)*a**(e[0]-i)*bb**(e[1]-j) for e,f in qc.items() if e[0]>=i and e[1]>=j)
  a=-R('q53')/6;bb=-R('q62')/3;assert shifted(5,3,a,bb)==0 and shifted(6,2,a,bb)==0 and shifted(4,4,a,bb)==R('q44')
  coverage.append({'geometric':'q44=0 at every Keller point uses included positive-weight theorem plus verified weighted obstruction.','orbit':'Translations kill q53,q62 and preserve q44, leading ordinary forms and Jacobian; subtracting constants restores zero constants. This is orbit coverage, not nilpotence.'})
  for s in phase['normalizations']:substitute(R(s['variable']),R.zero())
 for s in phase['steps']:apply(s)
 print('REPLAYED',phase['name'],'variables',len(active),'equations',sum(bool(g) for g in current),flush=True)
assert sum(R(z['cofactor'])*current[z['row']] for z in d['final_identity'])==1
A=PolynomialRing(R,['x','y']);x,y=A.gens();P=sum(f*x**e[0]*y**e[1] for e,f in pc.items());Q=sum(f*x**e[0]*y**e[1] for e,f in qc.items());C=PolynomialRing(R,['x','y','K']);xx,yy,K=C.gens()
def collect_K(coeffs):
 out=C.zero()
 for (i,j),f in coeffs.items():
  k=min(i//2,j);out+=f*xx**(i-2*k)*yy**(j-k)*K**k
 assert A(str(out).replace('K','(x^2*y)'))==sum(f*x**e[0]*y**e[1] for e,f in coeffs.items());return str(out)
reconstruction={'remaining_variables':sorted(map(str,active)),'P':str(P),'Q':str(Q),'K_definition':'K=x^2*y','P_collected_in_K':collect_K(pc),'Q_collected_in_K':collect_K(qc),'scope':'Final normalized radical slice; all coefficient substitutions replayed.'};E=PolynomialRing(R,['x','y','L']);xx,yy,L=E.gens();shift=R('q52')/3*xx+R('q43')/3*yy;pl=E(reconstruction['P_collected_in_K'].replace('K','(L-q52/3*x-q43/3*y)'));ql=E(reconstruction['Q_collected_in_K'].replace('K','(L-q52/3*x-q43/3*y)'));reconstruction.update(L_definition='L=x^2*y+(q52/3)*x+(q43/3)*y',P_in_L=str(pl),Q_in_L=str(ql));(export/'final-PQ.json').write_text(json.dumps(reconstruction,indent=2)) if export is not None else None;report={'status':'exact_algebraic_replay_and_final_unit_identity_passed','counts':counts,'remaining_variables':len(active),'remaining_equations':sum(bool(g) for g in current),'geometric_and_orbit_coverage':coverage,'scope':d['scope'],'elapsed':time.time()-start};(export/'replay-result.json').write_text(json.dumps(report,indent=2)) if export is not None else None;print(report,flush=True)
