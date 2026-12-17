"""연도별 폭염 지수 HWD(폭염일 비율)·HWI(기준 초과 강도 평균).

원본: 03_Index_Modeling/HWI_HWD_recalc.py (국가별 기준온도, 7~8월). Basemap 그림은 matplotlib으로 교체.
 HWD = (일 최고기온 >= 기준온도 인 날 수) / 전체 일 수
 HWI = (기준 초과량 합) / 전체 일 수
출력: INDEX/HWD_{연도}.bin, HWI_{연도}.bin  (국가 밖은 0)

사용: python -m pipeline.s06_hwd_hwi
"""
import numpy as np
from . import config as C
from .common import daily_files, read_grid


def hw_indices(days, thr, country):
    hwd = np.zeros(thr.shape, "f4")
    hwi = np.zeros(thr.shape, "f4")
    n = 0
    for d in days:
        n += 1
        hot = d >= thr
        hwd += hot
        hwi += np.where(hot, d - thr, 0.0)
    n = float(max(n, 1))
    inside = country > 0
    return np.where(inside, hwd / n, 0).astype("f4"), np.where(inside, hwi / n, 0).astype("f4")


def main():
    g = C.load_geo()
    thr = read_grid(C.INDEX / "temp_percent_90_europe_reproj.bin")
    C.ensure(C.INDEX)
    for y in C.YEARS:
        files = daily_files(C.REPROJ, "t2m_max", y, C.HW_MONTHS)
        if not files:
            print(y, "파일 없음, 건너뜀")
            continue
        hwd, hwi = hw_indices((read_grid(f) for f in files), thr, g["country"])
        hwd.tofile(C.INDEX / f"HWD_{y}.bin")
        hwi.tofile(C.INDEX / f"HWI_{y}.bin")
        print(y, "HWD/HWI 저장", len(files), "일")


if __name__ == "__main__":
    main()
