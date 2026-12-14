# Generic multilingual episode writer. season like 'R01' (letter=language code, number=season), ep like 'R01E01'
import sys,os,re
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def mk(season,ep,title,title_ko,scenes,expr):
    os.makedirs(f'{ROOT}/episodes/{season}',exist_ok=True)
    n=0; en=[f'# {ep} — "{title}"','']; ko=[f'TITLE: {title_ko}']; ks=[]; kt=[]
    for i,(se,sk,turns) in enumerate(scenes,1):
        en+=['SCENE: '+se,'']; ks.append(f'S{i}: {sk}')
        for sp,e,k in turns:
            n+=1; en+=[f'{n:03d} {sp}: {e}','']; kt.append(f'{n:03d}: {k}')
    ex=['EXPR:']+[f'{i}|{a}|{b}|{c}' for i,(a,b,c) in enumerate(expr,1)]
    open(f'{ROOT}/episodes/{season}/{ep}.md','w',encoding='utf8').write('\n'.join(en).rstrip('\n')+'\n')
    open(f'{ROOT}/ko/{ep}.ko.txt','w',encoding='utf8').write('\n'.join(ko+ks+kt+ex)+'\n')
    return n,len(scenes)
def build(path,season,ep):
    title=tko=None; scenes=[]; expr=[]; cur=None
    for ln in open(path,encoding='utf8').read().split('\n'):
        if not ln.strip() or ln.startswith('#'): continue
        if ln.startswith('TITLE|'): _,title,tko=ln.split('|',2)
        elif ln.startswith('SCENE|'):
            _,a,b=ln.split('|',2); cur=[a,b,[]]; scenes.append(cur)
        elif ln.startswith('E|'):
            _,a,b,c=ln.split('|',3); expr.append((a,b,c))
        else:
            sp,a,b=ln.split('|',2); cur[2].append((sp.strip(),a.strip(),b.strip()))
    n,s=mk(season,ep,title,tko,scenes,expr); print(ep,n,'turns',s,'scenes',len(expr),'expr')
if __name__=='__main__': build(*sys.argv[1:4])
