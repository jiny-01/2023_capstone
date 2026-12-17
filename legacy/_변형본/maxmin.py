import numpy as np
import os
import csv

# NDVI 바이너리 파일들이 있는 디렉토리 경로
ndvi_dir = 'C:/Temp/modis/2003-2006_bin'

# 결과를 저장할 CSV 파일 경로
csv_file = 'ndvi_maxmin.csv'

# 결과를 저장할 리스트
results = []

# 디렉토리 내 모든 NDVI 바이너리 파일을 탐색
for root, _, files in os.walk(ndvi_dir):
    for file_name in files:
        # NDVI 바이너리 파일의 전체 경로
        ndvi_file = os.path.join(root, file_name)

        # NDVI 바이너리 파일 읽기
        ndvi_data = np.fromfile(ndvi_file, dtype=np.float32)

        # NaN 값을 제외하고 가장 큰 값과 가장 작은 값 추출
        valid_values = ndvi_data[~np.isnan(ndvi_data)]
        if len(valid_values) > 0:
            file_max = np.max(valid_values)
            file_min = np.min(valid_values)
            results.append([file_name, file_max, file_min])

# 결과를 CSV 파일로 저장
with open(csv_file, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['file_name', 'max', 'min'])
    writer.writerows(results)

print("추출이 완료되었습니다.")

