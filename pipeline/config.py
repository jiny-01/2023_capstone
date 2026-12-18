"""경로·격자 설정. 모든 pipeline 스크립트가 이 파일을 통해 경로를 읽는다.

환경변수로 덮어쓸 수 있다.
  CAPSTONE_DATA : 원자료·중간 산출물 루트 (기본: <저장소>/work)
"""
import os
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
GEO = REPO / "data" / "geo"                      # 저장소에 포함된 격자·마스크
WORK = Path(os.environ.get("CAPSTONE_DATA", REPO / "work"))

# 단계별 입출력 폴더
RAW_ERA5 = WORK / "raw" / "era5"                 # 내려받은 ERA5 NetCDF
RAW_MODIS = WORK / "raw" / "modis"               # 내려받은 MODIS HDF
BIN_ERA5 = WORK / "bin" / "era5"                 # 유럽 영역으로 자른 ERA5 바이너리 (181x269)
REPROJ = WORK / "bin" / "reproj"                 # MODIS 격자로 재투영한 바이너리 (900x1340)
BIN_MODIS = WORK / "bin" / "modis"               # 품질 필터링한 MODIS 바이너리 (900x1340)
INDEX = WORK / "index"                           # HWD·HWI 등 지수
SUMMER = WORK / "summer_mean"                    # 연도별 여름철 평균
CSV = WORK / "csv"
FIG = WORK / "fig"

# 격자
NX, NY = 1340, 900                               # MODIS 0.05도 격자 (27~72N, 22W~45E)
ENX, ENY = 269, 181                              # ECMWF 0.25도 격자
def _years():
    """CAPSTONE_YEARS=2003-2021 처럼 지정할 수 있다."""
    s = os.environ.get("CAPSTONE_YEARS", "2003-2021")
    a, b = (s.split("-") + [s])[:2]
    return range(int(a), int(b) + 1)


YEARS = _years()
BASELINE = (2003, 2021)                          # 기준온도(90%) 산정 기간 (팀 자료가 2003년부터라 논문의 1981~2010이 아님. 원본 기간은 미확인)
SUMMER_MONTHS = (6, 7, 8)                        # 여름철 평균 (6~8월)
HW_MONTHS = (7, 8)                               # 폭염 지수 (7~8월, 논문 기준)
FILL = -999.0                                    # 결측값


def ensure(*dirs):
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)


def load_geo():
    """저장소에 포함된 격자·마스크를 읽는다."""
    import numpy as np
    f = lambda n, dt="f4", shp=(NY, NX): np.fromfile(GEO / n, dtype=dt).reshape(shp)
    return {
        "lat": f("MODIS_lat.bin"),
        "lon": f("MODIS_lon.bin"),
        "land": f("modis_land_sea_mask.bin", "i1") if (GEO / "modis_land_sea_mask.bin").exists() else None,  # int8 (1=육지)
        "country": f("Europe_pixel.bin"),       # 국가 번호 (Europe_countries.txt 순서), 바다 -999
        "indx": f("ECMWF_to_MODIS_indx.bin", "i2"),
        "indy": f("ECMWF_to_MODIS_indy.bin", "i2"),
    }
