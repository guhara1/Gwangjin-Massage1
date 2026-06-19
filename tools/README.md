# 색인 통보 도구 (tools/)

네이버·구글·빙에 가장 빠르게 색인시키기 위한 스크립트 모음입니다.

## 빌드가 자동 생성하는 색인 자산

`python3 build.py` 실행 시 루트에 함께 생성됩니다.

| 파일 | 용도 |
|---|---|
| `sitemap.xml` | 색인 허용 페이지 전체 + `<lastmod>`. Search Console·네이버 서치어드바이저에 제출 |
| `rss.xml` | 콘텐츠 피드. 크롤 발견을 돕고 RSS 제출 도구와 호환 |
| `robots.txt` | 두 사이트맵(sitemap·rss) 위치 안내 |
| `{INDEXNOW_KEY}.txt` | IndexNow 키 검증 파일 (`https://<도메인>/{KEY}.txt` 로 서빙) |

## 1. IndexNow — 빙·네이버 즉시 통보 (의존성 없음, 권장)

네이버·빙은 IndexNow 참여 엔진입니다. 한 번 통보하면 참여 엔진 전체로 전달됩니다.

```bash
# (1) 배포 후, 키 파일이 https://<도메인>/{KEY}.txt 로 200 응답하는지 먼저 확인
# (2) 최초 일괄 통보 — sitemap.xml 의 모든 URL을 빙·네이버에 즉시 통보
python3 tools/indexnow.py

# (3) 글/페이지를 새로 올리거나 수정할 때 — 해당 URL만 통보
python3 tools/indexnow.py https://gwangjin-massage1.pages.dev/magazine/new-post/
```

> 200/202 = 접수 완료. 403/422 가 나오면 키 파일이 실제 도메인에서
> 서빙되는지(배포 완료 여부)를 확인하세요.

## 2. Google — sitemap 제출 + Search Console (정석)

구글은 IndexNow 미참여입니다. 일반 페이지의 빠른 색인 경로는:

1. **Search Console** 에 `https://<도메인>/sitemap.xml` 제출
2. 새 글은 Search Console **URL 검사 → 색인 생성 요청**
3. (보조) `tools/google_indexing.py` — 아래 참고

> 참고: 구글의 sitemap **ping 엔드포인트는 2023년 폐지**되었습니다.
> 빙 ping 도 IndexNow 로 대체되었습니다. 그래서 별도 ping 스크립트는 두지 않고
> IndexNow + Search Console 조합을 사용합니다.

### (선택) Google Indexing API

⚠ 공식적으로는 JobPosting·BroadcastEvent 페이지용 API입니다. 일반 페이지는
공식 지원 대상이 아니지만 크롤 유도 보조 수단으로 쓰기도 합니다.

```bash
pip install -r tools/requirements.txt          # google-auth, requests
# Cloud 콘솔에서 Indexing API 활성화 + 서비스계정 JSON 발급 +
# Search Console 에 서비스계정 이메일을 '소유자'로 추가한 뒤:
GOOGLE_SA_JSON=/path/sa.json python3 tools/google_indexing.py
```

## 새 글 올릴 때 루틴 (요약)

```bash
python3 build.py                  # 사이트맵·rss·키파일 갱신
git add -A && git commit && git push   # 배포(Cloudflare Pages 자동 빌드)
python3 tools/indexnow.py <새 URL>     # 빙·네이버 즉시 통보
# 구글은 Search Console 에서 URL 검사 → 색인 요청
```
