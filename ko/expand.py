import re
def expand(season,ep,blocks,extra_expr=None):
    enp=f'/home/user/English/episodes/{season}/{ep}.md'; kop=f'/home/user/English/ko/{ep}.ko.txt'
    lines=[l for l in open(enp,encoding='utf8').read().split('\n')]
    header=lines[0]; ents=[]
    for ln in lines[1:]:
        if not ln.strip(): continue
        if ln.startswith('SCENE:'): ents.append(['S',ln])
        else:
            m=re.match(r'^(\d{3}) (.*)$',ln); assert m,ln; ents.append(['T',int(m.group(1)),m.group(2)])
    ko=open(kop,encoding='utf8').read().split('\n')
    title=ko[0]; kS={};kT={};tail=[];mode=0
    for ln in ko[1:]:
        if ln=='EXPR:': mode=1
        if mode: tail.append(ln); continue
        m=re.match(r'^(S?)(\d+): (.*)$',ln)
        if m:
            (kS if m.group(1) else kT)[int(m.group(2))]=m.group(3)
    out=[]  # items: ('S',en,ko) or ('T',old_or_None,en_rest,ko)
    si=0
    for i,e in enumerate(ents):
        if e[0]=='S': si+=1; out.append(('S',e[1],kS[si]))
        else: out.append(('T',e[1],e[2],kT[e[1]]))
        nxt=ents[i+1] if i+1<len(ents) else None
        if e[0]=='T' and e[1] in blocks and (nxt is None or nxt[0]=='S'):
            for (sen,sko,turns) in blocks[e[1]]:
                out.append(('S','SCENE: '+sen,sko))
                for (sp,en,k) in turns: out.append(('T',None,f'{sp}: {en}',k))
    for k in blocks: assert any(e[0]=='T' and e[1]==k for e in out),k
    n=0;ens=[header,''];kos=[title];kts=[];ksn=[];s=0
    for o in out:
        if o[0]=='S':
            s+=1; ens+= [o[1],'']; ksn.append(f'S{s}: {o[2]}')
        else:
            n+=1; ens+=[f'{n:03d} {o[2]}','']; kts.append(f'{n:03d}: {o[3]}')
    if extra_expr:
        t=[x for x in tail if x.strip()]
        for x in extra_expr: t.append(x)
        # renumber
        fixed=['EXPR:']
        for i,x in enumerate([x for x in t if x!='EXPR:'],1):
            fixed.append(f'{i}|'+x.split('|',1)[1])
        tail=fixed
    open(enp,'w',encoding='utf8').write('\n'.join(ens).rstrip('\n')+'\n')
    open(kop,'w',encoding='utf8').write('\n'.join(kos+ksn+kts+tail).rstrip('\n')+'\n')
    return n,s
