import re,os
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm
R='/home/user/English/'
d='/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('S',d+'DejaVuSerif.ttf'));pdfmetrics.registerFont(TTFont('SB',d+'DejaVuSerif-Bold.ttf'))
pdfmetrics.registerFont(TTFont('K','/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',subfontIndex=0))
def cjk(c):
    o=ord(c); return (0x1100<=o<=0x11FF or 0x2E80<=o<=0xD7FF or 0xF900<=o<=0xFAFF or 0xFE30<=o<=0xFE4F or 0xFF00<=o<=0xFFEF or 0x2190<=o<=0x2BFF or 0x3000<=o<=0x303F)
def arabic(c): return 0x0600<=ord(c)<=0x06FF or 0x0750<=ord(c)<=0x077F or 0xFB50<=ord(c)<=0xFEFF
def rich(s):
    s=re.sub(r'\*\*(.+?)\*\*',r'\1',s)
    s=''.join(c for c in s if not arabic(c))
    out=[];cur=None;buf=''
    for c in s:
        f='K' if cjk(c) else 'S'
        if f!=cur:
            if buf: out.append((cur,buf))
            cur=f;buf=''
        buf+=c
    if buf: out.append((cur,buf))
    return ''.join(f'<font name="{f}">{escape(b)}</font>' for f,b in out)
P=lambda n,**k:ParagraphStyle(n,fontName='K',**k)
h1=P('h1',fontSize=20,leading=26,spaceAfter=6);h2=P('h2',fontSize=13,leading=18,spaceBefore=10,spaceAfter=4)
bd=P('bd',fontSize=9,leading=13.5,spaceAfter=3);cell=P('c',fontSize=7.2,leading=9.6)
cellh=P('ch',fontSize=7.4,leading=9.6,textColor=colors.white)
def para(t,st=bd): return Paragraph(rich(t),st)
def table(rows,widths):
    data=[[para(c,cellh) for c in rows[0]]]+[[para(c,cell) for c in r] for r in rows[1:]]
    t=Table(data,colWidths=widths,repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#334455')),('GRID',(0,0),(-1,-1),0.3,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP'),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f3f5f7')])]))
    return t
# sources
sp=open(R+'multilingual-series-plan.md',encoding='utf8').read()
blocks=re.split(r'(?m)^### ',sp.split('## 1. 언어별 기획')[1].split('## 2. 교차')[0])[1:]
settings={}
for b in blocks:
    name=b.split('\n')[0]; key=re.sub(r'^\d+\)\s*','',name)
    settings[key]=b.split('\n',1)[1].strip()
tb=open(R+'multilingual-season-table-v3.md',encoding='utf8').read()
tables={}
for sec in re.split(r'(?m)^## ',tb)[1:]:
    nm=sec.split('\n')[0]
    rows=[l.strip('|').split('|') for l in sec.split('\n') if re.match(r'\|\d+\|',l)]
    if len(rows)==11: tables[nm]=rows
v2=open(R+'multilingual-plan-v2-author-styles.md',encoding='utf8').read()
detail={}
for sec in re.split(r'(?m)^### ',v2.split('## 3. 언어별 적용 상세')[1].split('## 4.')[0])[1:]:
    detail[sec.split('\n')[0]]=sec.split('\n',1)[1].strip()
matrix={}
for l in v2.split('\n'):
    m=re.match(r'\| \*\*(.+?)\*\* \| (.+?) \| (.+?) \| (.+?) \| (.+?) \|$',l)
    if m: matrix[m.group(1)]=m.groups()[1:]
s2=open(R+'multilingual-s2-expansion.md',encoding='utf8').read()
s2sec={'러시아어':'## 3.','이탈리아어':'## 4.','포르투갈어 (브라질)':'## 5.'}
def s2text(k):
    h=s2sec[k]; i=s2.index(h); j=s2.find('\n## ',i+3); return s2[i:j if j>0 else None]
diff=tb.split('## 난이도 설계')[1]
def find(d,name):
    for k in d:
        if k.startswith(name.split(' ')[0]) or name.startswith(k.split(' ')[0]): return k
codes={'스페인어 (스페인)':'es','러시아어':'ru','이탈리아어':'it','프랑스어':'fr','독일어':'de','노르웨이어':'no','일본어':'ja','중국어 (보통화)':'zh','네덜란드어':'nl','아랍어':'ar','스웨덴어':'sv','포르투갈어 (브라질)':'pt'}
def mdline(l):
    l=l.strip()
    if not l: return None
    l=re.sub(r'^[-•]\s*','• ',l); return l
for name,rows in tables.items():
    story=[para(f'{name} 시리즈 기획서',h1),para('정치·첩보 스릴러 낭독 학습 시리즈 · 11시즌 × 15화(시즌 2 증강 포함) · 원어 대사 + 한글 번역',bd),Spacer(1,4)]
    sk=find(settings,name)
    story.append(para('1. 기본 설정',h2))
    for l in settings[sk].split('\n'):
        x=mdline(l)
        if x: story.append(para(x))
    mk_=find(matrix,name)
    story.append(para('2. 작가 계열 적용',h2))
    if mk_:
        a,b,c,dd=matrix[mk_]
        story.append(para(f'주 계열: {a} / 보조: {b}'));story.append(para(f'이유: {c}'));story.append(para(f'시즌 배치: {dd}'))
    dk=find(detail,name)
    if dk:
        for l in detail[dk].split('\n'):
            x=mdline(l)
            if x: story.append(para(x))
    story.append(para('3. 시즌별 핵심 줄거리',h2))
    data=[['시즌','제목','무대','핵심 줄거리','계열','시즌말 반전']]+[[r[0],r[1],r[2],r[3],r[4],r[5] if len(r)>5 else ''] for r in rows]
    story.append(table(data,[9*mm,28*mm,26*mm,62*mm,9*mm,38*mm]))
    if name.startswith('스페인어') and '## 스페인어판 중남미' in tb:
        sec=tb.split('## 스페인어판 중남미 조직 침투 설계 (추가)')[1]
        story.append(PageBreak());story.append(para('3-1. 중남미 조직 침투 설계',h2))
        trs=[]
        for l in sec.split('\n'):
            if l.startswith('|---'): continue
            if l.startswith('|'): trs.append(l.strip('|').split('|'))
            else:
                x=mdline(l)
                if x: story.append(para(x))
        if trs: story.append(table(trs,[18*mm,50*mm,55*mm,49*mm]))
    if name in s2sec:
        story.append(PageBreak());story.append(para('4. 시즌 2 증강안',h2))
        for l in s2text(name).split('\n')[1:]:
            if l.startswith('|'): continue
            x=mdline(l)
            if x: story.append(para(x))
        # table rows
        trs=[l.strip('|').split('|') for l in s2text(name).split('\n') if l.startswith('|') and not l.startswith('|---') and not re.match(r'\|(화|구간|안)\|',l)]
        if trs:
            story.append(Spacer(1,3));story.append(table([['구분']+['']*0+['내용']]+[[ ' · '.join(x[:2]) if len(x)>3 else x[0], ' | '.join(x[2:] if len(x)>3 else x[1:])] for x in trs],[45*mm,127*mm]))
    story.append(para('5. 난이도 설계(혼합)',h2))
    for l in diff.split('\n'):
        if l.startswith('|'): continue
        x=mdline(l)
        if x: story.append(para(x))
    story.append(para('6. 제작 규격',h2))
    for t in ['편당 130~150턴, 장면 8~12개, 핵심 표현 12개 이상, 한국어 번역 줄마다, 시즌 끝 A–Z 색인','편마다 첩보 기술 하나, 일상 대화 장면 1개 이상','모든 인물은 성인, 성행위 묘사 없음, 강압은 비판적으로, 고문은 대사·심리로만','모든 인물·기관·사건은 허구(실명 금지)','시즌 11 끝에 영어판 메리디언 표식 한 줄 연결']:
        story.append(para('• '+t))
    out=R+f'language-plan-pdf/Plan-{codes[name]}-{name.split(" ")[0]}.pdf'
    SimpleDocTemplate(out,pagesize=A4,leftMargin=14*mm,rightMargin=14*mm,topMargin=14*mm,bottomMargin=14*mm,title=f'{name} plan').build(story)
    print(out)
