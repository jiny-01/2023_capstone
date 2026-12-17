"""[미검증] 원자료 내려받기. 계정이 필요하며 키는 코드에 넣지 않는다.

필요한 계정 설정
  ERA5 : ~/.cdsapirc (https://cds.climate.copernicus.eu 가입 후 발급)
  MODIS: 환경변수 EARTHDATA_USERNAME / EARTHDATA_PASSWORD (https://urs.earthdata.nasa.gov)

전체 기간은 수백 GB이므로 --years 로 범위를 줄여 쓴다.
사용: python -m pipeline.s00_download era5 --years 2003 2003
      python -m pipeline.s00_download modis --years 2003 2003
"""
import argparse
from . import config as C

AREA = [72, -22, 27, 45]  # N, W, S, E


def era5(y0, y1):
    import cdsapi
    c = cdsapi.Client()
    C.ensure(C.RAW_ERA5)
    months = ["06", "07", "08"]
    days = [f"{d:02d}" for d in range(1, 32)]
    for y in range(y0, y1 + 1):
        # 일 최고기온·일 강수 (ERA5 일 통계)
        c.retrieve("derived-era5-single-levels-daily-statistics", {
            "product_type": "reanalysis", "variable": ["2m_temperature"],
            "year": str(y), "month": months, "day": days,
            "daily_statistic": "daily_maximum", "time_zone": "utc+00:00",
            "frequency": "1_hourly", "area": AREA,
        }, str(C.RAW_ERA5 / f"t2m_max_{y}.nc"))
        c.retrieve("derived-era5-single-levels-daily-statistics", {
            "product_type": "reanalysis", "variable": ["total_precipitation"],
            "year": str(y), "month": months, "day": days,
            "daily_statistic": "daily_sum", "time_zone": "utc+00:00",
            "frequency": "1_hourly", "area": AREA,
        }, str(C.RAW_ERA5 / f"precip_{y}.nc"))
        # 가뭄 코드 (CEMS 화재 기상 지수)
        c.retrieve("cems-fire-historical-v1", {
            "product_type": "reanalysis", "variable": ["drought_code"],
            "dataset_type": "consolidated_dataset", "system_version": ["4_1"],
            "year": str(y), "month": months, "day": days, "grid": "0.25/0.25",
            "data_format": "netcdf",
        }, str(C.RAW_ERA5 / f"drought_{y}.nc"))


def modis(y0, y1):
    import earthaccess
    earthaccess.login(strategy="environment")
    C.ensure(C.RAW_MODIS)
    bbox = (-22, 27, 45, 72)
    for short in ("MOD13C1", "MOD11C2"):  # NDVI·EVI 16일 합성, LST 8일 합성
        res = earthaccess.search_data(short_name=short, version="061", bounding_box=bbox,
                                      temporal=(f"{y0}-06-01", f"{y1}-08-31"))
        earthaccess.download(res, str(C.RAW_MODIS))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["era5", "modis"])
    ap.add_argument("--years", nargs=2, type=int, default=[2003, 2003])
    a = ap.parse_args()
    (era5 if a.kind == "era5" else modis)(*a.years)
