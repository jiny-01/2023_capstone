"""ERA5 격자(181x269) -> MODIS 격자(900x1340) 재투영 (최근접, 인덱스 data/geo/ECMWF_to_MODIS_ind*.bin).

원본: 01_Preprocessing/ECMWF_reprojection_v2.py (이중 반복문을 배열 인덱싱으로 교체)
사용: python -m pipeline.s04_reproject
"""
import numpy as np
from . import config as C


def reproject(data, indx, indy):
    return data[indy, indx]


def main():
    g = C.load_geo()
    C.ensure(C.REPROJ)
    for f in sorted(C.BIN_ERA5.glob("*.bin")):
        out = C.REPROJ / f.name
        if out.exists():
            continue
        d = np.fromfile(f, "f4").reshape(C.ENY, C.ENX)
        reproject(d, g["indx"], g["indy"]).astype("f4").tofile(out)
    print("재투영 완료:", len(list(C.REPROJ.glob("*.bin"))), "개")


if __name__ == "__main__":
    main()
