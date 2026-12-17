"""[복원] ECMWF(0.25도) 격자 -> MODIS(0.05도) 격자 재투영 인덱스 생성.

원본 생성 코드는 전달되지 않았다. 논문 방법(대원거리 GCD 기준 최근접 격자)으로 복원하고,
저장소의 data/geo/ECMWF_to_MODIS_ind{x,y}.bin 과 비교해 검증한다.

사용: python -m pipeline.s01_make_reproj_index [--out 경로]
"""
import argparse
import numpy as np
from . import config as C


def build_index():
    mlat = np.fromfile(C.GEO / "MODIS_lat.bin", "f4").reshape(C.NY, C.NX)
    mlon = np.fromfile(C.GEO / "MODIS_lon.bin", "f4").reshape(C.NY, C.NX)
    elat = np.fromfile(C.GEO / "ECMWF_lat.bin", "f4").reshape(C.ENY, C.ENX)
    elon = np.fromfile(C.GEO / "ECMWF_lon.bin", "f4").reshape(C.ENY, C.ENX)
    # 격자가 정규(위도 행 고정, 경도 열 고정)이므로 1차원 축에서 대원거리가 최소인 격자를 찾는다.
    lat1, lon1 = elat[:, 0], elon[0, :]
    # 각 축에서 최근접을 찾는 것은 정규 격자에서 GCD 최근접과 동일하다.
    iy = np.abs(mlat[:, :, None] - lat1[None, None, :]).argmin(axis=2)
    ix = np.abs(mlon[:, :, None] - lon1[None, None, :]).argmin(axis=2)
    return ix.astype("i2"), iy.astype("i2")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None, help="지정하면 결과를 이 폴더에 저장")
    a = ap.parse_args()
    ix, iy = build_index()
    refx = np.fromfile(C.GEO / "ECMWF_to_MODIS_indx.bin", "i2").reshape(C.NY, C.NX)
    refy = np.fromfile(C.GEO / "ECMWF_to_MODIS_indy.bin", "i2").reshape(C.NY, C.NX)
    print(f"저장소 인덱스와 일치율: x {np.mean(ix == refx):.4%}, y {np.mean(iy == refy):.4%}")
    if a.out:
        C.ensure(a.out)
        ix.tofile(f"{a.out}/ECMWF_to_MODIS_indx.bin")
        iy.tofile(f"{a.out}/ECMWF_to_MODIS_indy.bin")


if __name__ == "__main__":
    main()
