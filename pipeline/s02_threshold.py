"""[복원] 폭염 기준온도 = 기준기간 일 최고기온의 90% 백분위수 (ERA5 격자 칸별).

원본 생성 코드(temp_percent_90_europe_reproj.bin)는 전달되지 않았다. 원본 파일을 분석해 구조를 맞춰 복원했다.
 - 원본 파일의 구조(톡클라우드의 원본으로 확인): ERA5 0.25도 격자 48,689칸(181x269) 전체에 칸마다 값이 하나씩 있고,
   MODIS 격자로 최근접 재투영한 것이다. 칸 값에서 복원하면 원본과 100% 일치한다. 국가마다 하나의 값이 아니다.
   값은 연속값(양자화 없음)이므로 선형 보간 백분위수(numpy 기본)를 쓴다.
 - 원본에서 확인하지 못한 것: 기준 기간과 월. 팀 자료가 2003년부터라 1981~2010은 아니다.
   기본값은 연구기간(config.BASELINE = 2003~2021)과 폭염 월(config.HW_MONTHS = 7~8월)이며, 인자로 바꿀 수 있다.
 - 입력 : BIN_ERA5/t2m_max_{YYYYMMDD}.bin (K, 181x269)
 - 출력 : INDEX/temp_percent_90_europe_reproj.bin (K, 900x1340)

사용: python -m pipeline.s02_threshold [--baseline 2003 2021] [--months 7 8] [--compare 원본.bin]
"""
import argparse
import numpy as np
from . import config as C
from .common import daily_files


def cell_threshold(stack, q=90.0):
    """stack: (일, 181, 269) K -> (181, 269). 결측(NaN)은 무시한다. 메모리를 아끼려고 행 단위로 계산한다."""
    out = np.empty(stack.shape[1:], dtype="f4")
    for j in range(stack.shape[1]):
        out[j] = np.nanpercentile(stack[:, j, :], q, axis=0)
    return out


def compare(new, orig_path):
    """새로 만든 기준온도를 원본(MODIS 격자 float32)과 비교해 요약을 출력한다."""
    a = np.fromfile(orig_path, "f4").reshape(C.NY, C.NX)
    d = new - a
    print("원본과의 차이(K): 평균 %.3f, 절대평균 %.3f, 최대 %.3f, 상관 %.4f" % (
        d.mean(), np.abs(d).mean(), np.abs(d).max(), np.corrcoef(new.ravel(), a.ravel())[0, 1]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", nargs=2, type=int, default=list(C.BASELINE))
    ap.add_argument("--months", nargs="+", type=int, default=list(C.HW_MONTHS))
    ap.add_argument("--compare")
    a = ap.parse_args()
    files = []
    for y in range(a.baseline[0], a.baseline[1] + 1):
        files += daily_files(C.BIN_ERA5, "t2m_max", y, a.months)
    if not files:
        raise SystemExit("기준기간의 ERA5 최고기온 파일(BIN_ERA5/t2m_max_*.bin)이 없다. s03을 먼저 실행하라.")
    stack = np.stack([np.fromfile(f, "f4").reshape(C.ENY, C.ENX) for f in files])
    cells = cell_threshold(stack)
    g = C.load_geo()
    out = cells[g["indy"], g["indx"]].astype("f4")
    C.ensure(C.INDEX)
    out.tofile(C.INDEX / "temp_percent_90_europe_reproj.bin")
    print("기준온도 저장: %d일 사용 (%d~%d년, %s월)" % (len(files), a.baseline[0], a.baseline[1], a.months))
    if a.compare:
        compare(out, a.compare)


if __name__ == "__main__":
    main()
