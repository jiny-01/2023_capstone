"""전체 파이프라인 실행 (원자료가 준비된 뒤).

  s00 내려받기 (계정 필요, 선택)  ->  s03 ERA5 변환  ->  s04 재투영  ->  s05 MODIS 품질처리
  -> s02 국가별 기준온도  ->  s06 HWD·HWI  ->  s07 여름철 평균  ->  s08 통합 CSV  ->  s09 분석·그림

사용: python -m pipeline.run_all [--skip-raw]    # --skip-raw: s03, s05(원자료 변환)를 건너뜀
"""
import argparse
import importlib

STEPS_RAW = ["s03_era5_to_bin", "s05_modis_qc"]
STEPS = ["s04_reproject", "s02_country_threshold", "s06_hwd_hwi", "s07_summer_mean", "s08_build_dataset", "s09_analysis"]


def run(skip_raw=False, baseline=None):
    import sys
    for s in ([] if skip_raw else STEPS_RAW) + STEPS:
        print(f"\n=== {s} ===")
        if s == "s02_country_threshold" and baseline:
            sys.argv = ["x", "--baseline", str(baseline[0]), str(baseline[1])]
        else:
            sys.argv = ["x"]
        importlib.import_module(f"pipeline.{s}").main()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-raw", action="store_true")
    ap.add_argument("--baseline", nargs=2, type=int)
    a = ap.parse_args()
    run(a.skip_raw, a.baseline)
