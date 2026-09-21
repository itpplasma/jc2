"""Positive, negative, and deliberate mutation controls for the root certificate.

These controls inspect implementation boundaries. They are not a second
independent mathematical review of the Rouché/source proof.
"""
from __future__ import annotations
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import contextlib
import hashlib
import io
import json
import sys
import certify_paths as c
import check_marked_generation as g

COUNT = 0


def check(condition, label):
    global COUNT
    if not condition:
        raise AssertionError(label)
    COUNT += 1


def rejected(function, label):
    global COUNT
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            function()
    except (AssertionError, ValueError, IndexError, KeyError):
        COUNT += 1
    else:
        raise AssertionError('Mutation accepted: '+label)


def run():
    path=Path(__file__).with_name('root_motion_rational.json')
    data=json.loads(path.read_text())
    samples=data['loops']['end_plus']['samples']
    x0,a=c.decode_complex(samples[0][0]),list(map(c.decode_complex,samples[0][1]))
    x1,b=c.decode_complex(samples[1][0]),list(map(c.decode_complex,samples[1][1]))
    check(c.segment_ok(x0,a,x1,b,c.COLOURS),'positive segment')
    bad=list(b);bad[0]=c.add(bad[0],c.q(100))
    check(not c.segment_ok(x0,a,x1,bad,c.COLOURS),'far endpoint rejected')
    bad=list(a);bad[1]=bad[0]
    check(not c.segment_ok(x0,bad,x1,b,c.COLOURS),'duplicate starting centre rejected')
    colours=list(c.COLOURS);colours[0]=1-colours[0]
    check(not c.segment_ok(x0,a,x1,b,colours),'wrong cubic colour rejected')
    old=c.t5
    try:
        c.t5=lambda x:c.add(old(x),c.q(1))
        check(not c.segment_ok(x0,a,x1,b,c.COLOURS),'changed polynomial rejected')
    finally:
        c.t5=old
    # Each mutated dataset must fail the verifier, not merely hash comparison.
    bad=deepcopy(data);del bad['loops']['end_minus']
    rejected(lambda:c.verify(bad),'missing based loop')
    bad=deepcopy(data);bad['colours'][0]=0
    rejected(lambda:c.verify(bad),'wrong fixed colour frame')
    bad=deepcopy(data);bad['projection']=['1','-1/4']
    rejected(lambda:c.verify(bad),'wrong projection convention')
    bad=deepcopy(data);bad['loops']['end_plus']['samples'][1][0]=['9','9']
    rejected(lambda:c.verify(bad),'sample leaves prescribed base path')
    bad=deepcopy(data);bad['loops']['end_plus']['samples'][0][1][0]=['0','0']
    rejected(lambda:c.verify(bad),'different initial meridian frame')
    bad=deepcopy(data);bad['loops']['end_plus']['word'][0]*=-1
    rejected(lambda:c.verify(bad),'false geometric crossing sign')
    # Independent hand-readable forms of the two recovered meridians.
    images=g.prove_generation(g.WORDS)
    U=(6,4,-6,-4,-6,-4,6,4,-6,-4,-6)
    V=g.product(U,(-4,6,4))
    check(images[1]==g.product(U,(4,),g.inv(U)),'x1=U*x4/U')
    check(images[2]==g.product(V,(6,),g.inv(V)),'x2=V*x6/V')
    # Removing E- leaves only homogeneous commutations after E+ identifications.
    # This controls the unique-occurrence deduction, not all possible group proofs.
    known=g.IDENTITY.copy();known[3]=(2,);known[5]=(4,)
    for name in ('end_plus','mutual_right','self_right'):
        image=g.inverse_motion(g.WORDS[name])
        for i in g.IDENTITY:
            rel=g.canonical(g.subst(g.product(image[i],(-i,)),known))
            check(not any(sum(abs(x)==j for x in rel)==1 for j in (1,2)),
                  'no unsupported terminal elimination without E-')
    # The exact coordinate rescaling uses only c^2=-27/4 and a^3=1.
    c2=F(-27,4)
    check(-135/c2==20 and -729/c2**2==-16 and -27/c2==4,'Chebyshev coefficient identity')
    check(-3*c2==F(81,4),'invertible target-change Jacobian')
    for x in (c.q(0),c.q(F(2,3),F(1,7)),c.q(-1,F(1,5))):
        for h in (c.q(F(1,13)),c.q(F(-1,17),F(1,19))):
            lhs=c.sub(c.t5(c.add(x,h)),c.t5(x))
            check(c.l1(lhs)<=c.variation_bound(x,c.add(x,h)),'Taylor norm majorant control')
    print('PASS:',COUNT,'root-certificate/word boundary controls; all deliberate mutations rejected')
    print('Python',sys.version.split()[0],'; standard library only')
    print('code_sha256',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    run()
