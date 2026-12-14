import sys,re
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mk import mk
def build(path,season,ep):
    title_en=title_ko=None; scenes=[]; expr=[]; cur=None
    for ln in open(path,encoding='utf8').read().split('\n'):
        if not ln.strip() or ln.startswith('#'): continue
        if ln.startswith('TITLE|'):
            _,title_en,title_ko=ln.split('|',2)
        elif ln.startswith('SCENE|'):
            _,a,b=ln.split('|',2); cur=[a,b.rstrip('|'),[]]; scenes.append(cur)
        elif ln.startswith('E|'):
            _,a,b,c=ln.split('|',3); expr.append((a,b,c))
        else:
            sp,a,b=ln.split('|',2); cur[2].append((sp.strip(),a.strip(),b.strip()))
    n,s=mk(season,ep,title_en,title_ko,scenes,expr)
    print(ep,n,'turns',s,'scenes',len(expr),'expr')
if __name__=='__main__': build(sys.argv[1],sys.argv[2],sys.argv[3])
