#!/usr/bin/env python3
"""Google Indexing API 색인 통보 (선택).

⚠ 공식 안내: Google Indexing API 는 본래 JobPosting·BroadcastEvent 페이지용이다.
일반 페이지에 대해 공식 지원 대상은 아니지만, URL_UPDATED 통보가 크롤을 유도하는
용도로 쓰이기도 한다. 일반 페이지의 정석적인 빠른 색인 경로는
①Search Console 에 sitemap.xml 제출 ②IndexNow(빙·네이버) 이며,
이 스크립트는 보조 수단으로만 사용할 것.

준비:
  1) Google Cloud 프로젝트에서 Indexing API 활성화
  2) 서비스 계정 생성 → JSON 키 다운로드
  3) Search Console 에서 해당 서비스 계정 이메일을 '소유자'로 추가
  4) pip install google-auth requests   (또는 tools/requirements.txt)

사용법:
  GOOGLE_SA_JSON=/path/service-account.json python3 tools/google_indexing.py
  GOOGLE_SA_JSON=... python3 tools/google_indexing.py https://.../magazine/new-post/

기본 일일 쿼터는 200건이다. (대량은 분할 실행)
"""
import os
import re
import sys
import json
import time
import urllib.request
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from content.site import BASE_URL  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENDPOINT = "https://indexing.googleapis.com/v3/urlNotifications:publish"
SCOPES = ["https://www.googleapis.com/auth/indexing"]


def get_token(sa_json: str) -> str:
    try:
        from google.oauth2 import service_account
        import google.auth.transport.requests
    except ImportError:
        sys.exit("의존성이 필요합니다:  pip install google-auth requests")
    creds = service_account.Credentials.from_service_account_file(
        sa_json, scopes=SCOPES)
    creds.refresh(google.auth.transport.requests.Request())
    return creds.token


def urls_from_sitemap() -> list:
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path):
        sys.exit("sitemap.xml 이 없습니다. 먼저 python3 build.py 를 실행하세요.")
    with open(path, encoding="utf-8") as f:
        return re.findall(r"<loc>(.*?)</loc>", f.read())


def notify(token: str, url: str) -> None:
    data = json.dumps({"url": url, "type": "URL_UPDATED"}).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT, data=data, method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"  [{resp.status}] {url}")
    except urllib.error.HTTPError as e:
        print(f"  [{e.code}] {url}  {e.read().decode('utf-8','ignore')[:160]}")
    except urllib.error.URLError as e:
        print(f"  [ERR] {url}  {e.reason}")


def main() -> None:
    sa_json = os.environ.get("GOOGLE_SA_JSON")
    if not sa_json or not os.path.exists(sa_json):
        sys.exit("환경변수 GOOGLE_SA_JSON 에 서비스 계정 JSON 경로를 지정하세요.")
    args = [a for a in sys.argv[1:] if a.startswith("http")]
    urls = args if args else urls_from_sitemap()
    token = get_token(sa_json)
    print(f"Google Indexing API 통보 {len(urls)}개 URL")
    for i, u in enumerate(urls):
        notify(token, u)
        if i and i % 50 == 0:
            time.sleep(1)


if __name__ == "__main__":
    main()
