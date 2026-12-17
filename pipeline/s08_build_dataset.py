"""변수별 연도 지도 -> 화소 단위 통합 CSV (국가 안 화소만).

원본: 04_Statistical_Analysis/make_df_all_mean_variables.py
출력: CSV/Europe_summer_mean_all_area.csv  (열: year, area, lat, lon, NDVI, EVI, LST, drought, precipitation, max_temp, HWI, HWD)
사용: python -m pipeline.s08_build_dataset
"""
import numpy as np
import pandas as pd
from . import config as C
from .common import read_grid

SOURCES = {  # 열 이름 -> (폴더, 파일 접두어)
    "NDVI": (C.SUMMER, "ndvi"), "EVI": (C.SUMMER, "evi"), "LST": (C.SUMMER, "lst"),
    "drought": (C.SUMMER, "drought"), "precipitation": (C.SUMMER, "precip"),
    "max_temp": (C.SUMMER, "temp"), "HWI": (C.INDEX, "HWI"), "HWD": (C.INDEX, "HWD"),
}


def main():
    g = C.load_geo()
    inside = g["country"] > 0
    frames = []
    for y in C.YEARS:
        cols = {"year": y, "area": g["country"][inside].astype(int),
                "lat": g["lat"][inside], "lon": g["lon"][inside]}
        missing = []
        for col, (folder, pre) in SOURCES.items():
            f = folder / f"{pre}_{y}.bin"
            if f.exists():
                cols[col] = read_grid(f)[inside]
            else:
                missing.append(col)
        if missing:
            print(y, "없는 변수:", missing)
        frames.append(pd.DataFrame(cols))
    df = pd.concat(frames, ignore_index=True)
    C.ensure(C.CSV)
    df.to_csv(C.CSV / "Europe_summer_mean_all_area.csv", index=False)
    print("통합 CSV:", df.shape)


if __name__ == "__main__":
    main()
