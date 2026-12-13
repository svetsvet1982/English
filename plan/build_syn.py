import sys,openpyxl
sys.path.insert(0,'.')
import syn_a,syn_b,syn_c,ml_a,ml_b,ml_c
from openpyxl.styles import Alignment,Font,PatternFill
S={};T={}
for m in (syn_a,syn_b,syn_c): S.update(m.S)
for m in (ml_a,ml_b,ml_c): T.update(m.D)
import ov; ov.apply(T,S)
order=list(T)
names={k:k for k in order}
wb=openpyxl.load_workbook('../Multilingual-Series-Plan.xlsx')
if '줄거리(132)' in wb.sheetnames: del wb['줄거리(132)']
w=wb.create_sheet('줄거리(132)')
w.append(['언어','시즌','제목','줄거리'])
for lg in order:
    key=lg if lg in S else [k for k in S if k.split(' ')[0]==lg.split(' ')[0]][0]
    assert len(S[key])==11
    for i,(t,*_) in enumerate(T[lg],1): w.append([lg,i,t,S[key][i-1]])
for c in w[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F3864')
for row in w.iter_rows():
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
for col,wd in zip('ABCD',[16,6,30,110]): w.column_dimensions[col].width=wd
wb.save('../Multilingual-Series-Plan.xlsx')
L=['# 12개 언어 시즌별 줄거리','']
for lg in order:
    key=lg if lg in S else [k for k in S if k.split(' ')[0]==lg.split(' ')[0]][0]
    L+=[f'## {lg}','']
    for i,(t,*_) in enumerate(T[lg],1): L.append(f'- **시즌 {i} {t}**: {S[key][i-1]}')
    L.append('')
open('../multilingual-season-synopses.md','w').write('\n'.join(L))
print(w.max_row)
