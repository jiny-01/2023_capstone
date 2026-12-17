"""폴더 안 바이너리 파일마다 최대·최소·평균을 CSV로 저장한다 (결측 제외).

대체하는 원본: maxmin.py, maxmin2.py, mean2.py
고친 문제: maxmin2.py 는 전부 결측인 파일에서 오류가 났다 (maxmin.py 의 빈 배열 검사 포함)

사용: python -m analysis.file_stats --dir <폴더> --out <파일.csv> [--shape 900 1340]
"""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pattern", default="*.bin")
    a = ap.parse_args()
    rows = []
    for f in sorted(Path(a.dir).glob(a.pattern)):
        v = np.fromfile(f, dtype="f4")
        v = v[np.isfinite(v)]
        if v.size:
            rows.append((f.name, float(v.max()), float(v.min()), float(v.mean())))
    pd.DataFrame(rows, columns=["file_name", "max", "min", "mean"]).to_csv(a.out, index=False)
    print(f"저장: {a.out} ({len(rows)}개 파일)")


if __name__ == "__main__":
    main()
