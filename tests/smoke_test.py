"""합성 자료로 pipeline 전체(s04~s09)를 시험한다. 실제 원자료는 필요 없다.

사용 (저장소 루트에서):  python tests/smoke_test.py
시험이 만드는 파일은 임시 폴더에만 쓰고 끝나면 지운다. 약 1GB를 잠시 쓴다.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    tmp = tempfile.mkdtemp(prefix="capstone_smoke_")
    env = dict(os.environ, CAPSTONE_DATA=tmp, CAPSTONE_YEARS="2003-2005", PYTHONIOENCODING="utf-8")
    try:
        for cmd in (["-m", "pipeline.s01_make_reproj_index"],
                    ["-m", "pipeline.make_synthetic_data"],
                    ["-c", "from pipeline import run_all; run_all.run(skip_raw=True, baseline=(2003, 2005))"]):
            subprocess.run([sys.executable, *cmd], cwd=ROOT, env=env, check=True)
        out = Path(tmp)
        need = ["csv/Europe_NDVI_corr.csv", "csv/Europe_summer_mean_all_area.csv", "fig/heatmap_variables.png"]
        missing = [n for n in need if not (out / n).exists()]
        assert not missing, f"결과 없음: {missing}"
        import pandas as pd
        corr = pd.read_csv(out / "csv/Europe_NDVI_corr.csv")
        assert (corr["NDVI_max_temp"].dropna() < 0).mean() > 0.8, "합성 자료는 NDVI-기온이 음의 상관이어야 한다"
        print("\n시험 통과: 결과 파일 생성, 상관 방향 정상")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
