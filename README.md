<div align="center">

# 🛰️ 위성 자료 기반 유럽 식생 취약지역 모니터링

**폭염·가뭄이 유럽의 식생을 어디에서, 얼마나 약하게 만드는가**

MODIS 위성 자료와 ERA5/ECMWF 기상 자료를 결합해 분석한 2023 캡스톤디자인 프로젝트

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=flat)
![MODIS](https://img.shields.io/badge/Data-MODIS-555555?style=flat)
![ERA5](https://img.shields.io/badge/Data-ERA5%20%2F%20ECMWF-555555?style=flat)

</div>

<br>

## 📌 프로젝트 요약

| | |
| --- | --- |
| 🎯 **주제** | 폭염·가뭄에 취약한 유럽 식생 지역 탐지 |
| 🌍 **연구 지역** | 유럽 전역 (27~72°N, 22°W~45°E) |
| 📅 **분석 기간** | 2003 ~ 2021 (19개년), 여름철(6~8월) |
| 🗺️ **분석 격자** | MODIS 기준 1340 × 900 화소 |
| ❓ **핵심 질문** | 폭염·가뭄이 심했던 해에 식생(NDVI)은 어디에서 얼마나 줄어드는가 |
| 🏫 **소속** | 부경대학교 공간정보시스템공학전공, 2023 캡스톤디자인 |

<br>

## 🌡️ 연구 배경

- 🔥 2003년 유럽 폭염은 7만여 명의 사망자를 낸 것으로 기록되었고, 이후에도 2007년, 2022년 등 폭염이 반복되고 있다.
- 🌱 폭염과 가뭄은 식생의 생장을 저해하지만, 영향의 크기는 지역마다 다르다.
- 🛰️ 위성 관측(NDVI·EVI·LST)과 기상 재분석(기온·강수·가뭄 코드)을 같은 격자에서 결합하면 식생이 특히 취약한 지역을 공간적으로 구분할 수 있다.

<br>

## 🔄 분석 흐름

```mermaid
flowchart LR
    A["📥 원자료<br>MODIS HDF<br>ERA5/ECMWF NetCDF"] --> B["🧹 01 전처리<br>영역 추출·재투영"]
    B --> C["✅ 02 품질 관리<br>구름·그림자 제거"]
    C --> D["📐 03 지수 산출<br>HWD·HWI·가뭄·NDVI"]
    D --> E["📊 04 통계 분석<br>상관·시계열·밀도"]
    E --> F["🗺️ 05 시각화<br>상관 지도·그래프"]
```

| 단계 | 폴더 | 하는 일 |
| :---: | --- | --- |
| 1️⃣ | `01_Preprocessing` | ECMWF/ERA5를 MODIS 격자에 맞게 재투영하고, 유럽 영역만 잘라 바이너리로 변환 |
| 2️⃣ | `02_Quality_Control` | MODIS 품질 플래그(QA 비트)로 구름·그림자 등 불량 화소 제거 |
| 3️⃣ | `03_Index_Modeling` | 폭염일수·폭염강도, 가뭄 코드, 강수, SPI, WBI, 여름철 NDVI/EVI 평균 계산 |
| 4️⃣ | `04_Statistical_Analysis` | NDVI와 기후 변수 간 상관계수, 시계열, NDVI-가뭄-기온 밀도 분석 |
| 5️⃣ | `05_Visualization` | 상관 지도, 히트맵, 시계열 그래프 |
| 🧩 | `make_df_all_mean_variables.py` | 연도별 여름철 평균 8개 변수를 화소 단위로 합친 통합 분석용 CSV 생성 |

<br>

## 📡 데이터와 지표

### 📥 입력 자료

| 자료 | 변수 | 용도 |
| --- | --- | --- |
| 🛰️ MODIS | NDVI, EVI | 식생 상태 |
| 🛰️ MODIS | LST (지표면 온도) | 지표 열 환경 |
| 🌦️ ERA5 | 일 최고기온, 강수량 | 폭염·강수 |
| 💧 ECMWF FWI | Drought Code | 가뭄 정도 |

### 📐 산출 지표

| 지표 | 정의 |
| --- | --- |
| 🔥 **HWD** (폭염일수) | 여름철(6~8월) 중 기준 온도 이상인 날의 비율 (논문은 국가별 기준 온도, 저장소의 HWD 코드는 33℃ 고정 버전) |
| 🌡️ **HWI** (폭염강도) | 폭염일의 (기온 − 기준 온도) 평균, 즉 기준 초과 정도 |
| 🏜️ **가뭄 코드 평균** | 여름철 Drought Code의 연별 평균 |
| 🌿 **NDVI/EVI 평균** | QC를 통과한 화소만으로 계산한 여름철 연별 평균 |

<br>

## 🏆 주요 결과

### 🔥 폭염 지수 지도 (2003년 여름)

프랑스·이탈리아·헝가리 등에서 폭염일수(HWD)와 폭염강도(HWI)가 높게 나타난다.

<p align="center">
  <img src="docs/images/hwd_2003.png" width="48%" alt="2003 HWD">
  <img src="docs/images/hwi_2003.png" width="48%" alt="2003 HWI">
</p>

### 📉 NDVI와 기후 변수의 상관관계

| 구분 | NDVI ↔ 일 최고기온 | NDVI ↔ 가뭄지수 | NDVI ↔ LST |
| --- | :---: | :---: | :---: |
| 🌍 유럽 전체 | −0.386 | −0.560 | **−0.656** |
| 📍 루마니아 | −0.742 | −0.698 | **−0.873** |
| 📍 체코 | - | - | −0.747 |

- 유럽 전역에서 지표면 온도(LST)가 일 최고기온·가뭄지수보다 NDVI와 더 강한 음의 상관을 보였다.
- 폭염지수 지도에서 높게 나타난 루마니아, 체코, 헝가리, 모스크바 4개 지역에서도 NDVI-LST 상관이 일관되게 높았다.

<p align="center">
  <img src="docs/images/scatter_ndvi_lst.png" width="60%" alt="NDVI-LST 산점도">
</p>

### 🗺️ 국가별 상관계수 지도

<p align="center">
  <img src="docs/images/corr_ndvi_lst.png" width="48%" alt="NDVI-LST 상관 지도">
  <img src="docs/images/corr_ndvi_drought.png" width="48%" alt="NDVI-가뭄 상관 지도">
</p>

> [!NOTE]
> 수치와 그림은 프로젝트 논문(학위논문 양식)의 결과를 정리한 것이다.

<br>

## 📁 폴더 구조

```
📦 2023_capstone
├── 📂 01_Preprocessing          재투영 · 영역 추출 · 바이너리 변환
│   ├── 📂 modis                 MODIS HDF 추출 · NDVI 계산 · 육지/바다 마스크
│   ├── 📂 binary_analysis       바이너리 자료 평균 계산
│   └── 📂 data_preprocessing    지역별 시계열 추출 모듈
├── 📂 02_Quality_Control        LST · NDVI/EVI 품질 검사
├── 📂 03_Index_Modeling         폭염 · 가뭄 · 강수 지수 산출
├── 📂 04_Statistical_Analysis   상관 · 시계열 · 밀도 분석
├── 📂 05_Visualization          지도 · 그래프
├── 📂 data/timeseries           국가별(헝가리·모스크바 등) 시계열 CSV
├── 📂 docs/images               README용 결과 그림
└── 📄 make_df_all_mean_variables.py   통합 데이터셋 생성
```

<br>

## 🛠️ 기술 스택

| 분류 | 사용 기술 |
| --- | --- |
| 🐍 분석 | Python, NumPy, pandas, SciPy, scikit-learn, statsmodels |
| 📖 자료 읽기 | pyhdf (HDF4), netCDF4, xarray |
| 🎨 시각화 | Matplotlib, Basemap, Cartopy, seaborn |
| 🖼️ 영상 처리 | OpenCV |

<br>

## ⚙️ 실행 시 참고

> [!IMPORTANT]
> 원본 데이터와 일부 보조 파일은 저장소에 없고, 스크립트에 작업 당시의 로컬 경로가 그대로 남아 있다. 실행 전에 경로 수정이 필요하다.

- 📦 원본·중간 데이터는 포함하지 않았다. 육지/바다 마스크(`modis_land_sea_mask.bin`)와 `data/geo/`의 위경도 격자(`MODIS_lat/lon.bin`, `ECMWF_lat/lon.bin`), 재투영 인덱스(`ECMWF_to_MODIS_indx/indy.bin`), 유럽 국가 마스크(`Europe_pixel.bin`)와 국가 목록(`Europe_countries.txt`)만 포함되어 있다.
- 📍 `D:/capstone/...`, `C:/temp/...` 등 로컬 경로를 환경에 맞게 수정해야 한다.
- 🔢 자료는 `float32` 바이너리를 `np.fromfile`로 읽어 `(900, 1340)` 격자로 변환하는 방식을 기본으로 한다.

<details>
<summary>🧩 저장소에 없는 보조 파일 보기</summary>

- 육지 마스크: `combined_mask.bin`, 국가별 90% 기준온도: `temp_percent_90_europe_reproj.bin`
- 위 파일과 재투영 인덱스·유럽 국가 마스크를 만든 코드
- `01_Preprocessing/data_preprocessing/main.py`는 `ndvi_timeseries_extractor`를 import하지만, 저장소에는 같은 기능의 `ndvi_module.py`만 있다.

</details>
