import glob,re,sys,os
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A5
from reportlab.platypus import BaseDocTemplate,PageTemplate,Frame,Paragraph,PageBreak,KeepTogether,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm
from reportlab.platypus.tables import Table,TableStyle
d='/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('S',d+'DejaVuSerif.ttf'));pdfmetrics.registerFont(TTFont('SB',d+'DejaVuSerif-Bold.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('S',normal='S',bold='SB',italic='S',boldItalic='SB')
pdfmetrics.registerFont(TTFont('K','/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',subfontIndex=0))
en=ParagraphStyle('e',fontName='S',fontSize=8.3,leading=11,spaceAfter=1)
ko=ParagraphStyle('k',fontName='K',fontSize=8.6,leading=12.4,spaceAfter=5,leftIndent=8,textColor='#1a4f8a')
sc=ParagraphStyle('s',fontName='S',fontSize=7.8,leading=10.5,spaceBefore=6,textColor='#555555')
sck=ParagraphStyle('sk',fontName='K',fontSize=8,leading=11.5,spaceAfter=4,leftIndent=8,textColor='#1a4f8a')
h1=ParagraphStyle('h',fontName='SB',fontSize=14,leading=18,spaceAfter=2)
h1k=ParagraphStyle('hk',fontName='K',fontSize=11,leading=15,spaceAfter=8,textColor='#1a4f8a')
h2=ParagraphStyle('h2',fontName='K',fontSize=12,leading=16,spaceBefore=4,spaceAfter=6)
ex=ParagraphStyle('x',fontName='S',fontSize=8,leading=11)
exk=ParagraphStyle('xk',fontName='K',fontSize=8.2,leading=11.5)
big=ParagraphStyle('b',fontName='SB',fontSize=24,leading=30,alignment=1,spaceBefore=120)
bigk=ParagraphStyle('bk',fontName='K',fontSize=14,leading=20,alignment=1,spaceBefore=8)
names=re.compile(r'^(\d{3}) ([A-Z][A-Z0-9\' .-]*): (.*)$')
def load(kp):
    D={};E=[];T=''
    mode=0
    for ln in open(kp,encoding='utf8').read().split('\n'):
        if ln=='EXPR:': mode=1; continue
        if mode: 
            if ln.strip(): E.append(ln.split('|'))
            continue
        if ln.startswith('TITLE:'): T=ln[6:].strip(); continue
        m=re.match(r'(S?\d+): (.*)',ln)
        if m: D[m.group(1)]=m.group(2)
    return D,E,T
def build(season):
    kos=sorted(glob.glob(f'/home/user/English/ko/{season}E*.ko.txt'))
    if not kos: return
    out=f'/home/user/English/Season-{int(season[1:]):02d}-bilingual.pdf'
    doc=BaseDocTemplate(out,pagesize=A5,leftMargin=13*mm,rightMargin=13*mm,topMargin=13*mm,bottomMargin=14*mm,title=f'Season {int(season[1:])} (English / Korean)')
    doc.addPageTemplates([PageTemplate(frames=Frame(doc.leftMargin,doc.bottomMargin,doc.width,doc.height),onPage=lambda c,dc:(c.setFont('S',7),c.drawCentredString(A5[0]/2,7*mm,str(dc.page))))])
    st=[Paragraph(f'Season {int(season[1:])}',big),Paragraph('영어 원문 + 한글 번역',bigk),PageBreak()]
    for kp in kos:
        ep=os.path.basename(kp).split('.')[0]
        D,E,T=load(kp)
        md=open(f'/home/user/English/episodes/{season}/{ep}.md').read().split('\n')
        st.append(Paragraph(escape(md[0][2:]),h1)); st.append(Paragraph(escape(T),h1k))
        si=0
        for ln in md[1:]:
            if ln.startswith('SCENE:'):
                si+=1
                st.append(Paragraph('<i>'+escape(ln[6:].strip())+'</i>',sc))
                if f'S{si}' in D: st.append(Paragraph(escape(D[f'S{si}']),sck))
            else:
                m=names.match(ln)
                if m:
                    st.append(Paragraph(f'<b>{m.group(2)}</b>: {escape(m.group(3))}',en))
                    st.append(Paragraph(escape(D.get(m.group(1),'(번역 없음)')),ko))
        if E:
            st.append(PageBreak()); st.append(Paragraph(f'{ep}  내 것으로 만들 표현',h2))
            rows=[]
            for i,(_n,a,b,c) in enumerate(E,1):
                rows.append([Paragraph(f'<b>{i}.</b> {escape(a)}',ex),Paragraph(escape(b)+'<br/><font color="#666666">'+escape(c)+'</font>',exk)])
            t=Table(rows,colWidths=[doc.width*0.48,doc.width*0.52])
            t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),0.3,'#cccccc'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
            st.append(t)
        st.append(PageBreak())
    doc.build(st); print(out)
for s in sys.argv[1:]: build(s)
