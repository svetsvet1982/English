import re
def mk(season,ep,title_en,title_ko,scenes,expr):
    # scenes: list of (scene_en,scene_ko,[(spk,en,ko)])
    n=0; en=[f'# S{int(season[1:])}E{ep[-2:]} — "{title_en}"','']; ko=[f'TITLE: {title_ko}']; ks=[]; kt=[]
    for i,(se,sk,turns) in enumerate(scenes,1):
        en+=[ 'SCENE: '+se,'']; ks.append(f'S{i}: {sk}')
        for sp,e,k in turns:
            n+=1; en+=[f'{n:03d} {sp}: {e}','']; kt.append(f'{n:03d}: {k}')
    ex=['EXPR:']+[f'{i}|{a}|{b}|{c}' for i,(a,b,c) in enumerate(expr,1)]
    open(f'/home/user/English/episodes/{season}/{ep}.md','w',encoding='utf8').write('\n'.join(en).rstrip('\n')+'\n')
    open(f'/home/user/English/ko/{ep}.ko.txt','w',encoding='utf8').write('\n'.join(ko+ks+kt+ex)+'\n')
    return n,len(scenes)
