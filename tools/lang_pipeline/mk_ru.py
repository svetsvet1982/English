# Russian-only episode writer (no translation). src lines: TITLE|ru ; SCENE|ru ; SPK|ru text
import sys,os,re
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def build(path,season,ep):
    title=None; out=[]; n=0; sc=0
    for ln in open(path,encoding='utf8').read().split('\n'):
        if not ln.strip() or ln.startswith('#'): continue
        k,_,rest=ln.partition('|')
        if k=='TITLE': title=rest.strip(); out+=[f'# {ep} — "{title}"','']
        elif k=='SCENE': sc+=1; out+=['SCENE: '+rest.strip(),'']
        else:
            assert re.match(r'^[A-Z][A-Z0-9_]*$',k.strip()),ln[:40]
            assert '|' not in rest,ln[:60]
            n+=1; out+=[f'{n:03d} {k.strip()}: {rest.strip()}','']
    os.makedirs(f'{ROOT}/episodes/{season}',exist_ok=True)
    open(f'{ROOT}/episodes/{season}/{ep}.md','w',encoding='utf8').write('\n'.join(out).rstrip('\n')+'\n')
    print(ep,n,'turns',sc,'scenes')
if __name__=='__main__': build(*sys.argv[1:4])
