# 바로GO — 관악 출장마사지·홈타이 안내 사이트

서울 관악구 전지역 방문 관리(출장마사지·홈타이) 안내용 정적 사이트입니다.
예약전화: **0508-202-4719**

## 구조

- 정적 HTML 사이트 — 어느 호스팅(GitHub Pages, Netlify, 일반 웹서버)에서든 그대로 서빙 가능
- `build.py` + `content/` 패키지에서 페이지를 생성하는 빌드 방식
- 생성물(각 디렉터리의 `index.html`, `sitemap.xml`, `robots.txt`)도 저장소에 포함

```
build.py            # 빌드 스크립트 (레이아웃·글자수 검사·sitemap 생성)
content/
  site.py           # 상호·전화·BASE_URL·메뉴 구조
  main.py           # 메인 페이지 (+ HealthAndBeautyBusiness/FAQPage JSON-LD)
  areas.py          # 지역: 관악구 허브 + 봉천권·신림권·남현권 권역 3개
  dongs1.py         # 봉천권 행정동 9개
  dongs2.py         # 신림권 행정동 11개 + 남현권 1개
  stations.py       # 역세권: 허브 + 2호선·신림선 역 10개
  living.py         # 생활권·주요 거점: 허브 + 10개
  themes.py         # 테마별: 허브 + 14개 테마
  info.py           # 출장마사지 안내·코스·예약·가이드·후기·고객센터·약관
  magazine.py       # 매거진 허브 + 아티클 (Article JSON-LD)
  about.py          # 운영자 소개 (E-E-A-T)
  pricing.py        # 공용 요금 블록
assets/             # CSS(프리미엄 옵시디언+샴페인 골드 팔레트, Pretendard), 모바일 내비 JS
```

## 빌드

```bash
python3 build.py
```

빌드 시 페이지별 본문 글자수 리포트가 출력됩니다.

## SEO 운영 원칙 (빌드에 강제됨)

- 본문 **2,000자 미만 페이지는 자동 `noindex`** 처리되고 sitemap에서 제외
- 메타 디스크립션은 **80자 이내**(네이버 기준)로 작성
- 행정동은 봉천권·신림권·남현권 3권역을 중간 허브로 묶어 안내 (행정동 21개 페이지)
- 역은 역 1개당 페이지 1개 — 신림역 같은 환승역도 URL 하나, 노선별·출구별 페이지 없음
- 사당역·보라매역처럼 행정구역 경계가 애매한 역은 단독 페이지 대신 본문 보조 설명
- **지역+역+테마 조합 페이지 없음** (도어웨이 방지) — 테마는 독립 페이지로만 운영
- 역세권 페이지(교통·동선)와 생활권 페이지(상권·거점)는 관점을 달리해 중복 회피
- 모든 페이지 본문은 페이지별 고유 작성 (지역명만 바꾼 복붙 없음)

## 배포 전 해야 할 일

1. `content/site.py`의 `BASE_URL`을 실제 도메인으로 변경
2. `python3 build.py` 재실행 (canonical·sitemap·robots.txt에 반영됨)
3. 파비콘/OG 이미지(`assets/og-image.png`, `apple-touch-icon.png`, `icon-*.png`, `favicon*.png/ico`)를
   상호 "바로GO" 기준으로 재생성 (현재 SVG 파비콘은 교체 완료, PNG는 재생성 필요)
4. Google Search Console·네이버 서치어드바이저에 `sitemap.xml` 제출
