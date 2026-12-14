import re,sys
ep=sys.argv[1]; order=[int(x) for x in sys.argv[2].split(',')]
p='episodes/%s/%s.md'%(ep[:3],ep)
t=open(p).read()
parts=re.split(r'(?m)^(?=SCENE:)',t)
head,sc=parts[0],parts[1:]
turnre=re.compile(r'(?m)^\d{3} (.*)$')
cnt=[len(turnre.findall(s)) for s in sc]
n=[0]
def ren(m):
    n[0]+=1; return f"{n[0]:03d} {m.group(1)}"
open(p,'w').write(head+''.join(turnre.sub(ren,sc[i]) for i in order))
k='ko/%s.ko.txt'%ep
lines=open(k).read().split('\n')
hi=[i for i,l in enumerate(lines) if re.match(r'^\d{3}:',l)]
S=[i for i,l in enumerate(lines) if re.match(r'^S\d+:',l)]
turns=[lines[i] for i in hi]
ch=[];q=0
for c in cnt: ch.append(turns[q:q+c]);q+=c
assert q==len(turns)
new=[f"{j+1:03d}:"+x[4:] for j,x in enumerate([x for i in order for x in ch[i]])]
for j,i in enumerate(hi): lines[i]=new[j]
sl=[re.sub(r'^S\d+:','',lines[i]) for i in S]
for j,i in enumerate(S): lines[i]=f"S{j+1}:"+sl[order[j]]
open(k,'w').write('\n'.join(lines))
