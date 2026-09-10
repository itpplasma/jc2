"""195,000,000 canonical multi-high complex affine lines, not a C6 exhaustion."""
import hashlib,json
DIGITS=(0,1,-1,2,-2);BASES=5**5;CONFIGS=16

def directions():
 for pivot in range(4,-1,-1):
  for code in range(1,5**(5-pivot)):
   v=[0]*6;v[pivot]=1;n=code
   for j in range(pivot+1,6):v[j]=DIGITS[n%5];n//=5
   yield pivot,v
DIRECTIONS=tuple(directions());TOTAL=len(DIRECTIONS)*BASES*CONFIGS

def decode(case):
 if not 0<=case<TOTAL:raise ValueError('outside canonical domain')
 q,config=divmod(case,16);direction_id,base_id=divmod(q,BASES);pivot,d=DIRECTIONS[direction_id];base=[0]*6;v=base_id
 for j in range(6):
  if j!=pivot:base[j]=DIGITS[v%5];v//=5
 sector,signs=divmod(config,4);alpha,beta=((5,9),(5,11),(7,9),(7,11))[sector];a,b=((1,1),(1,-1),(-1,1),(-1,-1))[signs]
 return {'case':case,'alpha':alpha,'beta':beta,'a':a,'b':b,'base':base,'direction':d,'pivot':pivot}
SPEC={'schema':'jc2-complex-multi-high-lines/1','directions':len(DIRECTIONS),'bases_per_direction':BASES,'configurations':16,'total_lines':TOTAL,'coefficient_domain':'base_i+direction_i*T, T in C; all six complex lower coefficients and Magnus constants','direction_rule':'first nonzero entry1, at least2 nonzero entries, remaining entries in0,1,-1,2,-2','base_rule':'pivot entry0; other five entries in0,1,-1,2,-2','uniqueness':'first nonzero direction coordinate1 fixes scale; base pivot0 fixes affine translation','coverage':'finite collection of complex lines; not all planes or full C6'}
DOMAIN_SHA=hashlib.sha256(json.dumps(SPEC,sort_keys=True,separators=(',',':')).encode()).hexdigest()
if __name__=='__main__':print(json.dumps({**SPEC,'sha256':DOMAIN_SHA},indent=2))
