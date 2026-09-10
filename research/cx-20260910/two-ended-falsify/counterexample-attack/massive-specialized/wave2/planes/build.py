"""Build pinned local algebra for two explicit finite-field chart scans."""
import hashlib,json,subprocess
from pathlib import Path
here=Path(__file__).resolve().parent;parent=here.parent.parent
build=here/'build';build.mkdir(exist_ok=True)
for prime in (8191,8209):
    out=build/str(prime);out.mkdir(exist_ok=True)
    base=(parent/'kernel.cpp').read_text().replace('constexpr I prime=65521;',f'constexpr I prime={prime};')
    assert f'constexpr I prime={prime};' in base
    (out/'frozen_base.hpp').write_text(base)
    prefix,sep,_=(parent/'intersection_kernel.cpp').read_text().partition('int main(int argc,char**argv){')
    assert sep
    (out/'frozen_intersection.hpp').write_text(prefix.replace('#include "kernel.cpp"','#include "frozen_base.hpp"'))
    cmd=['c++','-std=c++17','-O3','-I',str(out),str(here/'kernel.cpp'),'-o',str(out/'planes')]
    subprocess.run(cmd,check=True)
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    data={'prime':prime,'sources':{str(p.relative_to(parent)):sha(p) for p in (parent/'kernel.cpp',parent/'intersection_kernel.cpp',here/'kernel.cpp',here/'build.py')},'binary_sha256':sha(out/'planes'),'command':cmd}
    (out/'provenance.json').write_text(json.dumps(data,indent=2)+'\n')
    print(out/'planes')
