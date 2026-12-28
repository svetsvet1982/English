# The Newsroom at Lantern Radio — 집필 지침 (시즌 1)

원 기획서의 규칙(인물·말투 §3~4, 안전 §5-2·§8, 화별 표 §7-1)을 따른다. 아래는 화 사이에 어긋나면 안 되는 고정값.

## 파일
`newsroom/S1/epNN_English_Title.md` (예: `ep01_First_Day.md`)

```
# The Newsroom at Lantern Radio — S1 E01

@title First Day (첫 출근)
@season 1
@ep 1
@place ...
@skill ...
@daily ...
@level B1
@summary (한글 2~3문장)
@expressions
- [B1][제안] How about we...? — ~하면 어때요?

## Scene 1 — 장면 제목 (장소)

> (한글 지문, 낭독하지 않음)

001. MILES: English line.
    마일스: 한글 번역.
```

## 규격 (tools/check.py 로 검사, 통과해야 함)
- 대사 130~150턴(001부터 연속), 장면 8~12개, 모든 장면 화자 2명 이상, 일상 장면 2개 이상(§7-1 표의 것).
- 핵심 표현 12개 이상, 각각 [A2|B1|B2|C1] 태그 + 상황 태그([제안][반박][사과][항의][예약][협상][인터뷰][정정][일상]). 모든 표현은 대사에 실제로 나온다.
- 같은 화자 연속 두 턴 금지(지문이나 장면 경계를 사이에 둬도 금지). 한 턴 35단어 이하. 1~3단어 맞장구만 이어 붙여 턴 채우기 금지.
- 화당 말하기 기술 1개: (1) 누가 명명·설명 → (2) 실패 시도 → (3) 개선된 시연. 최소 두 번 시연.
- 속마음은 `> (Miles, 속으로) ...` 지문. 지문은 한글.
- 문장 길이를 섞는다: 짧은 반응부터 20~30단어 문장까지.
- 화자 표기: MILES, FRANK, DENISE, MARCUS, JOANNE, TOMMY, JAMAL, CAROL ANN, BERNIE, MIRIAM, MAYOR MERCER, 단역은 대문자 이름/역할(NURSE, DRIVER 등).
- 레벨: 1~5화 B1, 6~9화 B1–B2, 10~12화 B2. 구동사 look into, follow up, pick up.
- 첫 장면 부근에 "How was your weekend?" 류 스몰토크를 자연스럽게(1화는 첫 출근 인사).
- 실존 언론사·브랜드·정당·인물·콜사인 금지. 미국식 표기. 한글 말투는 기획서 §3-1.

## 고정 설정
- 시기: 중간선거가 있는 해의 초봄~초여름. 1화는 3월 월요일.
- Lantern Radio 89.9 FM / 1420 AM. 아침 방송 6:30 생방송. 편집회의 Frank 주재.
- Miles는 라디오 첫 경험. 1화: Marcus(또는 안내)가 이름을 "Mara"로 잘못 부름. Frank를 "Mr. Delaney"라 부르자 "Frank. Nobody here says mister." 12화: Frank가 "kid"라 부르던 것을 "Miles", "colleague"로 인정. (1~11화에서 Frank는 가끔 "kid")
- Miles의 집: 클리블랜드 인근의 작은 아파트, 월세 부담으로 2화에서 룸메이트 구인 문자, 4화에서 DANA(간호대와 무관한 치위생사) 면접 후 함께 삶. 집주인 MR. NOVAK(8화 수도 고장).
- 병원: Ashby County General (Ashby County). 분만·산부인과(labor and delivery) 폐쇄설. 작년 분만 412건. 가장 가까운 다른 분만 병원까지 차로 47분. 병원 이사회 표결은 6월.
- 제보 간호사: NINA ALVAREZ (4화 문자 첫 등장, 익명 조건. 방송에서 이름 절대 안 나감). 문자 내용: 인력 충원 중단, 6월 이후 근무표에 분만실이 비어 있다는 말.
- 병원 홍보 책임자: GORDON PIKE. 상투어 "We're evaluating all options." 5화에서 Miles가 같은 질문을 세 가지로 바꿔 묻고, "No decision has been made, and the board will take it up in June."까지 받아냄.
- 농산물 시장 행인(3화): 상대 진영 탓을 하고 "which side are you on?" 캐물음. 정당 이름 없이 간접적으로. Miles는 질문으로 되받고 방송에는 생활 영향(47분 거리)만 씀.
- 6화: 2분 30초로 편집(Tommy). 인용 후보: 임신부 주민 KELLY BRANDT 아닌 이름 KELLY DUNN의 "forty-seven minutes is a long time when you're in labor" — 살림.
- 7화: 첫 생방송, 말 막힘, Joanne 인컴. 
- 8화: 방송에서 412건을 "214"로 잘못 말함 → Denise 지적 → 정정 방송 문구.
- 9화: Mayor Olivia Mercer 출연, 진행은 Marcus와 Miles. Carol Ann이 끼어들기 지도.
- 10화: Miriam. 법원이 기존 관세 근거를 문제 삼은 뒤 "the administration"이 다른 법적 수단으로 새 관세를 예고했다는 통신 속보. 실명·세율 없이 허구, 출처 표기("according to wire reports"), 가상의 수치는 작중 것으로. 찬반 균형.
- 11화: Channel 9 News가 "폐쇄 확정"이라고 먼저 보도(사실은 표결 전). Marcus 서두름 vs Frank 확인. Miles가 "Give me two hours" 협상, 이사회 관계자 확인으로 '확정 아님, 유예안 검토'를 보도.
- 12화: 6월 표결: 폐쇄 12개월 유예(완승 아님, 인력 확보 조건). 방송, 퇴근 후 모임, 팁·정산, 북중미 공동 개최 축구 대회 중계(팀·선수 실명 없이).
