import numpy as np
import os
import csv

# NDVI 바이너리 파일들이 있는 디렉토리 경로
ndvi_dir = 'C:/Temp/modis/2003-2006_bin'

# 평균값을 저장할 CSV 파일 경로
csv_file = 'ndvi_average.csv'

# 평균값을 저장할 리스트
average_values = []

# 디렉토리 내 모든 NDVI 바이너리 파일을 탐색
for root, _, files in os.walk(ndvi_dir):
    for file_name in files:
        # NDVI 바이너리 파일의 전체 경로
        ndvi_file = os.path.join(root, file_name)

        # NDVI 바이너리 파일 읽기
        ndvi_data = np.fromfile(ndvi_file, dtype=np.float32)

        # NaN 값을 제외한 평균 계산
        valid_values = ndvi_data[~np.isnan(ndvi_data)]
        average = np.mean(valid_values)

        # 평균값 리스트에 추가
        average_values.append([file_name, average])

# 평균값을 CSV 파일로 저장
with open(csv_file, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['파일명', '평균값'])
    writer.writerows(average_values)

print("추출이 완료되었습니다.")
