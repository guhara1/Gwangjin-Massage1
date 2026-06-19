# 메인 페이지 — 허브 역할. 모든 키워드를 밀어 넣지 않고 상세 페이지로 연결한다.
from .site import BASE_URL, BRAND, PHONE, PHONE_DISPLAY
from .pricing import PRICING

_NAVER_VERIFY = '<meta name="naver-site-verification" content="2ab1ad72704639b50c30f5211c1d08fff216dd35" />\n'

_JSONLD = f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "HealthAndBeautyBusiness",
  "name": "{BRAND}",
  "telephone": "{PHONE}",
  "url": "{BASE_URL}/",
  "image": "{BASE_URL}/assets/og-image.png",
  "description": "관악구 전지역 방문 출장마사지·홈타이 예약 안내",
  "areaServed": {{
    "@type": "AdministrativeArea",
    "name": "서울특별시 관악구"
  }},
  "openingHours": "Mo-Su 00:00-24:00",
  "priceRange": "₩90,000 - ₩180,000"
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {{
      "@type": "Question",
      "name": "관악구 전지역 방문이 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "예약 시간, 정확한 위치, 배정 상황에 따라 가능 여부가 달라집니다. 봉천권·신림권·남현권 권역 안내와 행정동 페이지에서 생활권 기준으로 확인할 수 있습니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "신림역이나 서울대입구역 근처도 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "주요 역세권은 역 상세 페이지에서 주변 생활권과 함께 안내합니다. 정확한 가능 여부는 예약 시 위치를 기준으로 확인합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "신림역은 2호선과 신림선 페이지가 따로 있나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "신림역은 환승역이라도 페이지를 하나만 운영합니다. 노선별로 페이지를 나누면 내용이 겹치기 때문에 한 페이지에서 환승 특징까지 함께 안내합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "당일 예약도 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "가능할 수 있지만 저녁 시간대와 주말은 문의가 많을 수 있어 사전 예약을 권장합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "테마별 관리는 어디에서 확인하나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "스웨디시, 타이마사지, 홈케어 등 테마별 안내 페이지에서 특징과 추천 대상을 확인할 수 있습니다."
      }}
    }}
  ]
}}
</script>
"""

_HERO = f"""<section class="hero">
  <div class="hero-inner">
    <p class="hero-badge">Premium Visiting Spa · 관악구 전지역</p>
    <h1>관악 출장마사지·관악구 홈타이<br>지역별 예약 안내</h1>
    <p class="hero-lead">샵까지 갈 필요 없이, 계신 곳에서 받는 프리미엄 방문 관리.<br>자택·오피스텔·고시원·숙소 어디든 전화 한 통이면 예약이 끝납니다.</p>
    <div class="hero-actions">
      <a class="hero-btn primary" href="tel:{PHONE}">📞 {PHONE_DISPLAY}</a>
      <a class="hero-btn" href="/courses/">코스 안내 보기</a>
    </div>
    <ul class="hero-stats">
      <li><strong>3개</strong><span>대표 권역</span></li>
      <li><strong>21개</strong><span>행정동 안내</span></li>
      <li><strong>10개</strong><span>역세권 안내</span></li>
      <li><strong>24시간</strong><span>예약 상담</span></li>
    </ul>
  </div>
</section>
"""

_BODY = f"""
<section id="service">
<h2>관악구에서 출장마사지를 찾는 이유</h2>
<p>관악 출장마사지를 찾는 분들은 대부분 지금 계신 곳에서 가까운 방문 가능 지역을 먼저 확인합니다. 관악구는 신림역과 서울대입구역을 중심으로 한 2호선 생활권, 관악산과 서울대 인근을 잇는 신림선 생활권, 남현동과 사당 인접 생활권이 함께 있는 자치구입니다. 그래서 이 사이트는 "관악 전지역 가능"이라고만 적는 대신, 봉천권·신림권·남현권으로 권역을 나누고 그 아래에 행정동과 역세권, 생활권 안내를 연결하는 구조로 만들었습니다. {BRAND}는 예약 확인부터 방문 관리까지 정해진 절차에 따라 진행하며, 처음 이용하시는 분도 어렵지 않게 예약하실 수 있도록 각 단계를 명확히 안내해 드립니다. 상세한 내용은 권역별·행정동별·역세권별·생활권별 안내 페이지에서 확인하실 수 있습니다.</p>
</section>

<section id="coverage">
<h2>봉천권·신림권·남현권 생활권 차이</h2>
<p>관악구는 봉천동, 신림동, 남현동이라는 큰 법정동 이름이 익숙하지만 실제 행정동은 스물한 곳으로 더 세분되어 있습니다. 봉천권은 서울대입구역·봉천역·낙성대역을 중심으로 보라매동, 은천동, 성현동, 중앙동, 청림동, 행운동, 청룡동, 낙성대동, 인헌동이 묶입니다. 신림권은 신림역·서원역·서울대벤처타운역·관악산역과 난곡·난향 생활권을 중심으로 신림동, 신사동, 조원동, 미성동, 난곡동, 난향동, 서원동, 신원동, 서림동, 삼성동, 대학동이 이어집니다. 남현권은 남현동 한 곳으로, 사당 인접 생활권 성격이 강합니다. 같은 관악구라도 권역마다 주거 형태와 생활 리듬이 달라 방문 시간대와 공간 준비 안내도 조금씩 다릅니다.</p>
<ul class="card-grid">
<li><a href="/gwanak-gu/bongcheon/">봉천권</a></li>
<li><a href="/gwanak-gu/sillim/">신림권</a></li>
<li><a href="/gwanak-gu/namhyeon/">남현권</a></li>
</ul>
</section>

<section id="areas">
<h2>대표 행정동별 방문 가능 지역 안내</h2>
<p>행정동 안내에서는 각 동의 생활권 특징, 가까운 역세권, 방문 전 확인사항, 예약 가능 시간, 어울리는 테마를 동마다 고유한 내용으로 설명합니다. 검색 수요가 큰 동부터 살펴보시고, 거주하시거나 머무시는 동을 선택해 주세요. 전체 행정동은 각 권역 페이지에서 한눈에 확인하실 수 있습니다.</p>
<ul class="card-grid">
<li><a href="/gwanak-gu/sillim-dong/">신림동</a></li>
<li><a href="/gwanak-gu/cheongnyong-dong/">청룡동</a></li>
<li><a href="/gwanak-gu/nakseongdae-dong/">낙성대동</a></li>
<li><a href="/gwanak-gu/daehak-dong/">대학동</a></li>
<li><a href="/gwanak-gu/boramae-dong/">보라매동</a></li>
<li><a href="/gwanak-gu/nangok-dong/">난곡동</a></li>
<li><a href="/gwanak-gu/seowon-dong/">서원동</a></li>
<li><a href="/gwanak-gu/namhyeon-dong/">남현동</a></li>
</ul>
<p>관악구 전체 구조가 궁금하시면 <a href="/gwanak-gu/">관악구 전체 안내</a>에서 권역과 행정동을 한눈에 확인하실 수 있습니다.</p>
</section>

<section id="stations">
<h2>신림역·서울대입구역·낙성대역·봉천역 역세권 안내</h2>
<p>역세권 안내는 관악구를 지나는 2호선 중심축과 신림선 생활권을 기준으로 구성합니다. 각 역 페이지에서는 인근 생활권, 주변 대표 동, 예약 가능 시간, 방문 전 준비사항을 설명하며, 출구별 페이지나 역과 테마를 조합한 페이지는 만들지 않습니다. 신림역처럼 2호선과 신림선이 만나는 환승역도 페이지는 하나로만 운영합니다.</p>
<ul class="card-grid">
<li><a href="/gwanak-gu/stations/sillim-station/">신림역</a></li>
<li><a href="/gwanak-gu/stations/snu-station/">서울대입구역</a></li>
<li><a href="/gwanak-gu/stations/nakseongdae-station/">낙성대역</a></li>
<li><a href="/gwanak-gu/stations/bongcheon-station/">봉천역</a></li>
<li><a href="/gwanak-gu/stations/sindaebang-station/">신대방역</a></li>
<li><a href="/gwanak-gu/stations/danggok-station/">당곡역</a></li>
<li><a href="/gwanak-gu/stations/seowon-station/">서원역</a></li>
<li><a href="/gwanak-gu/stations/venture-town-station/">서울대벤처타운역</a></li>
<li><a href="/gwanak-gu/stations/gwanaksan-station/">관악산역</a></li>
<li><a href="/gwanak-gu/stations/boramae-hospital-station/">보라매병원역</a></li>
</ul>
</section>

<section id="living">
<h2>신림선 관악산·서울대벤처타운·서원 생활권 안내</h2>
<p>신림선은 관악산역에서 샛강역까지 이어지는 경전철로, 관악구 안에서 신림·서원·서울대벤처타운·관악산 생활권을 연결합니다. 생활권 안내에서는 상권과 거점, 랜드마크를 기준으로 한 방문 정보를 역세권 안내와 다른 관점에서 정리했습니다. 신림역 상권, 신림동 고시촌, 관악산 입구, 난곡·난향처럼 같은 동 안에서도 분위기가 다른 거점을 따로 안내합니다.</p>
<ul class="card-grid">
<li><a href="/gwanak-gu/living/sillim-market/">신림역 상권</a></li>
<li><a href="/gwanak-gu/living/snu-area/">서울대입구 생활권</a></li>
<li><a href="/gwanak-gu/living/nakseongdae-area/">낙성대 생활권</a></li>
<li><a href="/gwanak-gu/living/bongcheon-area/">봉천동 생활권</a></li>
<li><a href="/gwanak-gu/living/gosichon/">신림동 고시촌</a></li>
<li><a href="/gwanak-gu/living/venture-town-area/">서울대벤처타운 생활권</a></li>
<li><a href="/gwanak-gu/living/gwanaksan-entrance/">관악산 입구</a></li>
<li><a href="/gwanak-gu/living/nangok-nanhyang/">난곡·난향</a></li>
<li><a href="/gwanak-gu/living/boramae-hospital-area/">보라매병원 인근</a></li>
<li><a href="/gwanak-gu/living/namhyeon-sadang/">남현동·사당 인접</a></li>
</ul>
</section>

<section id="themes">
<h2>테마별 관리 안내</h2>
<p>테마별 안내에서는 관리 유형별 특징, 추천 대상, 예약 전 확인사항을 설명합니다. 테마는 각각 독립 페이지로 운영하며, 지역 페이지와 역 페이지에서는 관련 테마로 연결만 해 드립니다. 특정 역과 테마를 조합한 페이지는 운영하지 않으니, 원하시는 관리 유형을 먼저 고른 뒤 예약 시 위치를 알려주시면 됩니다.</p>
<ul class="card-grid">
<li><a href="/themes/swedish/">스웨디시</a></li>
<li><a href="/themes/lomilomi/">로미로미</a></li>
<li><a href="/themes/thai/">타이마사지</a></li>
<li><a href="/themes/chinese/">중국마사지</a></li>
<li><a href="/themes/aroma/">아로마테라피</a></li>
<li><a href="/themes/homecare/">홈케어</a></li>
<li><a href="/themes/hotel-style/">호텔식마사지</a></li>
<li><a href="/themes/foot/">발마사지</a></li>
<li><a href="/themes/sports/">스포츠·경락</a></li>
<li><a href="/themes/skincare/">스킨케어</a></li>
<li><a href="/themes/waxing/">왁싱</a></li>
<li><a href="/themes/couple/">커플 관리</a></li>
<li><a href="/themes/24hours/">24시간</a></li>
<li><a href="/themes/overnight/">수면 가능</a></li>
</ul>
</section>

<section id="course">
<h2>코스 선택 안내</h2>
<p>코스는 이용 목적과 그날의 컨디션에 따라 선택하시는 것이 좋습니다. 누적된 피로를 풀고 싶은 분, 편안한 휴식이 필요한 분, 운동 후 근육 이완이 필요한 분, 숙소로 방문을 원하시는 분, 커플이 함께 받고 싶은 분 등 상황에 맞는 선택 기준을 <a href="/courses/">코스안내</a> 페이지에서 자세히 다룹니다. 고민되시면 예약 전화에서 상태를 말씀해 주세요. 함께 정해 드립니다.</p>
</section>

<section id="how">
<h2>예약 진행 방식</h2>
<p>예약은 다섯 단계로 진행됩니다. 먼저 희망 지역 또는 역 인근 위치를 확인하고, 희망 시간을 확인한 뒤, 코스와 인원을 정하고, 방문 가능 여부를 안내받은 다음, 예약을 확정합니다. 저녁 시간대나 주말에는 문의가 몰릴 수 있으므로 한두 시간 이상 여유를 두고 예약하시기를 권장합니다. 자세한 절차는 <a href="/reservation/">예약안내</a>에서 확인하실 수 있습니다.</p>
</section>

<section id="check">
<h2>관악 홈타이 예약 전 확인사항</h2>
<p>관악 홈타이는 자택, 오피스텔, 고시원, 숙소 인근에서 예약 가능 여부를 먼저 확인한 뒤 이용하는 방문형 관리 서비스입니다. 원활한 방문을 위해 정확한 주소, 공동현관 출입 방법, 주차 가능 여부, 조용한 공간 확보 여부를 미리 확인해 주시면 좋습니다. 난곡·난향이나 관악산 인근처럼 차량 이동 기준이 중요한 지역은 추가 이동비 여부와 방문 가능 시간을 예약 시 함께 확인해 드립니다. 준비사항 전체는 <a href="/guide/">이용가이드</a>에 정리되어 있습니다.</p>
</section>

<section id="safety">
<h2>위생 및 안전 안내</h2>
<p>건전하고 안전한 방문 관리를 위해 위생 기준, 예약 정보 확인, 개인정보 보호, 금지행위 안내를 명확히 제공합니다. 이용 전 서비스 범위와 유의사항을 확인해 주시고, 불법적이거나 무리한 요청은 어떤 경우에도 진행하지 않는다는 기준을 분명히 안내드립니다. 예약 정보는 관리 목적 외에 사용하지 않습니다.</p>
</section>

<section id="faq">
<h2>자주 묻는 질문</h2>
<div class="faq-item">
<h3>관악구 전지역 방문이 가능한가요?</h3>
<p>예약 시간, 정확한 위치, 배정 상황에 따라 가능 여부가 달라집니다. 봉천권·신림권·남현권 권역 안내와 행정동 페이지에서 생활권 기준으로 확인할 수 있습니다.</p>
</div>
<div class="faq-item">
<h3>신림역이나 서울대입구역 근처도 가능한가요?</h3>
<p>주요 역세권은 역 상세 페이지에서 주변 생활권과 함께 안내합니다. 정확한 가능 여부는 예약 시 위치를 기준으로 확인합니다.</p>
</div>
<div class="faq-item">
<h3>신림역은 2호선과 신림선 페이지가 따로 있나요?</h3>
<p>신림역은 환승역이라도 페이지를 하나만 운영합니다. 노선별로 페이지를 나누면 내용이 겹치기 때문에 한 페이지에서 환승 특징까지 함께 안내합니다.</p>
</div>
<div class="faq-item">
<h3>당일 예약도 가능한가요?</h3>
<p>가능할 수 있지만 저녁 시간대와 주말은 문의가 많을 수 있어 사전 예약을 권장합니다.</p>
</div>
<div class="faq-item">
<h3>테마별 관리는 어디에서 확인하나요?</h3>
<p>스웨디시, 타이마사지, 홈케어 등 테마별 안내 페이지에서 특징과 추천 대상을 확인할 수 있습니다.</p>
</div>
</section>

{PRICING}
<section id="contact" class="cta">
<h2>예약문의</h2>
<p>관악구 방문 관리 예약과 상담은 전화로 가장 빠르게 진행됩니다. 위치와 희망 시간을 알려주시면 가능 여부를 바로 확인해 드립니다.</p>
<a class="cta-phone" href="tel:{PHONE}">{PHONE_DISPLAY}</a>
</section>
"""

PAGE = {
    "path": "",
    "title": "관악 출장마사지｜관악구 홈타이 지역별 예약 안내",
    "desc": "관악 출장마사지·홈타이 예약 전 행정동, 역세권, 이용 기준을 정리했습니다.",
    "h1": "관악 출장마사지·관악구 홈타이 지역별 예약 안내",
    "body": _BODY,
    "extra_head": _NAVER_VERIFY + _JSONLD,
    "breadcrumb": [],
    "hero": _HERO,
}
