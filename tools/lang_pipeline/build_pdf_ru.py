import glob,re,sys,os
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A5
from reportlab.platypus import BaseDocTemplate,PageTemplate,Frame,Paragraph,PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.lib.units import mm
d='/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('S',d+'DejaVuSerif.ttf'));pdfmetrics.registerFont(TTFont('SB',d+'DejaVuSerif-Bold.ttf'))
registerFontFamily('S',normal='S',bold='SB',italic='S',boldItalic='SB')
tx=ParagraphStyle('e',fontName='S',fontSize=8.8,leading=12,spaceAfter=4)
sc=ParagraphStyle('s',fontName='S',fontSize=8,leading=11,spaceBefore=8,spaceAfter=3,textColor='#555555')
h1=ParagraphStyle('h',fontName='SB',fontSize=14,leading=18,spaceAfter=8)
h2=ParagraphStyle('h2',fontName='SB',fontSize=11,leading=15,spaceBefore=4,spaceAfter=6)
kx=ParagraphStyle('k',fontName='S',fontSize=8.6,leading=12,spaceAfter=5)
big=ParagraphStyle('b',fontName='SB',fontSize=24,leading=30,alignment=1,spaceBefore=120)
names=re.compile(r'^(\d{3}) ([A-Z][A-Z0-9_\' .-]*): (.*)$')
def keys(lines,n=20):
    c=[t for t in lines if 60<=len(t)<=150 and t[-1] in '.?!' and not t.startswith('(')]
    if len(c)<=n: return c
    step=len(c)/n
    return [c[int(i*step)] for i in range(n)]
def build(season,title):
    out=f'/home/user/English/Russian-{season}.pdf'
    doc=BaseDocTemplate(out,pagesize=A5,leftMargin=13*mm,rightMargin=13*mm,topMargin=13*mm,bottomMargin=14*mm,title=title)
    doc.addPageTemplates([PageTemplate(frames=Frame(doc.leftMargin,doc.bottomMargin,doc.width,doc.height),onPage=lambda c,dc:(c.setFont('S',7),c.drawCentredString(A5[0]/2,7*mm,str(dc.page))))])
    st=[Paragraph(escape(title),big),PageBreak()]
    for p in sorted(glob.glob(f'/home/user/English/episodes/{season}/{season}E*.md')):
        md=open(p,encoding='utf8').read().split('\n')
        st.append(Paragraph(escape(md[0][2:]),h1))
        K=[];body=[]
        for ln in md[1:]:
            if ln.startswith('SCENE:'): body.append(Paragraph('<i>'+escape(ln[6:].strip())+'</i>',sc))
            else:
                m=names.match(ln)
                if m:
                    t=m.group(3);body.append(Paragraph(f'<b>{m.group(2)}</b>: {escape(t)}',tx))
                    if not t.startswith('(про себя'): K.append(re.sub(r'^\([^)]*\)\s*','',t))
        st+=body
        st.append(PageBreak());st.append(Paragraph(md[0][2:].split('—')[0].strip()+' · Фразы для заучивания',h2))
        for i,k in enumerate(keys(K),1): st.append(Paragraph(f'<b>{i}.</b> {escape(k)}',kx))
        st.append(PageBreak())
    doc.build(st);print(out)
build(sys.argv[1],sys.argv[2])
