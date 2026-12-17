"""[복원] 국가별 폭염 기준온도 = 기준기간 6~8월 일 최고기온의 90% 백분위수 (논문: 1981~2010).

원본 생성 코드(temp_percent_90_europe_reproj.bin)는 전달되지 않았다. 논문 설명을 따라 복원했다.
 - 입력 : REPROJ/t2m_max_{YYYYMMDD}.bin (K, 900x1340), 기준기간 전체
 - 계산 : 국가별로 (화소 x 일) 값을 모아 90% 백분위수. 메모리를 아끼려고 0.05K 간격 히스토그램으로 근사한다.
 - 출력 : WORK/index/temp_percent_90_europe_reproj.bin (화소마다 해당 국가의 기준온도, 국가 밖은 -999)

사용: python -m pipeline.s02_country_threshold [--baseline 1981 2010]
"""
import argparse
import numpy as np
from . import config as C
from .common import daily_files, read_grid

LO, HI, STEP = 200.0, 340.0, 0.05


def threshold_map(files, country, q=90.0):
    nb = int(round((HI - LO) / STEP))
    ncty = int(country.max())
    hist = np.zeros((ncty + 1, nb), dtype=np.int64)
    inside = country > 0
    cid = country[inside].astype(int)
    for f in files:
        v = read_grid(f)[inside]
        ok = np.isfinite(v)
        b = np.clip(((v[ok] - LO) / STEP).astype(int), 0, nb - 1)
        np.add.at(hist, (cid[ok], b), 1)
    out = np.full(country.shape, -999.0, dtype="f4")
    for k in range(1, ncty + 1):
        h = hist[k]
        if h.sum() == 0:
            continue
        idx = int(np.searchsorted(np.cumsum(h), q / 100.0 * h.sum()))
        out[country == k] = LO + (idx + 0.5) * STEP
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", nargs=2, type=int, default=list(C.BASELINE))
    a = ap.parse_args()
    g = C.load_geo()
    files = []
    for y in range(a.baseline[0], a.baseline[1] + 1):
        files += daily_files(C.REPROJ, "t2m_max", y, C.SUMMER_MONTHS)
    if not files:
        raise SystemExit("기준기간의 재투영 최고기온 파일이 없다. s03, s04를 먼저 실행하라.")
    C.ensure(C.INDEX)
    t = threshold_map(files, g["country"])
    t.tofile(C.INDEX / "temp_percent_90_europe_reproj.bin")
    print("기준온도 저장:", len(files), "일 사용")


if __name__ == "__main__":
    main()
