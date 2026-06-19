# 전체 페이지 목록 집계
from . import (main, areas, dongs1, dongs2, stations, living,
               themes, info, magazine, about)

PAGES = (
    [main.PAGE]
    + areas.PAGES          # 관악구 허브 + 봉천권·신림권·남현권 권역 페이지
    + dongs1.PAGES         # 봉천권 행정동 9개
    + dongs2.PAGES         # 신림권 행정동 11개 + 남현권 1개
    + stations.PAGES       # 역세권 허브 + 10개 역
    + living.PAGES         # 생활권 허브 + 10개 생활권·거점
    + themes.PAGES
    + info.PAGES
    + magazine.PAGES
    + [about.PAGE]
)
