# -*- coding: utf-8 -*-
"""
Created on Fri Jun  2 13:13:49 2023

@author: 82103
"""

import pandas as pd
import matplotlib.pyplot as plt

# CSV 파일 경로
csv_file = 'C:/Users/82103/Desktop/LST_bin/2019_2021_lst.csv'

# CSV 파일 읽기
df = pd.read_csv(csv_file)

# '날짜' 열을 문자열로 변환
df['날짜'] = df['날짜'].astype(str)

# 파일명에서 연도 추출하여 '연도' 열 생성
df['연도'] = df['날짜'].str[:4]

# 연도별 평균값 계산
mean_by_year = df.groupby('연도')['평균값'].mean()

# 그래프 설정
plt.figure(figsize=(10, 6))
mean_by_year.plot(marker='o')

# 축 레이블 및 제목 설정
plt.xlabel('Year', fontsize=15)
plt.ylabel('Mean Value', fontsize=15)
plt.title('Mean Value by Year', fontsize=20, pad=15)
plt.grid(True, linestyle='--')

# 그래프 표시
plt.show()
