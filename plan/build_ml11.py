import openpyxl, sys
from openpyxl.styles import Font, Alignment, PatternFill
sys.path.insert(0,'.')
import ml_a, ml_b, ml_c
D={}
for m in (ml_a,ml_b,ml_c): D.update(m.D)
order=['스페인어 (스페인)','러시아어','이탈리아어','프랑스어','독일어','노르웨이어','일본어','중국어 (보통화)','네덜란드어','아랍어','스웨덴어','포르투갈어 (브라질)']
import ov; ov.apply(D)
assert set(D)==set(order)
SK=[
("미끼","워크인·유출 문서로 조직의 존재 암시","감시 탐지, 장부 입수, 상관 의심"),
("기술·산업","산업 스파이와 공급망 은닉","허니트랩 첫 접촉(주인공 대상)"),
("에너지·자원","에너지·자원 이권과 로비","이중 스파이 작전 개시"),
("전쟁 기획자","전쟁·위기를 설계하는 컨설턴트와 방산 로비","전쟁 기획자 첫 노출"),
("내부 정치","선거·언론·정치 자금","내부 첩자 단서"),
("조달 부패","방위·건설 조달 계약 커미션","방산 부패 폭로 시도와 방해"),
("뒷마당 네트워크","지역 마약·민병대·이중 요원 운영","해외 네트워크 약화 시작"),
("검은 장부","해외 자금 세탁과 주인공의 노출","노출·구금, 허니트랩 재등장"),
("유리 집","거점 연쇄 붕괴와 내부 첩자 확정","네트워크 붕괴, 고문·폭력"),
("붉은 선","군사 위기를 부추기는 가짜 사건과 저지","탈출, 주인공 신뢰 붕괴"),
("최종 대면","조직 최종 해체와 주인공의 마지막 선택","조직 정체 노출, 후임 제안, 반전 한 줄"),
]
wb=openpyxl.load_workbook('../Multilingual-Series-Plan.xlsx')
# overview
ws=wb['개요']
for r in ws.iter_rows(min_row=2):
    if r[0].value=='확정 사항':
        r[1].value='변경: 12개 언어 × 11부(시즌) × 15화 × 대사 130턴 = 1,980화. 영어판과 같은 규모. 시즌 단위로 순차 제작(언어당 시즌 1부터), 시즌 설계는 시즌 설계(132) 시트 참조'
        r[1].alignment=Alignment(wrap_text=True,vertical='top')
if '전체 에피소드' in wb.sheetnames: wb['전체 에피소드'].title='S1 에피소드(구 A안 참고)'
# common skeleton
for n in ('시즌 공통 뼈대','시즌 기본 뼈대(변형 허용)','작가 계열·변형'):
    if n in wb.sheetnames: del wb[n]
if '시즌 설계(132)' in wb.sheetnames: del wb['시즌 설계(132)']
w=wb.create_sheet('시즌 기본 뼈대(변형 허용)')
w.append(['시즌','역할','공통 소재','공통 장치(시즌 내 배치)'])
for i,(a,b,c) in enumerate(SK,1): w.append([f'시즌 {i}',a,b,c])
w2=wb.create_sheet('시즌 설계(132)')
w2.append(['언어','시즌','역할','시즌 제목','무대','핵심 사건·현안','시즌말 반전','분량','상태'])
for lg in order:
    for i,(t,p,c,tw) in enumerate(D[lg],1):
        w2.append([lg,i,ov.ROLE.get((lg,i),SK[i-1][0]),t,p,c,tw,'15화×130턴','미착수'])
for s in (w,w2):
    for c in s[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F3864')
    for row in s.iter_rows():
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
for col,wd in zip('ABCDEFGHI',[16,6,14,28,26,50,44,12,8]): w2.column_dimensions[col].width=wd
for col,wd in zip('ABCD',[8,14,40,40]): w.column_dimensions[col].width=wd
w3=wb.create_sheet('작가 계열·변형')
w3.append(['언어','작가 계열','반영 요소','틀 변형'])
for r in ov.AUTH: w3.append(list(r))
for c in w3[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F3864')
for row in w3.iter_rows():
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
for col,wd in zip('ABCD',[16,16,50,40]): w3.column_dimensions[col].width=wd
wb['개요'].append(['틀 유지 완화','언어별로 같은 11시즌 틀을 강제하지 않고 작가 계열(르 카레·포사이스·매튜스)에 맞춰 일부 시즌 구조를 변형. 시즌 수·분량은 동일'])
wb.save('../Multilingual-Series-Plan.xlsx')
# md
L=["# 12개 언어 × 11시즌 확장 기획안","",
"## 확정 규모","- 언어당 11시즌 × 15화 × 130턴 = 165화, 12개 언어 총 1,980화(영어판과 동일 구조)","- 각 언어 시즌 1부터 순차 제작, 시즌마다 원어 대사 + 한글 번역 + 화별 핵심 표현 10개 + 시즌별 PDF","- 기존 언어별 설정(주인공·기관·적대 조직·현안·독일판 나치/슈타지 조직·러·중·아 자국 정보기관 시점)은 multilingual-series-plan.md 유지","- 모든 인물·기관·사건은 허구","","## 시즌 공통 뼈대(11부 공통 역할)","","|시즌|역할|공통 소재|공통 장치|","|---|---|---|---|"]
for i,(a,b,c) in enumerate(SK,1): L.append(f"|{i}|{a}|{b}|{c}|")
L.append("")
for lg in order:
    L+=[f"## {lg}","","|시즌|제목|무대|핵심 사건·현안|시즌말 반전|","|---|---|---|---|---|"]
    for i,(t,p,c,tw) in enumerate(D[lg],1): L.append(f"|{i}|{t}|{p}|{c}|{tw}|")
    L.append("")
L+=["## 교차 연결(선택)","- 시즌 11 마지막에 각 언어판 최종 증거 한 장이 영어판 '메리디언' 표식과 만나도록 통일(위 표 11시즌 반전 열)","","## 진행 제안","- 3개 우선 언어를 먼저 시즌 1~3까지 확정한 뒤 나머지 언어 시즌 1 병행","- 각 시즌 시작 전 시즌 바이블(인물·연속성 장부) 작성, 영어판 방식 그대로","","## 결정 필요","1. 우선 언어 순서","2. 아랍어 방언","3. 원어 난이도(대사당 12~18 또는 20~30단어)","4. 세부 에피소드 로그라인(165화×12)을 언어별로 언제 작성할지"]
open('../multilingual-11-season-plan.md','w').write('\n'.join(L))
print('ok',w2.max_row)
