#!/usr/bin/env python3
"""IndexNow 즉시 색인 통보 — 빙·네이버(·얀덱스 등)에 URL 변경을 알린다.

IndexNow는 한 곳(api.indexnow.org)에 통보하면 참여 검색엔진 전체로 전달된다.
네이버와 빙(Bing) 모두 IndexNow 참여 엔진이다. (구글은 미참여 → tools/google_indexing.py 참고)

사용법:
  # 사이트 전체(sitemap.xml의 모든 URL) 일괄 통보 — 최초 1회 또는 대량 갱신 시
  python3 tools/indexnow.py

  # 특정 URL만 통보 — 글/페이지를 새로 올리거나 수정했을 때
  python3 tools/indexnow.py https://gwangjin-massage1.pages.dev/magazine/new-post/

전제 조건:
  1) python3 build.py 로 빌드하면 루트에 "{KEY}.txt" 키 파일이 생성된다.
  2) 그 파일이 실제 도메인(https://<도메인>/{KEY}.txt)에서 200으로 서빙되어야 한다.
     (배포가 끝난 뒤 실행할 것. 키 파일이 안 보이면 IndexNow가 통보를 거부한다.)

의존성 없음 — 표준 라이브러리(urllib)만 사용한다.
"""
import json
import os
import re
import sys
import urllib.request
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from content.site import BASE_URL, INDEXNOW_KEY  # noqa: E402

BASE = BASE_URL.rstrip("/")
HOST = re.sub(r"^https?://", "", BASE).split("/")[0]
KEY_LOCATION = f"{BASE}/{INDEXNOW_KEY}.txt"

# 통보 엔드포인트 — 생성 엔드포인트가 참여 엔진 전체로 전달하지만,
# 네이버·빙에는 직접도 함께 보내 확실히 한다. (중복 통보 허용됨)
ENDPOINTS = [
    "https://api.indexnow.org/indexnow",
    "https://searchadvisor.naver.com/indexnow",
    "https://www.bing.com/indexnow",
]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def urls_from_sitemap() -> list:
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path):
        sys.exit("sitemap.xml 이 없습니다. 먼저 python3 build.py 를 실행하세요.")
    with open(path, encoding="utf-8") as f:
        return re.findall(r"<loc>(.*?)</loc>", f.read())


def submit(url_list: list) -> None:
    payload = json.dumps({
        "host": HOST,
        "key": INDEXNOW_KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": url_list,
    }).encode("utf-8")

    print(f"통보 대상 {len(url_list)}개 URL · host={HOST}")
    print(f"keyLocation={KEY_LOCATION}\n")
    for ep in ENDPOINTS:
        req = urllib.request.Request(
            ep, data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                print(f"  [{resp.status}] {ep}  →  {resp.reason}")
        except urllib.error.HTTPError as e:
            # 200/202 외 코드도 의미가 있으므로 그대로 출력
            body = e.read().decode("utf-8", "ignore")[:200]
            print(f"  [{e.code}] {ep}  →  {e.reason}  {body}")
        except urllib.error.URLError as e:
            print(f"  [ERR] {ep}  →  {e.reason}")
    print("\n참고: 200/202 = 접수 완료. 422/403 이면 키 파일 서빙 여부를 확인하세요.")


def main() -> None:
    args = [a for a in sys.argv[1:] if a.startswith("http")]
    url_list = args if args else urls_from_sitemap()
    if not url_list:
        sys.exit("통보할 URL 이 없습니다.")
    # IndexNow 1회 최대 10,000개. 초과 시 분할.
    for i in range(0, len(url_list), 10000):
        submit(url_list[i:i + 10000])


if __name__ == "__main__":
    main()
