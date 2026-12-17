# 🔗 코드 ↔ 결과 산출물 매칭

어떤 코드를 실행하면 어떤 결과(바이너리, CSV, 그림)가 나오는지 정리한 표이다.
코드의 입출력 파일명, 그림 제목, 열 구조를 근거로 매칭했다.

- ✅ 확정: 파일명·그림 제목이 코드와 일치
- 🔶 추정: 구조가 같아 변수만 바꿔 실행한 것으로 보임

## 1. 결과 그림

| 결과 | 코드 | 입력 | 근거 |
| --- | --- | --- | --- |
| 연도별 HWD·HWI 지도 | `03_Index_Modeling/HWD_HWI_calc_fig.py` | 일 최고기온 바이너리 | ✅ 그림 제목 `연도 HWD/HWI` |
| 기준온도별 지도 (`europe_30~34`) | 같은 코드에서 기준값(33)만 변경 | 동일 | 🔶 폴더명이 기준온도 |
| 연도별 HWD·HWI 국가별 기준온도 (`HWD/연도_HWD_recalc.bin`, `HWI/연도_HWI_recalc.bin`) | `03_Index_Modeling/HWI_HWD_recalc.py` | 재투영 최고기온 + `temp_percent_90_europe_reproj.bin`(국가별 90% 기준온도) + 유럽 국가 마스크 | ✅ 입력·출력 파일명 일치, 7~8월 기준 |
| 마스크 적용 HWD·HWI 지도 | `03_Index_Modeling/HWD_HWI_calc_fig_mask.py`, `HWD_HWI_calc_fig_mask_sy.py` | 일 최고기온 바이너리 | 🔶 33℃ 고정 코드에 마스크 추가한 변형 |
| NDVI-변수 상관 지도 | `04_Statistical_Analysis/correlation_map_fig.py` | `Europe_NDVI_corr.csv` | ✅ 제목 `NDVI-변수 Correlation coefficient in Europe` |
| NDVI↔변수 밀도 산점도 | `04_Statistical_Analysis/ndvi_drought_density.py` | `Europe_summer_mean_all_area.csv` | ✅ 구조 동일, 변수 교체는 🔶 |
| 국가별 산점도 | `04_Statistical_Analysis/ndvi_drought_max_temp_scatter.py` | 국가별 CSV | 🔶 |
| 국가별 정규화 시계열 비교 | `04_Statistical_Analysis/csv_to_time_CC.py`, `05_Visualization/all_ndvi_lst_maxtemp.py` | 국가별 `*_timeseries.csv` | ✅ 제목 `Time Series Comparison (국가)` |
| 변수 간 상관 히트맵 | `05_Visualization/heatmap_summer_mean_all_vals.py` | `..._recalc_heat.csv` | ✅ 제목 `Heatmap between variables` |
| 월별 변수 히트맵 | `05_Visualization/monthly_timeseries_heatmap.py` | 헝가리 월별 CSV | ✅ 저장명 `heatmap_all.png` |
| 연도별 최고기온·LST·강수 여름철 평균 지도·바이너리 (`연도_temp_summer_mean.bin`, `연도_LST_summer_mean.bin`, `연도_precipitation_summer_mean.bin`) | `03_Index_Modeling/max_temp_mean.py`, `LST_mean.py`, `precipitation_mean.py` | 재투영 최고기온·LST·강수 바이너리 | ✅ 저장 파일명 일치 |
| NDVI↔LST·최고기온 밀도 산점도 | `04_Statistical_Analysis/ndvi_lst_correlation_density.py`, `correlation_density_plot.py` | 통합 CSV | ✅ 파일명·구조 |
| 연도별 NDVI·EVI 여름철 평균 지도 | `03_Index_Modeling/NDVI_summer_mean.py` | QC 통과 NDVI·EVI | ✅ |
| 연도별 가뭄 코드 평균 지도 | `03_Index_Modeling/drought_code_mean.py` | Drought Code 바이너리 | ✅ |
| NDVI 월별 시계열 | `04_Statistical_Analysis/NDVI_monthly_meanval_timeseries*.py` | 헝가리 월별 CSV | ✅ |
| LST 시계열 | `05_Visualization/lst_time.py`, `lst_timeseries.py` | LST 바이너리 | ✅ |

## 2. CSV

| CSV | 코드 | 내용 | 근거 |
| --- | --- | --- | --- |
| `Hungary_*_timeseries.csv`, `Moscow_*_timeseries.csv` | `01_Preprocessing/binary_analysis/bin_ndvi_yearly.py` 계열 | 지역 연도별 평균 (`date`, `mean`) | 🔶 열 구조 동일 |
| `2003_2021_sicily_maxtemp.csv` | `05_Visualization/mean2.py` 방식 | 일별 지역 평균 (`파일명`, `평균값`) | 🔶 열 이름 동일 |
| `2003_2006_temp.csv` | `bin_ndvi_masked_mean.py` | 최고기온 시계열 | ✅ |
| `2003_2006_paris_drought.csv` | `bin_drought_mean_calc.py` | 가뭄 시계열 | ✅ |
| `2003_2006_provence_ndvi.csv` | `binary_analysis/study3_sy_ndvi.py` | NDVI 시계열 | ✅ |
| `2003_2006_provence_maxtemp.csv` | `binary_analysis/study3_sy_v2_temp.py` | 최고기온 시계열 | ✅ |
| `2003_2006_provence_drought.csv` | `03_Index_Modeling/drought.py` | 가뭄 시계열 | ✅ |
| `2003_2006_provence_precipitation.csv` | `03_Index_Modeling/precipitation.py` | 강수 시계열 | ✅ |
| `2019_2021_lst.csv` | `05_Visualization/lst_time.py` | LST 시계열 | ✅ |
| `ndvi_maxmin.csv`, `ndvi_average.csv` | `maxmin.py`(`maxmin2.py`), `mean2.py` | 파일별 최대·최소·평균 | ✅ |
| `Europe_summer_mean_all_area_recalc_heat.csv` | `make_df_all_mean_variables.py` | 8개 변수 통합 | ✅ |
| `Europe_NDVI_corr.csv` | `04_Statistical_Analysis/mean_values_normalization_all_europe.py` | 국가별 정규화·상관값 | ✅ |

## 3. 바이너리 (.bin)

| 결과 | 코드 |
| --- | --- |
| `*_Drought_Code.bin`, `*_Max_temperature.bin`, `*_ndvi.bin` | `capstone_ERA5_Drought_cut_tobin.py`, `capstone_ERA5_maxtemp_cut_tobin.py`, `capstone_MOD13_ndvi_cut_tobin.py` |
| `*_reproj.bin`, `*_reproj_v2.bin` | `ECMWF_reprojection.py`, `ECMWF_reprojection_v2.py` |
| 강수 바이너리 | `ERA5_precipitation_nc_extract.py` |
| `*_LST_qc.bin`, `*_ndvi_qc_bin`, `*_evi_qc_bin` | `LST_QC_check.py`, `NDVI_EVI_quality_check.py` |
| `연도_HWD.bin`, `연도_HWI.bin` | `HWD_HWI_calc_fig.py` |
| `연도_NDVI_summer_mean.bin`, `연도_EVI_summer_mean.bin` | `NDVI_summer_mean.py` |
| `연도_drought_summer_mean.bin` | `drought_code_mean.py` |
| SPI 바이너리 | `spi.py` |
| `combined_mask.bin` | `mean_mask.py` |

## 4. 실행 순서

1. 원자료 → 크롭·재투영: `capstone_*_cut_tobin.py`, `ECMWF_reprojection*.py`
2. 품질 검사: `LST_QC_check.py`, `NDVI_EVI_quality_check.py`
3. 지수·여름철 평균: `HWD_HWI_calc_fig.py`, `NDVI_summer_mean.py`, `drought_code_mean.py`
4. 통합 CSV: `make_df_all_mean_variables.py`
5. 정규화·상관: `mean_values_normalization_all_europe.py`
6. 그림: `correlation_map_fig.py`, `ndvi_drought_density.py`, `heatmap_summer_mean_all_vals.py`

## 5. 확인이 필요한 것

- 통합 CSV가 `..._recalc_heat.csv`로 저장되지만, 일부 분석 코드는 `Europe_summer_mean_all_area.csv`를 읽는다. 최종 버전 확인이 필요하다.
- 국가별 기준 온도 HWD·HWI는 `HWI_HWD_recalc.py`로 산출한다. 이 코드는 `temp_percent_90_europe_reproj.bin`을 읽지만, 이 기준 온도 파일을 만드는 코드는 저장소에 없다.
- 위경도 격자(`MODIS_lat/lon.bin`), 유럽 국가 마스크(`Europe_pixel.bin`), 육지 마스크(`combined_mask.bin`), 재투영 인덱스(`ECMWF_to_MODIS_indx/indy.bin`)는 여러 코드가 읽지만 생성 코드는 저장소에 없다.
