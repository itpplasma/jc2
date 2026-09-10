"""Independent enumeration and certificate controls for coverage ingestion."""
import copy
import gzip
import json
from itertools import combinations
from pathlib import Path
import ledger as L

for pair_index,(a,b) in enumerate(combinations(L.LOWER,2)):
    assert L.decode(4*pair_index)==[[1,0,1],[32,40,1],[*a,-1],[*b,-1]]
    assert L.decode(4*pair_index+3)==[[1,0,1],[32,40,1],[*a,1],[*b,1]]
assert 4*(pair_index+1)==3264012
data=json.loads(gzip.decompress((L.LANE/'sparse/two-lower-target-certificates.json.gz').read_bytes()))
for record in data['cases']:
    assert L.decode(L.encode(record['p']))==record['p']
    assert L.verify(record)
bad=copy.deepcopy(data['cases'][0])
bad['certificate']=[[0,0,'1']]
try: L.verify(bad)
except ValueError: pass
else: raise AssertionError('invalid certificate accepted')
# P=x,Q=y is an independent positive mate, so lambda(1)=1 cannot exclude P.
try: L.verify({'p':[[1,0,1]],'status':'excluded','certificate':[[0,0,'1']]})
except ValueError: pass
else: raise AssertionError('positive mate excluded')
ids=[0,1,2,8,9,100,100]
assert L.intervals(ids)==[[0,2],[8,9],[100,100]]
assert L.expand(L.intervals(ids))==set(ids)
print(json.dumps({'passed':True,'independently_enumerated_case_ids':3264012,
                  'verified_local_certificates':len(data['cases']),
                  'bad_certificate_and_positive_mate_controls':'pass'}))
