# kappa_padic.py at d = 7 on the tracked solution lists (/tmp/jc2-u2k/sols), 4 values of kappa at a time.
# usage: python3 run_d7.py DIGITS kappa [kappa ...]
import sys, os, subprocess
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__))
digits = sys.argv[1]
def run(k):
    n = k.replace('/', 'o').replace('-', 'm')
    with open(os.path.join(here, 'logs', 'kappa_%s_d7.log' % n), 'w') as f:
        subprocess.run(['sage', '-python', os.path.join(here, 'kappa_padic.py'), '7', k,
                        '/tmp/jc2-u2k/sols/d7_k%s.txt.gz' % n, digits, '1500', '/tmp/jc2-u2k/out', '7'],
                       stdout=f, stderr=subprocess.STDOUT)
with ThreadPoolExecutor(4) as ex:
    list(ex.map(run, sys.argv[2:]))
