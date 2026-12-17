"""연도별 여름철 평균 (최고기온·가뭄코드·강수·NDVI·EVI·LST).

원본: 03_Index_Modeling/{max_temp,drought_code,precipitation,LST,NDVI_summer}_mean.py 를 하나로 통합.
 - 일별 자료(최고기온·가뭄·강수): 6~8월 일평균
 - 합성 자료(NDVI·EVI·LST): 6~8월에 속한 합성 영상 평균. 값이 유효한(양수) 화소만 평균에 넣는다.
출력: SUMMER/{변수}_{연도}.bin  (국가 밖은 0)

사용: python -m pipeline.s07_summer_mean
"""
import numpy as np
from . import config as C
from .common import daily_files, doy_date, read_grid


def masked_mean(arrays):
    s = cnt = None
    for a in arrays:
        ok = np.isfinite(a) & (a > 0)
        s = np.where(ok, a, 0.0) if s is None else s + np.where(ok, a, 0.0)
        cnt = ok.astype("f4") if cnt is None else cnt + ok
    return np.where(cnt > 0, s / np.maximum(cnt, 1), 0).astype("f4")


def main():
    g = C.load_geo()
    inside = g["country"] > 0
    C.ensure(C.SUMMER)
    daily = {"temp": "t2m_max", "drought": "drought", "precip": "precip"}
    comp = {"ndvi": "ndvi", "evi": "evi", "lst": "lst"}
    for y in C.YEARS:
        for key, pre in daily.items():
            fs = daily_files(C.REPROJ, pre, y, C.SUMMER_MONTHS)
            if fs:
                m = masked_mean(read_grid(f) for f in fs)
                np.where(inside, m, 0).astype("f4").tofile(C.SUMMER / f"{key}_{y}.bin")
        for key, pre in comp.items():
            fs = [f for f in sorted(C.BIN_MODIS.glob(f"{pre}_{y}*.bin")) if doy_date(f).month in C.SUMMER_MONTHS]
            if fs:
                m = masked_mean(read_grid(f) for f in fs)
                np.where(inside, m, 0).astype("f4").tofile(C.SUMMER / f"{key}_{y}.bin")
        print(y, "여름철 평균 저장")


if __name__ == "__main__":
    main()
