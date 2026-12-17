"""[시험용] 실제 원자료 없이 파이프라인 전체를 시험하기 위한 합성 자료 생성.

실제 자료와 같은 형식·이름으로 소량(연도 3개, 연도당 7일 + 합성영상)만 만든다.
국가별 기온·NDVI는 NDVI가 기온과 음의 상관이 되도록 설계했다(검증용). 과학적 결과가 아니다.
출력: WORK/bin/era5 (ERA5 바이너리), WORK/bin/modis (품질 처리 완료 MODIS 바이너리)
사용: CAPSTONE_YEARS=2003-2005 python -m pipeline.make_synthetic_data
"""
import numpy as np
from datetime import date
from . import config as C

DAYS = [(6, 15), (7, 1), (7, 10), (7, 20), (8, 1), (8, 10), (8, 20)]


def main():
    rng = np.random.default_rng(0)
    g = C.load_geo()
    lat_e = 72 - 0.25 * np.arange(C.ENY)[:, None] * np.ones((1, C.ENX))
    n_c = int(g["country"].max())
    C.ensure(C.BIN_ERA5, C.BIN_MODIS)
    # 연도별 더위 정도(공통) + 국가별 민감도
    yrs = list(C.YEARS)
    anomaly = {y: rng.normal(0, 1.5) for y in yrs}
    for y in yrs:
        for m, d in DAYS:
            ds = f"{y}{m:02d}{d:02d}"
            t = 288 + (50 - lat_e) * 0.35 + anomaly[y] + rng.normal(0, 2.0, lat_e.shape)
            t.astype("f4").tofile(C.BIN_ERA5 / f"t2m_max_{ds}.bin")
            (60 + 20 * anomaly[y] + rng.normal(0, 5, lat_e.shape)).clip(0).astype("f4").tofile(C.BIN_ERA5 / f"drought_{ds}.bin")
            (rng.gamma(1.0, 2.0, lat_e.shape) * max(0.2, 1 - 0.1 * anomaly[y])).astype("f4").tofile(C.BIN_ERA5 / f"precip_{ds}.bin")
        for m, d in [(6, 25), (7, 11), (7, 27), (8, 12), (8, 28)]:
            doy = (date(y, m, d) - date(y, 1, 1)).days + 1
            ndvi = (0.7 - 0.06 * anomaly[y] + rng.normal(0, 0.03, (C.NY, C.NX))).astype("f4")
            ndvi[rng.random((C.NY, C.NX)) < 0.1] = np.nan  # 품질 불량 화소
            ndvi.tofile(C.BIN_MODIS / f"ndvi_{y}{doy:03d}.bin")
            (ndvi * 0.9).astype("f4").tofile(C.BIN_MODIS / f"evi_{y}{doy:03d}.bin")
            (295 + 2.0 * anomaly[y] + rng.normal(0, 1, (C.NY, C.NX))).astype("f4").tofile(C.BIN_MODIS / f"lst_{y}{doy:03d}.bin")
    print("합성 자료 생성:", len(yrs), "개 연도")


if __name__ == "__main__":
    main()
