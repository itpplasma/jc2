#!/usr/bin/env python3
"""Render reproducible W16 diagnostics from frozen conceptual data and exact trials."""
from pathlib import Path
import json
import subprocess
import textwrap
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import to_rgb

ROOT = Path(__file__).resolve().parent
DATA, FIG = ROOT / "data", ROOT / "figures"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "pdf.fonttype": 42, "svg.fonttype": "none"})
PAL = {"R": "#0072B2", "C": "#009E73", "N": "#CC79A7", "O": "#D55E00",
       "A": "#E69F00", "U": "#777777", "NA": "#EEEEEE"}
GRAY = False


def color(c):
    rgb = np.array(to_rgb(PAL.get(c, c)))
    if GRAY:
        val = np.dot(rgb, [0.2126, 0.7152, 0.0722])
        rgb = np.repeat(val, 3)
    return tuple(rgb)


def save(fig, name):
    suffix = "-grayscale" if GRAY else ""
    fig.savefig(FIG / f"{name}{suffix}.png", dpi=300, bbox_inches="tight", facecolor="white")
    if not GRAY:
        for ext in ["pdf", "svg"]:
            fig.savefig(FIG / f"{name}.{ext}", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def dependency():
    nodes = [
        ("source", "U", "HYPOTHETICAL ACTUAL SOURCE\nR=C[P,Q] in S=C[x,y], J=kappa != 0\nAssume missing boundary nonempty"),
        ("cover", "R", "PER-PRIME ADMISSION\nEach actual M_i: arbitrary q,e,beta\nSmooth and isolated quotient branches"),
        ("producer", "O", "UNIVERSAL PRODUCER GAP\nFor every source, find one actual chart\nwith u integral over literal R in K_cover"),
        ("consumer", "C", "UNIFORM CONDITIONAL CONSUMER\nu integral over R => u^q=1/x\nintegral over normal S"),
        ("exclude", "C", "CONDITIONAL CONTRADICTION\n1/x is not in S\nProducer premise is still missing"),
        ("overlap", "R", "ACTUAL NORMALIZER OVERLAP\nDistinct partial opens meet exactly in X\nActual source-frame map is required"),
        ("frame", "O", "ARBITRARY PRESELECTED FRAMES\nTransition coefficients remain unspecified\nDistinct from choosing coherent new frames"),
        ("beta", "R", "MARKED BETA ORBIT\nAssumes C[x] and valuation preserved\nNo unmarked normalization theorem"),
        ("stab", "O", "PAIR-STABILIZER GAP\nDoes phi(R)=R force the needed fibration?\nSource+valuation alone is insufficient"),
        ("kummer", "A", "NEW AUTHOR CONSUMER\nDistinct source primes => product degree\nAssociated primes => gcd components"),
        ("kernel", "A", "NEW AUTHOR NARROWING\nPair stabilizer acts faithfully on R\nRegistry-only Jung premise retained"),
        ("shared", "A", "NEW AUTHOR COMMON NORMALIZATION\nOne pole x, fixed y; z^L=x, L=lcm(q_i)\nSource and quotient-point maps supplied\nNo selected-cell guarantee or integrality"),
        ("selected", "R", "q=1 CHART ALGEBRA\nExact intersection; arbitrary n,beta\nSelected n=3,beta=s strict system below"),
        ("floor", "R", "EQUALITY EXCLUDED\nw >= d(hk-h-k)+2\nD+delta=d(h+k)-1"),
        ("exact", "R", "DELAYED EXACTNESS FILTER\nds / R(s)^(1/d) must be exact\nAll roots and infinity retained"),
        ("full", "O", "FULL SAME-PAIR GAP\nPower identity + every J row + all I rows\nPassing d=2,R=s^3(s-1), kappa != 0 open"),
        ("selectedout", "C", "CONDITIONAL SELECTED EXCLUSION\nWould exclude the fixed chart sector\nAll q,e,beta still require a consumer"),
        ("jets", "N", "REVIEWED FINITE-PREFIX NO-GO\nJ defect 2m; boundary coefficient 3m-1\nFull determinant of control nonconstant"),
        ("zero", "N", "REVIEWED ZERO-J CONTROLS\nExact power and all membership rows\nNo conclusion about kappa != 0"),
        ("xi", "N", "REVIEWED WRONSKIAN LIMIT\nXi = -u^(-3-2delta)(uc-1)^(-delta) H\nZeros/content do not exclude strict pairs"),
        ("module", "A", "NEW AUTHOR MODULE NO-GO\nTransverse derivation raises retained poles\nFinite stable reciprocal module impossible")]
    edges = [("source","cover","actual prime",False),("cover","producer","missing implication",True),
             ("producer","consumer","required premise",True),("consumer","exclude","normality",False),
             ("cover","overlap","all M_i",False),("overlap","frame","map not supplied",True),
             ("frame","producer","possible route only",True),("beta","stab","unmarked premise",True),
             ("stab","frame","possible restriction",True),("kummer","frame","common source open only",False),
             ("kernel","stab","faithful target action",False),("cover","shared","fixed-y transition audited",False),
             ("shared","producer","coherent cover; producer absent",True),("cover","selected","q=1 scope",False),
             ("selected","floor","selected strict carrier",False),("floor","exact","delta >= 2",False),
             ("exact","full","necessary, not sufficient",True),("full","selectedout","if eliminated",True),
             ("jets","producer","rules out fixed prefixes",False),("zero","full","hostile control",False),
             ("xi","full","no intrinsic-section shortcut",False),("module","producer","rules out stated module",False)]
    payload={"nodes":[dict(id=a,status=b,label=c) for a,b,c in nodes],
             "edges":[dict(source=a,target=b,label=c,missing=d) for a,b,c,d in edges]}
    (DATA / "dependency-map.json").write_text(json.dumps(payload,indent=2)+"\n")
    lines=['digraph W16 {','graph [rankdir=LR, bgcolor="white", pad=0.35, nodesep=0.32, ranksep=0.6, fontname="DejaVu Sans", fontsize=19, labelloc=t, label="W16 evidence and dependency map — JC2 OPEN\\nSolid arrows carry scoped evidence; dashed arrows require an open implication"];',
           'node [shape=box, style="rounded,filled", fontname="DejaVu Sans", fontsize=12, margin="0.16,0.12", penwidth=1.8];',
           'edge [fontname="DejaVu Sans", fontsize=10, color="#555555", arrowsize=0.65];']
    for ident,st,label in nodes:
        rgb=np.array(color(st)); fill=0.91+0.09*rgb; edge=rgb
        fillhex='#'+''.join(f'{int(v*255):02x}' for v in fill)
        edgehex='#'+''.join(f'{int(v*255):02x}' for v in edge)
        style='rounded,filled,dashed' if st in ['O','A'] else 'rounded,filled'
        lines.append(f'{ident} [label={json.dumps(st+" | "+label)}, color="{edgehex}", fillcolor="{fillhex}", style="{style}"];')
    for a,b,label,dashed in edges:
        lines.append(f'{a} -> {b} [label={json.dumps(label)}, style={"dashed" if dashed else "solid"}];')
    lines.append('legend [shape=note, fillcolor="#ffffff", color="#555555", label="R reviewed fact\\nC reviewed conditional consumer\\nN reviewed control / scoped no-go\\nO open implication; U hypothesis / setup\\nA new author packet, independent review required\\nFrozen HEAD 5dbb226b; exact file hashes in sources/input-hashes.json"];')
    lines.append('}')
    suffix='-grayscale' if GRAY else ''
    dot=FIG / f'01-dependency{suffix}.dot'; dot.write_text('\n'.join(lines)+'\n')
    for ext in (['png'] if GRAY else ['png','svg','pdf']):
        subprocess.run(['dot','-Gdpi=300','-T'+ext,str(dot),'-o',str(FIG/f'01-dependency{suffix}.{ext}')],check=True)


def admission():
    headers=["Witness stratum","q","e; n=q+e","beta(w)","g: stabilizer /\nchart tangential degree","f: boundary\nresidue degree","Function fields","Scoped algebra","Literal-ring producer"]
    rows=[
      ["Selected q=1 cell","1","e=2; n=3","w","1","arbitrary positive","K_cover=K_source","Exact I and key-form\nstrict system reviewed","OPEN"],
      ["Other q=1 witnesses","1","e>=1; n=1+e","arbitrary;\nselected cell excluded","1","arbitrary positive","K_cover=K_source","General n,beta leading\nreduction reviewed","OPEN"],
      ["q>1; smooth V_i",">1","e>=1","arbitrary subject\nto g=1 condition","1","arbitrary positive;\nf is not g","[K_cover:K_source]=q","Cover intersection;\nsource adapter retained","OPEN"],
      ["q>1; singular V_i",">1","e>=g+1","arbitrary subject\nto displayed gcd","g>=2; g|q;\ngcd(g,e)=1","arbitrary positive;\nf is not g","[K_cover:K_source]=q","One quotient point\ntype 1/g(1,-e)","OPEN"]]
    (DATA/'chart-admission.json').write_text(json.dumps(dict(headers=headers,rows=rows),indent=2)+'\n')
    fig,ax=plt.subplots(figsize=(25,9)); ax.axis('off')
    fig.suptitle('Every actual missing prime has a chart; the selected algebra covers a smaller scope',fontsize=22,y=.98)
    tab=ax.table(cellText=rows,colLabels=headers,cellLoc='center',colWidths=[.135,.035,.09,.12,.12,.11,.13,.14,.12],bbox=[0,.27,1,.66])
    tab.auto_set_font_size(False); tab.set_fontsize(11.5)
    for (r,c),cell in tab.get_celld().items():
        cell.set_linewidth(.8)
        if r==0: cell.set_facecolor('#dddddd'); cell.set_text_props(weight='bold')
        elif c==8: cell.set_facecolor(np.array(color('O'))*.15+.85); cell.set_text_props(weight='bold')
        elif c in [4,5,6]: cell.set_facecolor(np.array(color('R'))*.09+.91)
        else: cell.set_facecolor('white')
    notes=["g = gcd(q, {n-k : coefficient of w^k in beta is nonzero}); some 1 <= k <= n-1 occurs. There is no upper bound on deg(beta).",
           "x=u^(-q), y=u^(q+e)(c-beta(1/u)); J_(u,c)(P,Q)=-q*kappa*u^(e-1). For q>1 the cover is ramified over the retained source line.",
           "Uniform reviewed consumer: u integral over literal C[P,Q] in K_cover => u^q=1/x integral over S => contradiction. Its producer is OPEN.",
           "Reviewed overlap: V_i intersect V_j=X. The new author common normalization reselects coherent frames; it supplies no literal-ring integrality.",
           "Data: reviewed per-prime partition, singular adapter, general q=1 reduction, marked beta orbit and actual overlap. Rows are witness strata, not asserted source examples."]
    for i,note in enumerate(notes):ax.text(0,.215-i*.045,note,fontsize=12,transform=ax.transAxes,va='top')
    save(fig,'02-chart-admission')


def profile_label(parts):
    bits=[]
    for j,m in enumerate(parts):
        base='s' if j==0 else f'(s-{j})'
        bits.append(base if m==1 else base+'^{'+str(m)+'}')
    return '$'+''.join(bits)+'$'


def exactness():
    rows=json.loads((DATA/'exactness-profiles.json').read_text()); n=len(rows)
    fig,(ax,bx,cx)=plt.subplots(1,3,figsize=(20,17),gridspec_kw={'width_ratios':[4.5,3,2.4]},sharey=True)
    yy=np.arange(n)
    ax.set_yticks(yy,[profile_label(r['parts']) for r in rows],fontsize=12)
    ax.set_ylim(n-.5,-.5);ax.set_xlim(.5,8.5);ax.set_xticks(range(1,9));ax.xaxis.tick_top();ax.xaxis.set_label_position('top')
    ax.set_xlabel('Delay delta; D=9-delta (d=2,h=2,k=3)',labelpad=12)
    for i,r in enumerate(rows):
        for delta in range(1,9):
            allowed=delta in r['allowed_delta']
            code='C' if r['exact'] else 'N'
            marker='o' if r['exact'] else 'x'
            if allowed: ax.scatter(delta,i,s=100,marker=marker,color=color(code),linewidth=1.8)
            else: ax.text(delta,i,'/',color='#bbbbbb',ha='center',va='center',fontsize=13)
        if r['parts']==[3,1]:
            for bx0 in [ax,bx,cx]:bx0.axhspan(i-.45,i+.45,color=color('C'),alpha=.12)
        bx.plot([r['rank'],r['augmented_rank']],[i,i],color='black',lw=1)
        bx.scatter(r['rank'],i,facecolors='white',edgecolors=color('R'),s=68,marker='o',zorder=3)
        bx.scatter(r['augmented_rank'],i,color=color('O'),s=24,marker='x',zorder=4)
        cx.text(.15,i,str(r['rstar']),ha='center',va='center')
        cx.text(.49,i,str(r['genus']),ha='center',va='center')
        cx.text(.83,i,'PASS' if r['exact'] else 'FAIL',ha='center',va='center',weight='bold',color=color(code))
    for aa in [ax,bx,cx]:
        aa.set_yticks(yy,minor=False);aa.grid(axis='y',alpha=.15);aa.tick_params(axis='y',length=0)
    ax.axvline(1.5,color='black',lw=1.5);bx.set_xlim(0,6.5);bx.set_xticks(range(7));bx.xaxis.tick_top();bx.xaxis.set_label_position('top')
    bx.set_xlabel('Exact rank: coefficient o / augmented x',labelpad=12);bx.tick_params(labelleft=False)
    cx.set_xlim(0,1);cx.set_xticks([.15,.49,.83],['r_*','genus','exactness']);cx.xaxis.tick_top();cx.tick_params(labelleft=False)
    fig.suptitle('Necessary exactness leaves specific strict profiles alive — no full pair is constructed',fontsize=21,y=.995)
    fig.text(.11,.037,'o = exactness passes; x = exactness fails; / = D not divisible by r_*. Passing cells are only necessary compatibility.\n29 specified polynomials: roots 0,...,r-1, multiplicities in descending order, degree 1–6. Positions are fixed, not classified.\nR*g\' + R\'*g/2=1 is solved over QQ(s) with a complete rational pole ansatz for each displayed polynomial.\nHighlighted: R=s^3(s-1), delta=3,D=6; primitive 2*sqrt(R)/s^2 exists. The full kappa!=0 coefficient system is OPEN.',fontsize=12)
    fig.subplots_adjust(left=.24,right=.98,top=.92,bottom=.105,wspace=.2)
    save(fig,'03-exactness-delay-roots')


def coefficients():
    rows=json.loads((DATA/'coefficient-controls.json').read_text())
    fig,axs=plt.subplots(2,3,figsize=(22,12))
    ax=axs.flat[0];mm=np.array([r['m'] for r in rows])
    ax.plot(mm,2*mm,'--',color=color('R'),lw=1.5,label='2m (reviewed all-m formula)')
    ax.plot(mm,3*mm-1,':',color=color('O'),lw=1.8,label='3m-1 (reviewed all-m formula)')
    ax.scatter(mm,[r['first_J_defect'] for r in rows],marker='o',s=65,color=color('R'),label='direct source derivative')
    ax.scatter(mm,[r['first_boundary_coefficient'] for r in rows],marker='s',s=65,color=color('O'),label='exact resultant')
    ax.set(xlabel='Control integer m',ylabel='First coefficient index',xticks=mm,title='Detection indices grow with the control')
    ax.grid(alpha=.2);ax.legend(fontsize=10,loc='upper left')
    for ax,r in zip(list(axs.flat)[1:],rows):
        for jy,mark,code in [(0,'o','R'),(1,'^','A'),(2,'s','O')]:
            data=[z for z in r['Phi_support'] if z['Y']==jy]
            ax.scatter([z['s'] for z in data],[z['X'] for z in data],marker=mark,s=55,color=color(code),label=f'Y exponent {jy}')
        ax.axhline(0,color='black',lw=.7);ax.axvline(r['D'],color='black',ls=':',lw=.8)
        ax.set(xlim=(-.7,22),ylim=(-.7,18),xlabel='s exponent in Phi(s,X,Y)',ylabel='X exponent',
               title=f"m={r['m']}: {len(r['Phi_support'])} nonzero monomials; first on Gamma={r['D']}")
        ax.set_xticks(range(0,23,2));ax.set_yticks(range(0,19,3));ax.grid(alpha=.16)
        ax.legend(fontsize=10,loc='upper right')
    fig.suptitle('Exact coefficient support shows why a fixed prefix can miss the obstruction',fontsize=22,y=.99)
    fig.text(.06,.025,'Specified non-Keller control only; m=2,...,6 were recomputed in exact QQ arithmetic. Full J is nonconstant in every case.\nSupport plots show zero/nonzero monomials, not coefficient size. Gamma is X=0; its first surviving coefficient is 3m-1. The all-m proof is a separate reviewed input.',fontsize=12)
    fig.subplots_adjust(top=.91,bottom=.13,wspace=.28,hspace=.36)
    save(fig,'04-coefficient-support')


def literature():
    cols=['Original carrier /\nsource admission','Literal R\nretained','Actual common\nframe supplied','Full nonzero\nJ used','Complete\ncoefficient tail','Integrality /\nexclusion obtained']
    rows=[
      ('BGV 11.2 + 11.4 (local v1)','R','H','—','—','—','—'),
      ('Singular-chart adapter (reviewed)','R','R','—','R','—','—'),
      ('Gurjar–Miyanishi 4.1 (local 2005)','X','—','X','—','—','—'),
      ('Mondal 4.1 (registry only)','H','H','H','—','H','C'),
      ('Marked beta orbit (reviewed)','H','R','H','—','—','—'),
      ('Approximate-root descent (reviewed no-go)','R','X','—','R','R','X'),
      ('Finite-prefix eliminant test (reviewed no-go)','H','R','—','X','X','X'),
      ('Kummer exactness filter (reviewed)','H','R','—','R','R','C'),
      ('Zero-J full-array controls (reviewed)','H','R','—','X','R','X'),
      ('Wronskian transport (fresh reviewed)','H','R','—','R','R','X'),
      ('Kummer common-open theorem (new author)','H','H','H','—','—','—'),
      ('Simultaneous source frame (new author)','R','R','R','R','—','—'),
      ('Pair-stabilizer kernel (new author)','R','R','X','R','R','—'),
      ('Finite derivation module (new author no-go)','R','R','—','R','R','X')]
    notes=[
      'One actual missing prime at a time; characteristic-zero Kummer adapter required.',
      'Polynomial pullbacks upstairs; quotient point downstairs; fields remain distinct.',
      'Needs >=2 multiple fibres over A1 or >=3 over P1; W16 has 0 or at most 1.',
      'Primitive analytic compactification; polynomial key forms test algebraicity; source adapter missing.',
      'Preservation of C[x] is a premise; source+valuation does not imply it.',
      'Proposed residual leaves literal C[P,Q]; degree descent is not lawful.',
      'Every fixed prefix is matched by a nonconstant-J control.',
      'Necessary exactness excludes some leading profiles; passing full systems remain open.',
      'Power identity and all membership rows hold, but kappa=0.',
      'Corrected pole factor retained; one-output-zero fibres remain possible.',
      'Actual source divisors decide product vs gcd components; omitted points unresolved.',
      'One pole x, fixed y; full lcm normalization with source and quotient-point maps; author only.',
      'Target descent is faithful; inherited Jung premise needs primary recheck.',
      'Transverse derivative iterates have unbounded retained pole order; no finite stable module.']
    codes={'R':('R','supplied in stated packet'),'H':('U','hypothesis / missing source adapter'),
           'X':('N','failed shortcut / hypothesis mismatch'),'C':('C','conditional or partial conclusion'),'—':('NA','outside this result')}
    (DATA/'literature-mechanisms.json').write_text(json.dumps(dict(columns=cols,rows=rows,notes=notes,codes=codes),indent=2)+'\n')
    fig=plt.figure(figsize=(25,14));gs=fig.add_gridspec(1,2,width_ratios=[1.5,1.3])
    ax=fig.add_subplot(gs[0]);bx=fig.add_subplot(gs[1]);n=len(rows)
    for i,row in enumerate(rows):
        for j,entry in enumerate(row[1:]):
            rgb=color(codes[entry][0]);ax.add_patch(Rectangle((j-.5,i-.5),1,1,facecolor=np.array(rgb)*.15+.85,edgecolor='white',lw=2))
            ax.text(j,i,entry,ha='center',va='center',fontsize=14,weight='bold',color='black')
        bx.text(0,i,textwrap.fill(notes[i],75),fontsize=11.5,va='center')
    ax.set(xlim=(-.5,5.5),ylim=(n-.5,-.5));ax.set_xticks(range(6),cols,fontsize=11);ax.xaxis.tick_top()
    ax.set_yticks(range(n),[r[0] for r in rows],fontsize=12);ax.tick_params(length=0,pad=8)
    bx.set(xlim=(0,1),ylim=(n-.5,-.5));bx.axis('off')
    fig.suptitle('Hypothesis overlap locates the next bridge; repeated controls do not supply it',fontsize=23,y=.98)
    fig.text(.04,.052,'R supplied in the stated result; H retained hypothesis / missing adapter; X defeated shortcut or unmet premise; C conditional / partial output; — outside scope.\nRows labeled new author are unreviewed. Entries describe scope, never theorem strength or scheduler rank.\nLocal reads: BGV v1 Theorem 11.2 pp.52–54, Corollary 11.4 p.55; Gurjar–Miyanishi Theorem 4.1 p.41, proof opening p.42. Mondal: frozen registry only.',fontsize=12)
    fig.subplots_adjust(left=.255,right=.985,top=.88,bottom=.14,wspace=.07)
    save(fig,'05-literature-mechanisms')


if __name__=='__main__':
    for GRAY in [False,True]:
        for fn in [dependency,admission,exactness,coefficients,literature]:
            fn()
            print(fn.__name__, 'grayscale' if GRAY else 'color', flush=True)
