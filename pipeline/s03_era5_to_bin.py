"""ERA5 NetCDF -> 유럽 영역(27~72N, 22W~45E) 일별 float32 바이너리 (181x269, 북쪽이 첫 행).

원본: 01_Preprocessing/capstone_ERA5_*_cut_tobin.py 를 변수 공통으로 정리.
출력 이름: {변수}_{YYYYMMDD}.bin   (t2m_max: K, drought: DC, precip: mm)

사용: python -m pipeline.s03_era5_to_bin
출력은 SUMMER_MONTHS(6~8월)에 해당하는 날만 저장한다 (전체 기간을 받아도 디스크를 아낀다).
"""
import numpy as np
from . import config as C

# 파일 접두어 -> (NetCDF 변수 후보, 단위 변환)
VARS = {
    "t2m_max": (["t2m", "mx2t"], lambda a: a),
    "precip": (["tp"], lambda a: a * 1000.0),   # m -> mm
    "drought": (["drought_code", "dc"], lambda a: a),
}


def _name(ds, cands):
    for n in cands:
        if n in ds.variables:
            return n
    raise KeyError(f"변수를 찾지 못함: {cands} / 가진 변수: {list(ds.data_vars)}")


def convert(nc_path, prefix, months=C.SUMMER_MONTHS):
    import pandas as pd
    import xarray as xr
    ds = xr.open_dataset(nc_path)
    lat = "latitude" if "latitude" in ds.coords else "lat"
    lon = "longitude" if "longitude" in ds.coords else "lon"
    tdim = "valid_time" if "valid_time" in ds.coords else "time"
    cands, conv = VARS[prefix]
    da = ds[_name(ds, cands)]
    da = da.sortby(lat, ascending=False).sel({lat: slice(72, 27), lon: slice(-22, 45)})
    n = 0
    for i in range(da.sizes[tdim]):
        ts = pd.to_datetime(str(da[tdim][i].values))
        if ts.month not in months:
            continue
        day = ts.strftime("%Y%m%d")
        arr = conv(np.asarray(da.isel({tdim: i}), dtype="f4"))
        if arr.shape != (C.ENY, C.ENX):
            raise ValueError(f"{day}: 격자 {arr.shape} (기대 {(C.ENY, C.ENX)}). area/격자를 확인하세요.")
        arr.astype("f4").tofile(C.BIN_ERA5 / f"{prefix}_{day}.bin")
        n += 1
    return n


def main():
    C.ensure(C.BIN_ERA5)
    for prefix in VARS:
        for f in sorted(C.RAW_ERA5.glob(f"{prefix}_*.nc")):
            print("변환:", f.name)
            convert(f, prefix)


if __name__ == "__main__":
    main()
