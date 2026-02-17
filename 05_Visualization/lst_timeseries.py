import glob
import os
import numpy as np
import matplotlib.pyplot as plt

# bin 파일 경로
path = 'C:/Users/82103/Desktop/mean_all/LST_mean/'

# bin 파일 목록 가져오기
filenames = sorted(glob.glob(path + '*.bin'))

# 데이터 저장할 리스트 생성
data = []

# 각 bin 파일에서 데이터 읽기
for filename in filenames:
    with open(filename, 'rb') as f:
        d = np.fromfile(f, dtype=np.float32)
        # nan 값 제거
        # d = d[~np.isnan(d)]
        # nan 값 대체 (예: 0으로 대체)
        d[np.isnan(d)] = 0
        data.append(d.mean())

# numpy 배열로 변환
data = np.array(data)

# x축 데이터 생성 (연도)
x = np.arange(int(os.path.basename(filenames[0])[:4]), int(os.path.basename(filenames[0])[:4]) + len(data))

# 그래프 크기 지정 (가로 10, 세로 5)
plt.figure(figsize=(20, 5))

# 시계열 그래프 그리기
plt.plot(x, data)
plt.xticks(x)

# 그래프 제목 및 축 레이블 지정
plt.title('LST_timeseries')
plt.xlabel('year')
plt.ylabel('LST_mean')

plt.show()