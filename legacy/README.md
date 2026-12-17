# legacy: 원본 스크립트

팀원들이 작업 당시 쓰던 원본 코드이다. **실행에는 `pipeline/`과 `analysis/`를 사용한다.** 여기 코드는 `D:/capstone/...` 같은 로컬 경로가 남아 있어 그대로는 실행되지 않는다.

- 단계 폴더(`1_전처리` ~ `5_시각화`)에는 같은 일을 하는 코드 묶음마다 **대표 1개**만 남겼다.
- `_변형본/`에는 같은 틀에서 변수·경로·지역만 바꿔 복사한 코드와 진행 중이던 버전을 모았다. 완성본으로 합쳐졌으므로 기록용이다.
- `_탐색용/`에는 프로젝트 본류가 아닌 실습·탐색 코드를 모았다.
- 완전히 같은 파일(`..._all_(1).py`)과 내용이 빈 파일(`geo_utils.py`, `regions.py`)은 삭제했다. 이전 내용은 git 기록에 남아 있다.

## 완성본으로 합쳐진 코드

| 완성본 | 합쳐진 원본 (`_변형본` 또는 단계 폴더) |
| --- | --- |
| `pipeline/s03_era5_to_bin.py` | `capstone_ERA5_*_cut_tobin.py`, `netcdf_crop.py`, `ERA5_precipitation_nc_extract.py` |
| `pipeline/s04_reproject.py` | `ECMWF_reprojection.py`, `ECMWF_reprojection_v2.py` |
| `pipeline/s05_modis_qc.py` | `LST_QC_check.py`, `NDVI_EVI_quality_check.py`, `modis*.py`, `capstone_MOD13_ndvi_cut_tobin.py`, `ndvi22.py` |
| `pipeline/s06_hwd_hwi.py` | `HWI_HWD_recalc.py`, `HWD_HWI_calc_fig*.py`, `HWD.py`, `hwi2.py` (`--fixed-celsius 33`이 고정 기준온도 버전) |
| `pipeline/s07_summer_mean.py` | `NDVI_summer_mean.py`, `max_temp_mean.py`, `LST_mean.py`, `precipitation_mean.py`, `drought_code_mean.py` |
| `pipeline/s08_build_dataset.py` | `make_df_all_mean_variables.py` |
| `pipeline/s09_analysis.py` | `mean_values_normalization_all_europe.py`, `correlation_map_fig.py`, `heatmap_summer_mean_all_vals.py` |
| `analysis/region_timeseries.py` | `bin_*`, `study3_*`, `drought.py`, `precipitation.py` (지역 평균 시계열을 변수만 바꿔 복사한 코드들) |
| `analysis/timeseries_plot.py` | `csv_to_time*.py`, `3time.py`, `all_ndvi_lst_maxtemp.py`, `NDVI_monthly_meanval_timeseries*.py`, `monthly_timeseries_heatmap.py`, `lst_time.py`, `lst_timeseries.py`, `time.py`, `timeseries.py`, `year time.py` |
| `analysis/density_scatter.py` | `ndvi_drought_density.py`, `ndvi_lst_correlation_density.py`, `correlation_density_plot.py`, `ndvi_drought_max_temp_scatter.py` |
| `analysis/file_stats.py` | `maxmin.py`, `maxmin2.py`, `mean2.py` |

## 원본에서 찾아 고친 문제

- `csv_to_time_CC.py`: 최고기온을 가뭄 파일에서 읽는다 (모스크바 그림의 최고기온 선이 가뭄값이었을 수 있다).
- `monthly_timeseries_heatmap.py`, `NDVI_monthly_meanval_timeseries_all.py`: 최고기온과 가뭄 자료의 변수 이름·그림 라벨이 서로 바뀌어 있다.
- `ndvi_drought_max_temp_scatter.py`, `ndvi_drought_density.py`: 단위가 다른 변수 사이의 RMSE·bias를 계산한다 (의미 없음). 서로 다른 표의 행을 위치로 맞춰 날짜가 어긋날 수 있다.
- `maxmin2.py`: 값이 모두 결측인 파일에서 오류가 난다.
- `main.py`: 저장소에 없는 모듈을 import하고, 필요한 `regions.py`가 빈 파일이었다.
