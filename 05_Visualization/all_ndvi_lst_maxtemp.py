import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 파일 경로
path = 'C:/Users/82103/Desktop/mean/'

ndvi_file = path + 'NDVI_EVI_mean/ndvi/Hungary_ndvi_timeseries.csv'
LST_file = path + 'LST_mean/Hungary_LST_timeseries.csv'
max_temp_file = path + 'max_temp_mean/Hungary_maxtemp_timeseries.csv'

# CSV 파일 읽기 (인코딩 설정 추가)
ndvi_data = pd.read_csv(ndvi_file, encoding='utf-8')
LST_data = pd.read_csv(LST_file, encoding='utf-8')
max_temp_data = pd.read_csv(max_temp_file, encoding='utf-8')

# NaN 값 0으로 채우기
ndvi_data['mean'].fillna(0, inplace=True)
LST_data['mean'].fillna(0, inplace=True)
max_temp_data['mean'].fillna(0, inplace=True)

# 각 지수를 정규화
ndvi_normalized = (ndvi_data['mean'] - ndvi_data['mean'].min()) / (ndvi_data['mean'].max() - ndvi_data['mean'].min())
LST_normalized = (LST_data['mean'] - LST_data['mean'].min()) / (LST_data['mean'].max() - LST_data['mean'].min())
max_temp_normalized = (max_temp_data['mean'] - max_temp_data['mean'].min()) / (max_temp_data['mean'].max() - max_temp_data['mean'].min())

# 그래프 설정
plt.figure(figsize=(20, 6))

# NDVI 그래프
ndvi_x = range(0, len(ndvi_normalized))
plt.plot(ndvi_x, ndvi_normalized, label='NDVI')

# LST 그래프
LST_x = range(len(LST_normalized))
plt.plot(LST_normalized, label='LST')

# Max Temp 그래프
max_temp_x = range(len(max_temp_normalized))
plt.plot(max_temp_normalized, label='Max Temp')

# x축 레이블 설정
xtick = [i for i in range(0, len(LST_data['mean']))]
dates = [str(date) for date in LST_data['date']]
plt.xticks(xtick, dates, rotation=45)

# 축 레이블 및 제목 설정
plt.xlabel('Year', fontsize=15)
plt.ylabel('Normalized Value', fontsize=15)
plt.title('Time Series Comparison (Hungary)', fontsize=20, pad=15)
plt.grid(True, linestyle='--')

# 상관계수 구하기
ndvi_lst_corr = np.corrcoef(ndvi_normalized, LST_normalized)[0, 1]
ndvi_max_temp_corr = np.corrcoef(ndvi_normalized, max_temp_normalized)[0, 1]
lst_max_temp_corr = np.corrcoef(LST_normalized, max_temp_normalized)[0, 1]

# 상관계수 텍스트 생성
corr_text = 'Correlation Coefficients:\n'
corr_text += 'NDVI-Max Temp: {:.2f}, '.format(ndvi_max_temp_corr)
corr_text += 'LST-Max Temp: {:.2f}, '.format(lst_max_temp_corr)
corr_text += 'NDVI-LST: {:.2f}'.format(ndvi_lst_corr)

# 그래프 표시
plt.legend()
plt.text(0.02, -0.2, corr_text, transform=plt.gca().transAxes, fontsize=12)
plt.show()
