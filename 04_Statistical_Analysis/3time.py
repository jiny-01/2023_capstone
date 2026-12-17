import pandas as pd
import matplotlib.pyplot as plt

# 파일 경로
ndvi_file = 'C:/Temp/hungary/2003_2021_hun_ndvi.csv'
maxtemp_file = 'C:/Temp/hungary/2003_2021_hun_maxtemp.csv'
drought_file = 'C:/Temp/hungary/2003_2021_hun_drought.csv'

# CSV 파일 읽기 (인코딩 설정 추가)
ndvi_data = pd.read_csv(ndvi_file, encoding='euc-kr')
maxtemp_data = pd.read_csv(maxtemp_file, encoding='euc-kr')
drought_data = pd.read_csv(drought_file, encoding='euc-kr')

# NaN 값 0으로 채우기
ndvi_data['평균값'].fillna(0, inplace=True)
maxtemp_data['평균값'].fillna(0, inplace=True)
drought_data['평균값'].fillna(0, inplace=True)

# 각 지수를 정규화
ndvi_normalized = (ndvi_data['평균값'] - ndvi_data['평균값'].min()) / (ndvi_data['평균값'].max() - ndvi_data['평균값'].min())
maxtemp_normalized = (maxtemp_data['평균값'] - maxtemp_data['평균값'].min()) / (maxtemp_data['평균값'].max() - maxtemp_data['평균값'].min())
drought_normalized = (drought_data['평균값'] - drought_data['평균값'].min()) / (drought_data['평균값'].max() - drought_data['평균값'].min())

# 그래프 설정
plt.figure(figsize=(25, 6))

# NDVI 그래프
ndvi_x = range(0, len(ndvi_normalized)*16, 16)
plt.plot(ndvi_x, ndvi_normalized, marker='o', label='NDVI')

# Max Temperature 그래프
maxtemp_x = range(len(maxtemp_normalized))
plt.plot(maxtemp_normalized, marker='o', label='Max Temperature')

# Drought 그래프
drought_x = range(len(drought_normalized))
plt.plot(drought_normalized, marker='o', label='Drought')

# x축 레이블 설정
xtick = [i for i in range(0, len(maxtemp_data['평균값']), 60)]
dates = [maxtemp_data['파일명'][i] for i in xtick]
plt.xticks(xtick, dates)

# 축 레이블 및 제목 설정
plt.xlabel('Date', fontsize=15)
plt.ylabel('Normalized Value', fontsize=15)
plt.title('Time Series Comparison', fontsize=20, pad=15)
plt.grid(True, linestyle='--')

plt.legend()

# x축 레이블 회전
plt.xticks(rotation=45)

# 그래프 표시
plt.show()
