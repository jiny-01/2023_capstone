"""MODIS HDF -> 품질 필터링한 NDVI·EVI·LST 바이너리 (900x1340).

원본: 02_Quality_Control/NDVI_EVI_quality_check.py, LST_QC_check.py
 - NDVI/EVI : MOD13C1 (CMG 0.05도, 16일 합성)   -> ndvi_{YYYYDDD}.bin, evi_{YYYYDDD}.bin
 - LST      : MOD11C2 (CMG 0.05도, 8일 합성, 낮) -> lst_{YYYYDDD}.bin (K)
품질 판정 함수(qc_*)는 HDF 없이도 시험할 수 있게 분리했다. HDF 읽기는 pyhdf가 필요하다.

사용: python -m pipeline.s05_modis_qc
"""
import re
import numpy as np
from . import config as C


def crop_window():
    """MODIS 전지구 0.05도 격자(3600x7200)에서 유럽 영역의 시작 행·열."""
    g = C.load_geo()
    lat_g = 89.975 - 0.05 * np.arange(3600)
    lon_g = -179.975 + 0.05 * np.arange(7200)
    r0 = int(np.abs(lat_g - g["lat"][0, 0]).argmin())
    c0 = int(np.abs(lon_g - g["lon"][0, 0]).argmin())
    return r0, c0


def _bits(q, n):
    q = q.astype(np.int64)
    return [(q >> k) & 1 for k in range(n)]


def qc_vi(quality, reliability):
    """NDVI/EVI 사용 가능 화소(True). 구름·혼합구름·육지 아님·낮은 품질을 제외한다."""
    b = _bits(quality, 16)
    vi_quality = b[0] + b[1] * 2
    vi_useful = b[2] + b[3] * 2 + b[4] * 4 + b[5] * 8
    cloud, mix_cloud = b[8], b[10]
    land = b[11] + b[12] * 2 + b[13] * 4
    bad = (vi_quality > 2) | (vi_useful > 4) | (cloud == 1) | (mix_cloud == 1) | (land != 1) | (reliability != 0)
    return ~bad


def qc_lst(qc_day):
    """LST 사용 가능 화소(True). QA 플래그와 품질 플래그가 2 이상이면 제외한다."""
    b = _bits(qc_day, 8)
    qa_flag = b[0] + b[1] * 2
    quality_flag = b[2] + b[3] * 2
    return ~((qa_flag >= 2) | (quality_flag >= 2))


def _doy(name):
    m = re.search(r"\.A(\d{7})\.", name)
    return m.group(1)


def main():
    from pyhdf.SD import SD
    r0, c0 = crop_window()
    sl = (slice(r0, r0 + C.NY), slice(c0, c0 + C.NX))
    C.ensure(C.BIN_MODIS)
    for f in sorted(C.RAW_MODIS.glob("MOD13C1*.hdf")):
        h = SD(str(f))
        sd = lambda n: h.select(n).get()[sl]
        ok = qc_vi(sd("CMG 0.05 Deg 16 days VI Quality"), sd("CMG 0.05 Deg 16 days pixel reliability"))
        for key, band in (("ndvi", "CMG 0.05 Deg 16 days NDVI"), ("evi", "CMG 0.05 Deg 16 days EVI")):
            v = np.where(ok, sd(band) / 10000.0, np.nan).astype("f4")
            v.tofile(C.BIN_MODIS / f"{key}_{_doy(f.name)}.bin")
    for f in sorted(C.RAW_MODIS.glob("MOD11C2*.hdf")):
        h = SD(str(f))
        sd = lambda n: h.select(n).get()[sl]
        ok = qc_lst(sd("QC_Day"))
        v = np.where(ok, sd("LST_Day_CMG") * 0.02, np.nan).astype("f4")
        v.tofile(C.BIN_MODIS / f"lst_{_doy(f.name)}.bin")


if __name__ == "__main__":
    main()
