# 2023_capstone

위성·기상 빅데이터를 활용한 **유럽 식생 취약지역 모니터링 및 데이터 전처리** (2023 캡스톤 디자인)

## 프로젝트 소개

- 폭염·가뭄 등 기후 스트레스가 유럽 식생(NDVI/EVI)에 미치는 영향을 위성·재분석 자료로 분석하는 프로젝트예요.
- MODIS 위성 자료와 ECMWF/ERA5 기상 자료를 같은 격자(1340 × 900)로 맞춘 뒤, 폭염·가뭄 지수를 계산하고 식생 변화와의 관계를 통계적으로 분석해요.
- 이 저장소는 그 과정에서 작성한 Python 분석 코드를 단계별 폴더로 정리한 것이에요.

## 사용 데이터

| 구분 | 변수 | 비고 |
| --- | --- | --- |
| MODIS | NDVI, EVI, LST(지표면 온도) | HDF 원본, QC 후 바이너리 변환 |
| ERA5 | 최고기온, 강수량 | NetCDF → 바이너리 |
| ECMWF FWI | 가뭄 코드(Drought Code) | NetCDF, 유럽 영역 크롭 |
| 파생 지수 | HWD(폭염일수), HWI(폭염지수), SPI, WBI | `03_Index_Modeling`에서 계산 |

## 분석 흐름

```
01_Preprocessing  →  02_Quality_Control  →  03_Index_Modeling  →  04_Statistical_Analysis  →  05_Visualization
 (자료 가공·재투영)     (품질 검사·마스킹)       (지수 산출)             (상관·시계열 분석)            (지도·그래프)
```

## 폴더 구성

- `01_Preprocessing/` 전처리
  - ECMWF/ERA5 자료를 MODIS 격자로 재투영(`ECMWF_reprojection*.py`)
  - NetCDF 유럽 영역 크롭, 바이너리 변환(`netcdf_crop.py`, `capstone_*_cut_tobin.py`)
  - `modis/`: MODIS 자료 추출·NDVI 계산·일괄 처리, 육지/바다 마스크
  - `binary_analysis/`: 바이너리 자료의 연·월 평균 계산
  - `data_preprocessing/`: 지역별 시계열 추출 모듈(`regions.py`, `geo_utils.py` 등)
- `02_Quality_Control/` 품질 관리
  - LST, NDVI/EVI의 품질 플래그(QC)를 확인하고 불량 화소를 제거
- `03_Index_Modeling/` 지수 모델링
  - 폭염일수(HWD)·폭염지수(HWI), 가뭄 코드 평균, 강수 기반 SPI, WBI, 여름철 NDVI 평균 산출
- `04_Statistical_Analysis/` 통계 분석
  - NDVI 월별 시계열, 상관계수(CC)·RMSE, NDVI-가뭄-최고기온 밀도·산점도, 상관 지도
- `05_Visualization/` 시각화
  - LST·NDVI·최고기온 시계열, 히트맵, 지도 시각화
- `make_df_all_mean_variables.py`
  - 연도별 여름철 평균 자료(기온·가뭄·강수·NDVI·EVI·HWI·HWD·LST)를 화소 단위로 합쳐 **통합 분석용 CSV 데이터셋**을 생성

## 기술 스택

- Python, NumPy, pandas, SciPy, scikit-learn, statsmodels
- pyhdf, netCDF4, xarray (자료 읽기)
- Matplotlib, Basemap, Cartopy, seaborn (시각화)

## 실행 시 참고

- 원본·중간 데이터는 용량 문제로 저장소에 포함하지 않았어요. (`modis_land_sea_mask.bin`만 포함)
- 대부분의 스크립트에 작업 당시의 로컬 경로(`D:/capstone/...`, `C:/temp/...` 등)가 그대로 들어 있어, 실행하려면 경로를 환경에 맞게 바꿔야 해요.
- 자료는 `float32` 바이너리(`.bin`)를 `np.fromfile`로 읽고 `(900, 1340)` 격자로 reshape하는 방식이 기본이에요.
- `01_Preprocessing/data_preprocessing/main.py`는 `ndvi_timeseries_extractor` 모듈을 import하지만, 저장소에는 같은 기능의 `ndvi_module.py`만 있어요. 실행 전 모듈 이름을 확인해 주세요.
