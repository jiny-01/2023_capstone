# 위성 자료 기반 유럽 식생 취약지역 모니터링

> 2023 캡스톤디자인 (부경대학교 공간정보시스템공학전공)
> MODIS 위성 · ERA5/ECMWF 기상 자료로 유럽의 폭염·가뭄이 식생에 미치는 영향을 정량 분석한 프로젝트

<br>

## 1. 프로젝트 한눈에 보기

| 구분 | 내용 |
| --- | --- |
| 주제 | 폭염·가뭄에 취약한 유럽 식생 지역 탐지 |
| 연구 지역 | 유럽 전역 (위도 27~72°N, 경도 22°W~45°E) |
| 분석 기간 | 2003 ~ 2021 (19개년), 여름철(6~8월) 기준 |
| 분석 격자 | 1340 × 900 화소 (MODIS 격자 기준) |
| 핵심 질문 | 폭염과 가뭄이 심했던 해에 식생(NDVI)은 어디에서 얼마나 줄어드는가 |
| 사용 언어 | Python |

<br>

## 2. 연구 배경

- 2003년 유럽 폭염은 7만여 명의 사망자를 낸 것으로 기록되었고, 이후에도 2007년, 2022년 등 폭염이 반복되고 있다.
- 폭염과 가뭄은 식생의 생장을 저해하지만, 그 영향은 지역마다 다르게 나타난다.
- 위성 관측(NDVI·EVI·LST)과 기상 재분석 자료(기온·강수·가뭄 코드)를 같은 격자에서 결합하면 식생이 특히 취약한 지역을 공간적으로 구분할 수 있다.

<br>

## 3. 분석 흐름

```mermaid
flowchart LR
    A[원자료<br>MODIS HDF · ERA5/ECMWF NetCDF] --> B[01 전처리<br>유럽 영역 추출 · 격자 재투영]
    B --> C[02 품질 관리<br>구름·그림자 화소 제거]
    C --> D[03 지수 산출<br>HWD · HWI · 가뭄 · 강수 · NDVI/EVI]
    D --> E[04 통계 분석<br>상관계수 · 시계열 · 밀도]
    E --> F[05 시각화<br>상관 지도 · 그래프]
```

| 단계 | 폴더 | 하는 일 |
| --- | --- | --- |
| 1 | `01_Preprocessing` | ECMWF/ERA5 자료를 MODIS 격자에 맞게 재투영하고, 유럽 영역만 잘라 바이너리로 변환 |
| 2 | `02_Quality_Control` | MODIS 품질 플래그(QA 비트)로 구름·그림자 등 불량 화소를 제거 |
| 3 | `03_Index_Modeling` | 폭염일수·폭염강도, 가뭄 코드, 강수, SPI, WBI, 여름철 NDVI/EVI 평균을 계산 |
| 4 | `04_Statistical_Analysis` | NDVI와 기후 변수 간 상관계수, 시계열, NDVI-가뭄-기온 밀도 분석 |
| 5 | `05_Visualization` | 상관 지도, 히트맵, 시계열 그래프 등 결과 시각화 |
| - | `make_df_all_mean_variables.py` | 연도별 여름철 평균 8개 변수를 화소 단위로 합쳐 통합 분석용 CSV 생성 |

<br>

## 4. 사용 데이터와 산출 지표

### 입력 자료

| 자료 | 변수 | 용도 |
| --- | --- | --- |
| MODIS | NDVI, EVI | 식생 상태 |
| MODIS | LST (지표면 온도) | 지표 열 환경 |
| ERA5 | 일 최고기온, 강수량 | 폭염·강수 |
| ECMWF FWI | Drought Code | 가뭄 정도 |

### 산출 지표

| 지표 | 정의 |
| --- | --- |
| HWD (폭염일수) | 여름철(6~8월) 중 일 최고기온이 33℃ 이상인 날의 비율 |
| HWI (폭염강도) | 폭염일의 (기온 − 33℃) 평균, 즉 기준 초과 정도 |
| 가뭄 코드 평균 | 여름철 Drought Code의 연별 평균 |
| NDVI/EVI 여름철 평균 | QC를 통과한 화소만으로 계산한 연별 평균 |

<br>

## 5. 주요 결과

- 지표면 온도(LST)와 NDVI 사이에 뚜렷한 음의 상관관계가 확인되었다. (유럽 전체 약 −0.66)
- 동유럽 지역에서 식생의 기온 민감도가 특히 높았다. (루마니아 약 −0.93)
- 결과물: 국가별 NDVI 상관계수 지도, NDVI-가뭄-최고기온 밀도·산점도, 연·월별 NDVI/LST 시계열 그래프

> 수치는 프로젝트 정리 자료 기준이며, 최종 보고서와 대조가 필요하다.

<br>

## 6. 폴더 구조

```
2023_capstone
├── 01_Preprocessing          # 재투영, 영역 추출, 바이너리 변환
│   ├── modis/                #   MODIS HDF 추출 · NDVI 계산 · 육지/바다 마스크
│   ├── binary_analysis/      #   바이너리 자료의 평균 계산
│   └── data_preprocessing/   #   지역별 시계열 추출 모듈
├── 02_Quality_Control        # LST, NDVI/EVI 품질 검사
├── 03_Index_Modeling         # 폭염·가뭄·강수 지수 산출
├── 04_Statistical_Analysis   # 상관·시계열·밀도 분석
├── 05_Visualization          # 지도·그래프
└── make_df_all_mean_variables.py   # 통합 데이터셋 생성
```

<br>

## 7. 기술 스택

| 분류 | 사용 기술 |
| --- | --- |
| 분석 | Python, NumPy, pandas, SciPy, scikit-learn, statsmodels |
| 자료 읽기 | pyhdf (HDF4), netCDF4, xarray |
| 시각화 | Matplotlib, Basemap, Cartopy, seaborn |
| 영상 처리 | OpenCV |

<br>

## 8. 실행 시 참고

- 원본·중간 데이터는 저장소에 포함하지 않았다. 육지/바다 마스크(`modis_land_sea_mask.bin`)만 포함되어 있다.
- 대부분의 스크립트에 작업 당시의 로컬 경로(`D:/capstone/...`, `C:/temp/...`)가 그대로 있어, 실행 전에 경로를 수정해야 한다.
- 자료는 `float32` 바이너리를 `np.fromfile`로 읽어 `(900, 1340)` 격자로 변환하는 방식을 기본으로 한다.
- 일부 보조 자료는 저장소에 없다. 재투영 인덱스(`ECMWF_to_MODIS_indx/indy.bin`), 위경도 격자(`MODIS_lat/lon.bin`), 유럽 국가 마스크(`Europe_pixel.bin`)가 이에 해당한다.
- `01_Preprocessing/data_preprocessing/main.py`는 `ndvi_timeseries_extractor`를 import하지만, 저장소에는 같은 기능의 `ndvi_module.py`만 있다.
