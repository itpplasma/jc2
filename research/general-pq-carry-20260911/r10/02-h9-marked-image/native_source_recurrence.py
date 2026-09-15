"""Independent exact source-column recurrence, with ALL target gauges retained.
The complete native basis matches the 197-coordinate marked-image fibre.
No partial source prefix is reported as a Keller solution. Predicted in 013.
Only trusted locally generated serialized states may be loaded.
"""
from __future__ import annotations
import argparse,json,pickle
from pathlib import Path
from math import comb
from fractions import Fraction as F
from finite_source_elimination import Z,ONE,add,neg,mul,inv,acc,scale
from marked_image_algebra import normal_basis,bracket_structure
BASE=Path(__file__).resolve().parent
BETA=(F(0),F(1))
TOP_F={9:ONE,5:ONE,1:BETA}
TOP_G={12:ONE,8:(F(4,3),F(0)),4:(F(2,9),F(4,3)),0:(F(-4,81),F(4,9))}
C=mul((F(4),F(0)),mul(BETA,TOP_G[0]))


def const(c):return {():c} if c!=Z else {}

def plus(a,b):
 out=a.copy()
 for m,c in b.items():acc(out,m,c)
 return out

def times_constant(a,c):
 if c==Z:return {}
 return {m:mul(v,c) for m,v in a.items()}

def times(a,b):
 out={}
 for m,c in a.items():
  for n,d in b.items():acc(out,tuple(sorted(m+n)),mul(c,d))
 return out

def angular_plus(a,b):
 out=a.copy()
 for j,p in b.items():
  value=plus(out.get(j,{}),p)
  if value:out[j]=value
  else:out.pop(j,None)
 return out

def angular_bracket(f,g,i,j):
 out={}
 for a,c in f.items():
  for b,d in g.items():
   factor=a*(4-j)-b*(3-i)
   if factor:
    out=angular_plus(out,{a+b-1:times_constant(times(c,d),(F(factor),F(0)))})
 return out

def basis(degree):
 out=[]
 for a,b,j in normal_basis(4*degree,12*degree,4):
  native=[(a+l,b+4*l) for l in range(j+1)]
  if any(4*i-y>4*degree or y-2*i>4*degree or
         (y-2*i==4*degree and (i,y)!=(4*degree,12*degree)) or
         (y==12*degree and i!=4*degree) for i,y in native):continue
  w=16*a-4*b-5*j
  if w>degree:continue
  face=4*a-b==4*degree
  if face and (a,b,j)!=(degree,0,3*degree):continue
  out.append((a,b,j,w,face))
 return sorted(out)

BASIS={3:basis(3),4:basis(4)}
if [len(BASIS[d]) for d in (3,4)]!=[73,131]:raise AssertionError('Native fibre dimension')
if [min(w-5*a for a,b,j,w,f in BASIS[d]) for d in (3,4)]!=[-44,-60]:
 raise AssertionError('Complete component bound')

def insert(rows,degree,spec,coefficient):
 a,b,j=spec
 entry=degree-(16*a-4*b-5*j)
 for ell in range(a+1):
  r=entry+5*ell
  rows[r]=angular_plus(rows.get(r,{}),{j+ell:times_constant(coefficient,(F(comb(a,ell)),F(0)))})

def columns(drop):
 specs=[];cols=[]
 for component,degree in [('F',3),('G',4)]:
  for a,b,j,w,face in BASIS[degree]:
   if face or degree-w!=drop:continue
   col={}
   if component=='F':
    for e,c in TOP_G.items():
     factor=4*j-(3-drop)*e
     if factor:col[e+j-1]=scale(c,F(factor))
   else:
    for e,c in TOP_F.items():
     factor=(4-drop)*e-3*j
     if factor:col[e+j-1]=scale(c,F(factor))
   specs.append((component,a,b,j));cols.append(col)
 return specs,cols

def residual_row(state,drop):
 out={}
 for i in range(drop+1):
  out=angular_plus(out,angular_bracket(state['frows'].get(i,{}),state['grows'].get(drop-i,{}),i,drop-i))
 return out

def solve(cols,rhs,state,drop,specs):
 count=len(cols)
 M=[[c.get(j,Z) for c in cols] for j in range(28)]
 b=[times_constant(rhs.get(j,{}),neg(ONE)) for j in range(28)]
 if any(j<0 or j>=28 for j in rhs):raise AssertionError('Missing angular source row')
 pivots=[];row=0
 for col in range(count):
  pivot=next((i for i in range(row,28) if M[i][col]!=Z),None)
  if pivot is None:continue
  M[row],M[pivot]=M[pivot],M[row];b[row],b[pivot]=b[pivot],b[row]
  reciprocal=inv(M[row][col])
  M[row]=[mul(c,reciprocal) for c in M[row]]
  b[row]=times_constant(b[row],reciprocal)
  for i in range(28):
   if i==row or M[i][col]==Z:continue
   factor=M[i][col]
   M[i]=[add(c,neg(mul(factor,d))) for c,d in zip(M[i],M[row])]
   b[i]=plus(b[i],times_constant(b[row],neg(factor)))
  pivots.append(col);row+=1
 free=[i for i in range(count) if i not in pivots]
 values=[{} for _ in range(count)]
 for i in free:
  index=len(state['parameters'])
  state['parameters'].append({'index':index,'drop':drop,'column':i,'source':list(specs[i])})
  values[i]={(index,):ONE}
 for r,i in enumerate(pivots):
  values[i]=b[r]
  for j in free:values[i]=plus(values[i],times_constant(values[j],neg(M[r][j])))
 # Retain original residual coefficients, not only selected echelon rows.
 compatibility=rhs.copy()
 for col,value in zip(cols,values):
  compatibility=angular_plus(compatibility,{j:times_constant(value,c) for j,c in col.items()})
 return values,compatibility,free

def initialize():
 state={'drop':0,'frows':{},'grows':{},'F':{},'G':{},'parameters':[],
        'compatibilities':{},'reports':[]}
 for component,degree,top,key in [('F',3,TOP_F,'frows'),('G',4,TOP_G,'grows')]:
  for a,b,j,w,face in BASIS[degree]:
   if w==degree and top.get(j,Z)!=Z:
    coefficient=const(top[j]);state[component][a,b,j]=coefficient
    insert(state[key],degree,(a,b,j),coefficient)
 first=residual_row(state,0)
 if first!={0:const(C)}:raise AssertionError('Wrong complete top source')
 return state

def perform(state):
 drop=state['drop']+1
 if drop>111:return None
 rhs=residual_row(state,drop)
 specs,cols=columns(drop)
 values,compatibility,free=solve(cols,rhs,state,drop,specs)
 for spec,value in zip(specs,values):
  if not value:continue
  component,a,b,j=spec
  if (a,b,j) in state[component]:raise AssertionError('Duplicate source coefficient')
  state[component][a,b,j]=value
  insert(state['frows' if component=='F' else 'grows'],3 if component=='F' else 4,(a,b,j),value)
 if residual_row(state,drop)!=compatibility:raise AssertionError('Original source row check failed')
 state['compatibilities'][drop]=compatibility
 state['drop']=drop
 report={'drop':drop,'new_columns':len(cols),'new_parameters':len(free),
         'parameters_retained':len(state['parameters']),
         'compatibility_rows':len(compatibility),
         'compatibility_terms':sum(len(p) for p in compatibility.values()),
         'max_parameter_degree':max((len(m) for p in compatibility.values() for m in p),default=0)}
 state['reports'].append(report)
 return report

def serialize(poly):
 return [{'monomial':list(m),'coefficient':[str(c[0]),str(c[1])]}
         for m,c in sorted(poly.items())]

def native_residual(state):
 out={}
 for u,f in state['F'].items():
  for v,g in state['G'].items():
   prod=times(f,g)
   for idx,c in bracket_structure(u,v,4).items():
    out[idx]=plus(out.get(idx,{}),times_constant(prod,(F(c),F(0))))
 out[0,0,0]=plus(out.get((0,0,0),{}),const(scale(C,F(1,4))))
 return {i:p for i,p in out.items() if p}

if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--steps',type=int,default=6)
 parser.add_argument('--restart',action='store_true')
 parser.add_argument('--verify-native',action='store_true')
 args=parser.parse_args()
 if args.steps<0:parser.error('--steps must be nonnegative')
 path=BASE/'native-recurrence-state.pkl'
 state=initialize() if args.restart or not path.exists() else pickle.loads(path.read_bytes())
 for _ in range(args.steps):
  report=perform(state)
  if report is None:break
  path.write_bytes(pickle.dumps(state))
  (BASE/'native-recurrence-reports.json').write_text(json.dumps(state['reports'],indent=2)+'\n')
  print(json.dumps(report),flush=True)
 if args.verify_native:
  residual=native_residual(state)
  # Check the entire native bracket after pullback, coefficient by coefficient.
  pulled={}
  for (a,b,j),poly in residual.items():
   w=16*a-4*b-5*j
   for ell in range(a+1):
    drop=-w+5*ell
    angular=j+ell
    pulled[drop]=angular_plus(pulled.get(drop,{}),
                             {angular:times_constant(poly,(F(-4*comb(a,ell)),F(0)))})
  for drop in range(state['drop']+1):
   expected=state['compatibilities'].get(drop,{})
   if pulled.get(drop,{})!=expected:raise AssertionError(('Native bracket mismatch',drop))
  print(json.dumps({'native_oracle_verified_through_drop':state['drop'],
                    'full_native_nonzero_rows':len(residual),
                    'all_original_source_rows_retained':True}),flush=True)
  (BASE/'native-source-residual.json').write_text(json.dumps(
   [{'source_index':list(i),'polynomial':serialize(p)} for i,p in sorted(residual.items())],
   separators=(',',':'))+'\n')
 payload={'scope':'Fixed marked contact family, not universal H9','complete_bound':111,
          'processed_drop':state['drop'],'parameters':state['parameters'],
          'constraints':[{'drop':r,'angular_row':j,'polynomial':serialize(p)}
                         for r,rows in state['compatibilities'].items() for j,p in sorted(rows.items())]}
 (BASE/'native-recurrence-incidence.json').write_text(json.dumps(payload,separators=(',',':'))+'\n')
