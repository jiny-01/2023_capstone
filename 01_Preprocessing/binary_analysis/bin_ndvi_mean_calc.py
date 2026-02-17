import os
import sys
import glob
import datetime
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pyhdf.SD import SD, SDC

# 1. Basemap 환경 변수 설정
if "PROJ_LIB" not in os.environ:
    proj_path = os.path.join(sys.prefix, 'Library', 'share', 'proj')
    if not os.path.exists(proj_path):
        proj_path = os.path.join(sys.prefix, 'share', 'proj')
    if os.path.exists(proj_path):
        os.environ["PROJ_LIB"] = proj_path

from mpl_toolkits.basemap import Basemap

#%% 2. 경로 설정
target_year = "2007-2014"           # 분석 대상 기간 (타이틀용)
base_data_path = './data/modis_bin/' # 분석할 BIN 파일 위치
metadata_path = './data/geo_metadata/'# 위경도 BIN 파일 위치
output_path = './output/'           # 결과 저장 위치

# 출력 폴더 생성
os.makedirs(output_path, exist_ok=True)

#%% 3. 자료 내 위치 찾기 함수 (GCD)
def great_circle(lon1, lat1, lon2, lat2):
    pi = np.double(np.pi)
    deg2rad = pi / np.double(180.)
    sinlat1 = np.sin(lat1 * deg2rad)
    sinlat2 = np.sin(lat2 * deg2rad)
    coslat1 = np.cos(lat1 * deg2rad)
    coslat2 = np.cos(lat2 * deg2rad)
    dlon = np.abs(lon1-lon2)
    cosdlon = np.cos(dlon * deg2rad)
    return 6371 * (np.arccos(sinlat1 * sinlat2 + coslat1 * coslat2 * cosdlon))

#%% 4. 위경도 그리드 로드 및 관심 영역(ROI) 설정
nx = 1340; ny = 900 # 해상도 설정

# 위경도 파일 로드 (os.path.join으로 안전하게 연결)
lat_2d = np.fromfile(os.path.join(metadata_path, 'MODIS_lat.bin'), dtype=np.float32).reshape(ny, nx)
lon_2d = np.fromfile(os.path.join(metadata_path, 'MODIS_lon.bin'), dtype=np.float32).reshape(ny, nx)
lat = lat_2d[:, 0]
lon = lon_2d[0, :]

# 분석 대상 지역 좌표 (예: 이탈리아 주변)
lower_left_coord = [40.025, 6.025]
upper_right_coord = [50.525, 14.525]

# 인덱스 추출 로직
dist_ll = great_circle(lon_2d, lat_2d, lower_left_coord[1], lower_left_coord[0])
lat_lower_ind, lon_lower_ind = np.unravel_index(np.argmin(dist_ll), dist_ll.shape)

dist_ur = great_circle(lon_2d, lat_2d, upper_right_coord[1], upper_right_coord[0])
lat_upper_ind, lon_upper_ind = np.unravel_index(np.argmin(dist_ur), dist_ur.shape)

#%% 5. 파일 목록 읽기 및 시계열 데이터 추출
fn = glob.glob(os.path.join(base_data_path, '*.bin'))
fn.sort()

sum_date = []
sum_europe = []

print(f"총 {len(fn)}개의 파일을 분석 중입니다...")

for file in fn:
    ndvi = np.fromfile(file, dtype=np.float32).reshape(ny, nx)

    # 영역 자르기 및 평균 계산
    cut_ndvi = ndvi[lat_upper_ind : lat_lower_ind, lon_lower_ind : lon_upper_ind]
    mean_ndvi = np.nanmean(cut_ndvi)

    # 파일명에서 날짜 정보 추출 (YYYYJJJ -> YYYYMMDD 변환)
    file_name = os.path.basename(file)
    date_part = file_name[:7]
    try:
        formatted_date = datetime.datetime.strptime(date_part, '%Y%j').strftime('%Y%m%d')
        sum_date.append(formatted_date)
        sum_europe.append(mean_ndvi)
    except ValueError:
        continue

# 결과 데이터프레임 생성
df = pd.DataFrame({'날짜': sum_date, '평균값': sum_europe})
df['평균값'] = df['평균값'].fillna(0)

#%% 6. 결과 시각화 및 데이터 저장


plt.figure(figsize=(20, 6))
plt.plot(df['날짜'], df['평균값'], marker='o', color='green', linestyle='-', markersize=4)

# X축 눈금 간격 최적화 (데이터가 많을 경우 대비)
step = max(1, len(df) // 15)
plt.xticks(ticks=range(0, len(df), step), labels=df['날짜'][::step], rotation=45)

plt.xlabel('Date (YYYYMMDD)', fontsize=12)
plt.ylabel('NDVI Mean', fontsize=12)
plt.title(f'NDVI Time Series Analysis ({target_year})', fontsize=16, pad=15)
plt.grid(True, linestyle='--', alpha=0.6)
plt.ylim(0, 1)
plt.tight_layout()

# [중요] plt.show()를 하기 전에 저장해야 이미지가 깨지지 않습니다.
plot_filename = os.path.join(output_path, f'NDVI_timeseries_{target_year}.png')
plt.savefig(plot_filename, dpi=300)
print(f"그래프 저장 완료: {plot_filename}")

plt.show()

# CSV 결과 저장 (output 폴더로 지정)
csv_filename = os.path.join(output_path, f'analysis_result_{target_year}.csv')
df.to_csv(csv_filename, index=False, encoding='utf-8-sig')
print(f"분석 데이터 저장 완료: {csv_filename}")