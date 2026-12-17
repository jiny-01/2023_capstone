"""지역(국가 또는 위경도 상자)의 평균 시계열을 CSV로 만든다.

대체하는 원본: 01_Preprocessing/binary_analysis/ 의 변수별 복사본
  bin_ndvi_yearly, bin_ndvi_mean_calc, bin_ndvi_masked_mean, bin_drought_mean_calc,
  study3_sy_ndvi, study3_sy_v2_temp, study3_timeseries, 03_Index_Modeling/drought.py, precipitation.py
  (지역 상자와 변수 이름만 달랐던 같은 코드를 하나로 합쳤다)

입력 : 재투영 일별 바이너리(temp, drought, precip) 또는 품질 처리한 MODIS 바이너리(ndvi, evi, lst)
출력 : CSV/{지역}_{변수}_timeseries.csv  (열: date=YYYYMMDD, mean)

사용
  python -m analysis.region_timeseries --var ndvi --region Hungary
  python -m analysis.region_timeseries --var temp --bbox 54 36 57 39 --name Moscow   # S W N E
"""
import argparse
import numpy as np
import pandas as pd
from pipeline import config as C
from pipeline.common import country_names, date_of, doy_date, read_grid

DAILY = {"temp": "t2m_max", "drought": "drought", "precip": "precip"}   # 폴더: REPROJ
COMPOSITE = {"ndvi": "ndvi", "evi": "evi", "lst": "lst"}                # 폴더: BIN_MODIS


def region_mask(geo, region=None, bbox=None):
    if region:
        names = country_names()
        if region not in names:
            raise SystemExit(f"국가 이름을 찾지 못함: {region}. Europe_countries.txt 참고")
        return geo["country"] == names.index(region) + 1
    s, w, n, e = bbox
    return (geo["lat"] >= s) & (geo["lat"] <= n) & (geo["lon"] >= w) & (geo["lon"] <= e) & (geo["country"] > 0)


def series(var, mask):
    if var in DAILY:
        folder, pre, to_date = C.REPROJ, DAILY[var], date_of
    else:
        folder, pre, to_date = C.BIN_MODIS, COMPOSITE[var], doy_date
    rows = []
    for f in sorted(folder.glob(f"{pre}_*.bin")):
        v = read_grid(f)[mask]
        v = v[np.isfinite(v) & (v > 0)]
        rows.append((to_date(f).strftime("%Y%m%d"), float(v.mean()) if v.size else np.nan))
    return pd.DataFrame(rows, columns=["date", "mean"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--var", required=True, choices=list(DAILY) + list(COMPOSITE))
    ap.add_argument("--region", help="국가 이름 (Europe_countries.txt)")
    ap.add_argument("--bbox", nargs=4, type=float, metavar=("S", "W", "N", "E"))
    ap.add_argument("--name", help="출력 파일에 쓸 지역 이름")
    a = ap.parse_args()
    if not a.region and not a.bbox:
        ap.error("--region 또는 --bbox 가 필요하다")
    geo = C.load_geo()
    mask = region_mask(geo, a.region, a.bbox)
    if not mask.any():
        raise SystemExit("지역에 해당하는 화소가 없다")
    df = series(a.var, mask)
    C.ensure(C.CSV)
    out = C.CSV / f"{a.name or a.region}_{a.var}_timeseries.csv"
    df.to_csv(out, index=False)
    print(f"저장: {out} ({len(df)}행, 지역 화소 {int(mask.sum())}개)")


if __name__ == "__main__":
    main()
