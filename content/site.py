# 사이트 공통 설정
# 배포 도메인 확정 후 BASE_URL 을 실제 도메인으로 변경하세요.
BASE_URL = "https://gwangjin-massage1.pages.dev"

BRAND = "바로GO"
PHONE = "0508-202-4719"
PHONE_DISPLAY = "0508-202-4719"

# 사이트 한 줄 소개 (RSS 채널 설명 등에 사용)
SITE_DESC = "관악구 전지역 방문 출장마사지·홈타이 예약 안내 — 바로GO"

# IndexNow 키 — 빙·네이버 즉시 색인 통보에 사용.
# 빌드 시 루트에 "{INDEXNOW_KEY}.txt" 파일이 생성되어
# https://<도메인>/{INDEXNOW_KEY}.txt 로 서빙된다.
INDEXNOW_KEY = "97d6827480e74dafae974d04f74a24c12a59f00938934cd9958e280ad332a1e8"

# 상단 메뉴 — 하위 메뉴에는 키워드를 반복하지 않고 지역명·역명만 표시한다.
NAV = [
    ("홈", "/", []),
    ("관악 출장마사지", "/massage/", [
        ("출장마사지 안내", "/massage/#service"),
        ("홈타이 안내", "/massage/#hometai"),
        ("전지역 방문 안내", "/massage/#coverage"),
        ("권역·역세권 안내", "/massage/#stations"),
        ("예약 가능 시간", "/massage/#hours"),
        ("코스 선택 안내", "/massage/#course"),
        ("이용 전 확인사항", "/massage/#check"),
        ("위생·안전 안내", "/massage/#safety"),
        ("자주 묻는 질문", "/massage/#faq"),
    ]),
    ("지역별 안내", "/gwanak-gu/", [
        ("관악구 전체", "/gwanak-gu/"),
        ("봉천권", "/gwanak-gu/bongcheon/"),
        ("신림권", "/gwanak-gu/sillim/"),
        ("남현권", "/gwanak-gu/namhyeon/"),
    ]),
    ("지하철역별 안내", "/gwanak-gu/stations/", [
        ("역 전체", "/gwanak-gu/stations/"),
        ("신림역", "/gwanak-gu/stations/sillim-station/"),
        ("서울대입구역", "/gwanak-gu/stations/snu-station/"),
        ("낙성대역", "/gwanak-gu/stations/nakseongdae-station/"),
        ("봉천역", "/gwanak-gu/stations/bongcheon-station/"),
        ("신대방역", "/gwanak-gu/stations/sindaebang-station/"),
        ("당곡역", "/gwanak-gu/stations/danggok-station/"),
        ("서원역", "/gwanak-gu/stations/seowon-station/"),
        ("서울대벤처타운역", "/gwanak-gu/stations/venture-town-station/"),
        ("관악산역", "/gwanak-gu/stations/gwanaksan-station/"),
        ("보라매병원역", "/gwanak-gu/stations/boramae-hospital-station/"),
    ]),
    ("생활권별 안내", "/gwanak-gu/living/", [
        ("생활권 전체", "/gwanak-gu/living/"),
        ("신림역 상권", "/gwanak-gu/living/sillim-market/"),
        ("서울대입구 생활권", "/gwanak-gu/living/snu-area/"),
        ("낙성대 생활권", "/gwanak-gu/living/nakseongdae-area/"),
        ("봉천동 생활권", "/gwanak-gu/living/bongcheon-area/"),
        ("신림동 고시촌", "/gwanak-gu/living/gosichon/"),
        ("서울대벤처타운 생활권", "/gwanak-gu/living/venture-town-area/"),
        ("관악산 입구 생활권", "/gwanak-gu/living/gwanaksan-entrance/"),
        ("난곡·난향 생활권", "/gwanak-gu/living/nangok-nanhyang/"),
        ("보라매병원 인근", "/gwanak-gu/living/boramae-hospital-area/"),
        ("남현동·사당 인접", "/gwanak-gu/living/namhyeon-sadang/"),
    ]),
    ("테마별 안내", "/themes/", [
        ("전체 테마", "/themes/"),
        ("스웨디시", "/themes/swedish/"),
        ("로미로미", "/themes/lomilomi/"),
        ("타이마사지", "/themes/thai/"),
        ("중국마사지", "/themes/chinese/"),
        ("아로마테라피", "/themes/aroma/"),
        ("홈케어", "/themes/homecare/"),
        ("호텔식마사지", "/themes/hotel-style/"),
        ("발마사지", "/themes/foot/"),
        ("스포츠·경락", "/themes/sports/"),
        ("스킨케어", "/themes/skincare/"),
        ("왁싱", "/themes/waxing/"),
        ("커플 관리", "/themes/couple/"),
        ("24시간", "/themes/24hours/"),
        ("수면 가능", "/themes/overnight/"),
    ]),
    ("코스안내", "/courses/", [
        ("전체 코스", "/courses/"),
        ("피로 회복 관리", "/courses/#recovery"),
        ("아로마 관리", "/courses/#aroma"),
        ("스포츠 관리", "/courses/#sports"),
        ("홈타이 코스", "/courses/#hometai"),
        ("커플·가족 방문 관리", "/courses/#couple"),
        ("기업·단체 방문 관리", "/courses/#group"),
        ("가격 안내", "/courses/#price"),
        ("코스 선택 가이드", "/courses/#guide"),
    ]),
    ("예약안내", "/reservation/", [
        ("예약 방법", "/reservation/#how"),
        ("예약 가능 시간", "/reservation/#hours"),
        ("방문 가능 장소", "/reservation/#place"),
        ("결제 안내", "/reservation/#payment"),
        ("변경·취소 안내", "/reservation/#change"),
        ("예약 전 체크사항", "/reservation/#check"),
    ]),
    ("이용가이드", "/guide/", [
        ("처음 이용하시는 분", "/guide/#first"),
        ("방문 전 준비사항", "/guide/#prepare"),
        ("위생 및 안전 기준", "/guide/#hygiene"),
        ("관리 후 주의사항", "/guide/#after"),
        ("금지행위 안내", "/guide/#prohibited"),
        ("이용 FAQ", "/guide/#faq"),
    ]),
    ("매거진", "/magazine/", [
        ("전체 글", "/magazine/"),
        ("마사지 비교 가이드", "/magazine/swedish-vs-thai/"),
        ("처음 이용 가이드", "/magazine/first-time-guide/"),
        ("수면과 마사지", "/magazine/sleep-and-massage/"),
        ("운동 후 회복", "/magazine/post-workout-timing/"),
        ("어깨·목 결림 관리", "/magazine/neck-shoulder-care/"),
        ("부모님 선물 가이드", "/magazine/parents-gift/"),
    ]),
    ("후기", "/reviews/", [
        ("전체 후기", "/reviews/"),
        ("지역별 후기", "/reviews/#area"),
        ("역세권 후기", "/reviews/#station"),
        ("후기 작성 안내", "/reviews/#write"),
    ]),
    ("고객센터", "/support/", [
        ("공지사항", "/support/#notice"),
        ("자주 묻는 질문", "/support/#faq"),
        ("1:1 문의", "/support/#contact"),
        ("제휴·기업 문의", "/support/#biz"),
        ("개인정보처리방침", "/support/privacy/"),
        ("이용약관", "/support/terms/"),
    ]),
]
