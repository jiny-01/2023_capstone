import os
import glob
import numpy as np
import matplotlib.pyplot as plt

nx = 1340; ny = 900

# 유럽 국가 매핑 파일 로드
eu_mask = np.fromfile('C:/Temp/t2m/Europe_pixel.bin', dtype=np.float32).reshape(ny, nx)

# 원하는 국가들의 숫자 리스트
desired_numbers = [11]

# 원하는 국가들을 마스킹
masked_eu_mask = np.zeros_like(eu_mask)
for number in desired_numbers:
    masked_eu_mask[eu_mask == number] = 1

# 마스킹된 유럽 국가 매핑 파일 저장
masked_eu_mask.tofile('C:/Temp/t2m/combined_mask.bin')

# 마스킹된 유럽 국가 매핑 파일 로드
masked_eu_mask = np.fromfile('C:/Temp/t2m/combined_mask.bin', dtype=np.float32).reshape(ny, nx)

# 바이너리 파일들이 있는 폴더 경로 설정
folder_path = "C:/Temp/LST_mean"

# "*.bin" 확장자를 가진 파일들을 가져옴
file_list = glob.glob(os.path.join(folder_path, "*.bin"))

# 파일명의 4번째 자리까지 추출하여 x 축 레이블로 사용
x_labels = [os.path.basename(file)[:4] for file in file_list]

# 시계열 데이터를 저장할 리스트
time_series = []

# 각 파일에 대해 처리
for file_path in file_list:
    # 파일 로드
    data = np.fromfile(file_path, dtype=np.float32).reshape(ny, nx)
    
    # 마스킹된 유럽 국가 매핑 파일 로드
    masked_eu_mask = np.fromfile('C:/Temp/t2m/combined_mask.bin', dtype=np.float32).reshape(ny, nx)
    
    # 마스킹된 데이터 선택
    masked_data = np.ma.masked_array(data, mask=~masked_eu_mask.astype(bool))
    
    # NaN 값을 제외하고 평균 계산
    mean_value = np.nanmean(masked_data)
    
    # 평균 값을 시계열 리스트에 추가
    time_series.append(mean_value)

# 그래프 크기 조정
fig, ax = plt.subplots(figsize=(12, 6))

# 시계열 그래프 생성
plt.plot(x_labels, time_series)
plt.xlabel("Year")
plt.ylabel("Mean Value")
plt.title("LST_yearly_meanval_france")
plt.xticks(rotation=45)  # X 축 레이블 회전
plt.show()
