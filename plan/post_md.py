import openpyxl
wb=openpyxl.load_workbook('../Multilingual-Series-Plan.xlsx')
def tab(name,hdr):
    L=["","## "+hdr,"","|"+"|".join(c.value for c in wb[name][1])+"|","|"+"---|"*wb[name].max_column]
    for r in wb[name].iter_rows(min_row=2,values_only=True): L.append("|"+"|".join(str(x) for x in r)+"|")
    return L
p='../multilingual-11-season-plan.md'; s=open(p).read()
s=s.replace("## 시즌 공통 뼈대(11부 공통 역할)","## 시즌 기본 뼈대(변형 허용: 언어별 표에서 일부 시즌은 작가 계열에 맞춰 구조를 바꿈)")
i=s.index('## 확정 사항') if '## 확정 사항' in s else s.index('## 결정 필요')
s=s[:i]+"## 확정 사항\n1. 우선 언어 순서: 미정\n2. (확정) 아랍어는 UAE 에미라티·걸프 방언\n3. (확정) 대사 길이: 영어판과 동일(대사당 평균 20~30단어)\n4. (확정) 러시아판 스패로우 학교 '카페드라', 시즌 2 훈련 에피소드는 150~180턴 허용\n5. (확정) 작가 계열 반영과 언어별 틀 변형\n6. (확정) 일본어 허니트랩 혼합형(긴자 접대망 + 역미끼)\n8. (확정) 시즌 12 정규 편성(남성 요원), 수위 상향(노골적 성행위 묘사 제외)\n7. (확정) 훈련 과정: 유혹·심리 장악 커리큘럼을 영어·러시아·일본·중국 등에 배치(훈련 과정 배치 시트)\n\n"
L=[]
for n,h in [('미인계 구도','미인계(허니트랩) 구도'),('작가 계열·변형','작가 계열·변형'),('훈련 과정 배치','훈련 과정 배치'),('허니트랩 공작 단계','허니트랩 공작 6단계'),('허니트랩 주인공 분기','허니트랩 주인공 분기(주인공이 표적일 때)'),('러시아 S2 훈련 상세',"러시아판 시즌 2 '입학' 15화 상세"),('턴 확대 후보','턴 확대 후보'),('시즌 12 정규(남성 요원)','시즌 12 정규 편성(남성 요원)')]:
    if n in wb.sheetnames: L+=tab(n,h)
open(p,'w').write(s+'\n'.join(L)+'\n')
