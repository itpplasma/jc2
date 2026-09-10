from sage.all import *
import argparse,pathlib,json,hashlib,re
ap=argparse.ArgumentParser();ap.add_argument('--manifest',required=True);ap.add_argument('--log',required=True);ap.add_argument('--output',required=True);ap.add_argument('--control',action='store_true');a=ap.parse_args();m=json.load(open(a.manifest));raw=pathlib.Path(a.log).read_bytes();text=raw.decode();out={'log_sha256':hashlib.sha256(raw).hexdigest(),'source_input_sha256':m['source_input_sha256'],'control':a.control,'basis_done':'COMPATIBILITY_BASIS_DONE' in text,'normalform_observations':re.findall(r'NORMALFORM_N=(\d+)\s+NORMALFORM_TERMS=(\d+)\s+NORMALFORM_DEGREE=(-?\d+)',text)}
if 'CERTIFICATE_BEGIN\n' not in text or 'CERTIFICATE_END' not in text:
 out['status']='no_complete_positive_certificate_in_log';out['mathematical_conclusion']='None from timeout or incomplete output.'
else:
 N=int(re.search(r'POSITIVE_EXPONENT=(\d+)',text).group(1));body=text.split('CERTIFICATE_BEGIN\n',1)[1].split('CERTIFICATE_END',1)[0];entries=[s.strip() for s in body.splitlines() if s.strip()];R=PolynomialRing(QQ,m['variables']);gs=list(map(R,m['control_equations'] if a.control else m['equations']));r=R(m['control_target'] if a.control else m['target']);hs=list(map(R,entries));assert len(hs)==len(gs) and sum(h*g for h,g in zip(hs,gs))==r**N
 if a.control:assert N==m['control_expected_exponent'] and out['normalform_observations']==[('1','1','1'),('2','0','-1')]
 out.update(status='verified_exact_QQ_original_compatibility_certificate',N=N,cofactors=list(map(str,hs)),scope='Fourteen normalized nine-variable compatibility generators; no further chart lift asserted.')
pathlib.Path(a.output).write_text(json.dumps(out,indent=2));print(out['status'],out.get('N',''))
