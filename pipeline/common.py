"""여러 단계에서 공유하는 입출력 도구."""
import re
from datetime import datetime, timedelta
import numpy as np
from . import config as C


def read_grid(path, shape=(C.NY, C.NX)):
    return np.fromfile(path, dtype="f4").reshape(shape)


def date_of(path, pattern=r"(\d{8})"):
    """파일명에서 YYYYMMDD를 읽는다."""
    m = re.search(pattern, str(path).split("/")[-1].split("\\")[-1])
    return datetime.strptime(m.group(1), "%Y%m%d")


def doy_date(path):
    """파일명의 YYYYDDD(연·연중일)를 날짜로 바꾼다."""
    m = re.search(r"_(\d{4})(\d{3})", str(path).split("/")[-1].split("\\")[-1])
    return datetime(int(m.group(1)), 1, 1) + timedelta(days=int(m.group(2)) - 1)


def daily_files(folder, var, year, months):
    """folder 안의 {var}_{YYYYMMDD}.bin 중 해당 연도·월의 파일 목록."""
    out = []
    for f in sorted(folder.glob(f"{var}_{year}*.bin")):
        if date_of(f).month in months:
            out.append(f)
    return out


def country_names():
    """Europe_countries.txt 순서가 Europe_pixel.bin의 국가 번호(1부터)와 같다."""
    with open(C.GEO / "Europe_countries.txt", encoding="utf-8") as f:
        return [l.strip() for l in f if l.strip()]
