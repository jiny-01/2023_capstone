# -*- coding: utf-8 -*-
"""
Created on Tue May 30 19:08:00 2023

@author: SUYOUNG
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np 

# 경로 설정
path = 'D:/capstone/csv/'

# CSV 파일 읽기
data = pd.read_csv(path + '2016_2021_hungary_ndvi.csv', encoding='euc-kr')

data['파일명'] = pd.to_datetime(data['파일명'], format='%Y%m%d')

# data['year'] =  data['파일명'].dt.year
# data['month'] = data['파일명'].dt.month
data['date'] =  data['파일명'].dt.strftime('%Y%m')

mean_val = data.groupby(['date']).mean().reset_index()
# mean_val = data.groupby(['year', 'month']).mean().reset_index()

ndvi = np.array(mean_val['평균값'])

plt.figure(figsize=(25, 6))
plt.plot(mean_val['평균값'], marker='o')

xtick = [i for i in range(0,len(ndvi),2)]
dates = [mean_val['date'][i] for i in xtick]

plt.xticks(xtick,dates)

# 축 레이블 및 제목 설정
plt.xlabel('Date', fontsize=15)
plt.ylabel('NDVI mean value',fontsize=15)
plt.title('2016-2021_NDVI timeseries',fontsize=20, pad=15)
plt.grid(True, linestyle='--')

plt.ylim(0,1)

# x축 레이블 회전
plt.xticks(rotation=45)

plt.savefig(path+'NDVI_monthly_timeseries_2016_2021.png', dpi=300, bbox_inches='tight')
# 그래프 표시
plt.show()



