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
| 1️⃣ | `pipeline` `s03`~`s04` | ERA5를 유럽 영역만 잘라 바이너리로 변환하고 MODIS 격자에 맞게 재투영 |
| 2️⃣ | `pipeline` `s05` | MODIS 품질 플래그(QA 비트)로 구름·그림자 등 불량 화소 제거 |
| 3️⃣ | `pipeline` `s02`, `s06`~`s07` | 기준온도, 폭염일수·폭염강도, 가뭄 코드·강수·NDVI/EVI·LST 여름철 평균 (SPI·WBI 원본은 `legacy/3_지수산출`) |
| 4️⃣ | `pipeline` `s08`~`s09`, `analysis` | NDVI와 기후 변수 간 상관계수, 시계열, 밀도·산점도 분석 |
| 5️⃣ | `pipeline` `s09`, `analysis` | 상관 지도, 히트맵, 시계열 그래프 |
| 🧩 | `legacy/4_통계분석/make_df_all_mean_variables.py` | 연도별 여름철 평균 8개 변수를 화소 단위로 합친 통합 분석용 CSV 생성 |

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

## ✨ 원래 프로젝트에 없던 고도화

팀이 제출한 원래 프로젝트(코드·논문)에는 없던 부분이며, 저장소만으로 실행·확인할 수 있게 보강한 것이다.

| 구분 | 원래 프로젝트 | 고도화 |
| --- | --- | --- |
| 코드 | 개인별 스크립트(로컬 경로 고정, 중복 많음) | `pipeline/`(경로 설정 한 곳, 단계별 실행판), `analysis/`(비슷한 코드를 합친 완성본), 원본은 `legacy/` |
| 재현성 | 실행 방법 없음 | 합성 자료로 전체 흐름 시험, GitHub Actions 자동 실행 |
| 결과 | 정적 그림·CSV | `web/` 인터랙티브 웹(지도, 국가 상세, 시계열) |
| 검증 | 없음 | 논문 상관 지도와 값 대조(`docs/thesis-check.md`), 실제 ERA5 자료로 변환·재투영 확인, 원본 코드 오류 기록(`legacy/README.md`) |

## 🗺️ 웹 시각화

국가별 NDVI 상관 지도와 연도별 시계열을 보는 정적 웹 페이지다(`web/`). 서버 없이 브라우저에서 동작한다.

- 실행: `cd web && python -m http.server 8000` 후 `http://localhost:8000` 접속
- 자료 갱신: `python web/build_data.py` (팀 분석 결과 `data/results/Europe_NDVI_corr.csv`와 `data/timeseries/`에서 `web/data/data.json`을 만든다)
- 기능: 변수 6종 전환, 국가 클릭 상세, 반대로 움직인 국가 순위, 헝가리·모스크바 시계열 비교
- 검증: 지도의 값을 논문의 상관 지도(Fig. 15·16)와 비교했다. 국가 23개 값이 모두 논문 그림의 색 구간 안에 들어온다. 논문 본문의 루마니아 -0.742 등은 산점도에서 구한 값이라 계산 단위가 다르다(`docs/thesis-check.md`)

## 🚀 빠른 시작

`pipeline/` 폴더는 원본 코드(폴더 `01`~`05`)를 경로 하드코딩 없이 순서대로 실행되도록 다시 정리한 실행판이다. 경로와 격자는 `pipeline/config.py` 한 곳에서 관리하고, 작업 폴더는 환경변수 `CAPSTONE_DATA`로 바꿀 수 있다.

### 1. 원자료 없이 전체 흐름 시험하기 (약 1GB, 몇 분)

[![smoke-test](https://github.com/jiny-01/2023_capstone/actions/workflows/smoke-test.yml/badge.svg)](https://github.com/jiny-01/2023_capstone/actions/workflows/smoke-test.yml) GitHub에서 push마다 자동으로 실행된다.

```bash
pip install -r requirements.txt
python tests/smoke_test.py
```

- 실제 자료와 같은 형식의 합성 자료를 만들어 재투영 → 기준온도 → HWD·HWI → 여름철 평균 → 통합 CSV → 상관분석·그림까지 실행한다.
- 합성 자료는 시험용이며 과학적 결과가 아니다.

### 2. 실제 자료로 실행하기

| 단계 | 모듈 | 내용 | 상태 |
| --- | --- | --- | --- |
| 0 | `s00_download` | ERA5(CDS)·MODIS(Earthdata) 내려받기. 계정 필요 | ⚠️ 미검증 |
| 1 | `s01_make_reproj_index` | ECMWF→MODIS 재투영 인덱스 생성 | ✅ 저장소 파일과 100% 일치 |
| 2 | `s03_era5_to_bin` | NetCDF → 유럽 영역 일별 바이너리 | ✅ 합성 NetCDF로 시험 |
| 3 | `s04_reproject` | 최근접 재투영 | ✅ |
| 4 | `s05_modis_qc` | MODIS HDF 품질 필터링 | ✅ 실제 MOD13C1 HDF 1개(2020년 193일)로 NDVI·EVI 확인, LST(MOD11C2)는 미검증 |
| 5 | `s02_threshold` | 폭염 기준온도(ERA5 격자 칸별 90% 백분위수) | 🔶 원본 파일 구조(칸별 값, MODIS 격자 재투영)는 일치 확인, 기준 기간은 미확인 |
| 6 | `s06_hwd_hwi` | 폭염일(HWD)·폭염 강도(HWI) | ✅ |
| 7 | `s07_summer_mean` | 연도별 여름철 평균 | ✅ |
| 8 | `s08_build_dataset` | 화소 단위 통합 CSV | ✅ |
| 9 | `s09_analysis` | 국가별 상관분석·그림 | ✅ |

```bash
export CAPSTONE_DATA=/path/to/work          # 기본값: <저장소>/work
python -m pipeline.s00_download era5 --years 2003 2003   # 계정 필요, 범위를 줄여서 사용
python -m pipeline.run_all                               # s03 ~ s09 순서대로 실행
```

> [!NOTE]
> - `s01`, `s02`는 원본 생성 코드가 전달되지 않아 논문 방법으로 **복원**한 코드이다. `s01`은 저장소의 원본 인덱스와 일치하는 것을 확인했고, `s02`(기준온도)는 원본 파일의 구조에 맞춰 다시 만들었다(아래 참고).
> - 실제 원자료(MODIS·ERA5 2003~2021)로 전 구간을 실행해 보지는 않았다. 위 표의 ✅는 합성 자료 기준이다.
> - 실제 ERA5 강수 파일(2016~2021, 유럽 영역 NetCDF 1개)로 `s03`·`s04`를 시험했다. 변환값은 원본 NetCDF와 일치했고, 재투영은 무작위 2만 화소가 최근접 격자 값과 모두 일치했다(두 격자의 정확히 가운데인 동점 화소는 어느 쪽이든 허용).
> - 이 파일의 `tp`는 하루에 12시 한 시점뿐이다(시간 간격 24시간). 하루 합계가 아니라 12시 직전 1시간 누적이라 유럽 평균이 0.09mm 정도로 작다. 팀이 쓴 강수 자료가 이 형식이라면 강수 분석값은 '12시 기준 1시간 누적'의 평균이다. `s00_download`는 하루 합계(`daily_sum`)를 받으므로 두 값은 비교할 수 없다.
> - `s05`는 `pyhdf`가 필요하다. Windows(Python 3.14)에서 `pip install pyhdf`로 설치됐다.
> - 기준온도(`s02`): 원본 `temp_percent_90_europe_reproj.bin`을 분석했다. 국가마다 값이 하나가 아니라 ERA5 격자 48,689칸마다 값이 하나씩 있고(칸 안의 MODIS 화소 값은 모두 같음), 이를 MODIS 격자로 재투영한 것이다(칸 값에서 복원하면 원본과 100% 일치). 값 범위는 276~322K이다. 처음 만든 `s02`는 국가당 값 하나를 만들어 원본과 달랐으므로 칸별 백분위수로 다시 만들었다. 팀 자료가 2003년부터라 논문의 1981~2010을 쓸 수 없어서, 기준 기간 기본값을 2003~2021, 월을 7~8월로 두었다. 원본이 어떤 기간·월로 계산했는지는 확인하지 못했고 `--baseline`, `--months`로 바꿀 수 있다. 원본 값과의 수치 대조는 ERA5 일 최고기온(2003~2021)이 있어야 하며 `--compare`로 할 수 있다.
> - 실제 MOD13C1 HDF 1개(2020년 193일, 99MB)로 `s05`를 시험했다. 데이터셋 이름이 코드와 같았고, 유럽 창(행 359, 열 3159)을 잘라 NDVI -0.07~0.96을 얻었다. 헝가리 NDVI 평균은 0.69로, 팀의 2020년 여름 평균(0.73)과 비슷하다(한 번의 16일 합성과 여름 평균의 비교라 같을 필요는 없다). 건조한 스페인은 0.44로 낮고 육지의 77%가 유효하다.
> - LST용 MOD11C2는 시험하지 않았다.

## 📁 폴더 구조

```
📦 2023_capstone
├── 📂 pipeline            실행 파이프라인 (원자료 → 지수 → 통합 CSV → 상관분석)
├── 📂 analysis            지역 시계열 · 시계열 그림 · 밀도/산점도 · 파일 통계
├── 📂 tests               합성 자료 전체 흐름 시험
├── 📂 data
│   ├── 📂 geo             위경도 격자 · 재투영 인덱스 · 국가 마스크 · 육지/바다 마스크
│   └── 📂 timeseries      국가별(헝가리·모스크바 등) 시계열 CSV
├── 📂 docs                결과 그림 · 코드-결과 매칭표
└── 📂 legacy              원본 스크립트 (로컬 경로 포함, 기록용)
    ├── 1_전처리 · 2_품질검사 · 3_지수산출 · 4_통계분석 · 5_시각화
    ├── _변형본            완성본으로 합쳐진 복사·진행 중 코드
    └── _탐색용            실습·탐색 코드
```

> [!NOTE]
> 같은 일을 하던 코드가 변수·지역만 바꿔 여러 벌 있었다. 모두 `pipeline/`과 `analysis/`의 완성본 하나로 합쳤고, 합쳐진 대응표와 원본에서 고친 문제는 [`legacy/README.md`](legacy/README.md)에 정리했다.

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
> 원본 데이터는 저장소에 없다. 폴더 `01`~`05`의 원본 스크립트에는 작업 당시의 로컬 경로가 남아 있으므로, 실행에는 경로가 정리된 `pipeline/`을 사용한다(위 빠른 시작).

- 📦 원본·중간 데이터는 포함하지 않았다. 육지/바다 마스크(`modis_land_sea_mask.bin`)와 `data/geo/`의 위경도 격자(`MODIS_lat/lon.bin`, `ECMWF_lat/lon.bin`), 재투영 인덱스(`ECMWF_to_MODIS_indx/indy.bin`), 유럽 국가 마스크(`Europe_pixel.bin`)와 국가 목록(`Europe_countries.txt`)만 포함되어 있다.
- 📍 `D:/capstone/...`, `C:/temp/...` 등 로컬 경로를 환경에 맞게 수정해야 한다.
- 🔢 자료는 `float32` 바이너리를 `np.fromfile`로 읽어 `(900, 1340)` 격자로 변환하는 방식을 기본으로 한다.

<details>
<summary>🧩 저장소에 없는 보조 파일 보기</summary>

- 육지 마스크: `combined_mask.bin`, 국가별 90% 기준온도: `temp_percent_90_europe_reproj.bin`
- 위 파일과 재투영 인덱스·유럽 국가 마스크를 만든 코드
- `legacy/_변형본/main.py`는 `ndvi_timeseries_extractor`를 import하지만, 저장소에는 같은 기능의 `ndvi_module.py`만 있다.

</details>
