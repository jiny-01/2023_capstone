import pandas as pd
import matplotlib.pyplot as plt

# 경로 설정
path = 'C:/Temp/t2m/temp_re/'

# CSV 파일 읽기
data = pd.read_csv(path + '2003_2021_berlin_maxtemp.csv', encoding='euc-kr')

# NaN 값을 0으로 대체
data['평균값'].fillna(0, inplace=True)

# 파일명에서 앞의 7자리 숫자만 추출하여 새로운 열 생성
data['날짜'] = data['파일명']

# 그래프 설정
plt.figure(figsize=(600, 5))
plt.plot(data['평균값'], marker='o')

xtick = [i for i in range(0,len(data['평균값'])+1,120)]
dates = [data['날짜'][i] for i in xtick]

plt.xticks(xtick,dates)

# 축 레이블 및 제목 설정
plt.xlabel('Date', fontsize=15)
plt.ylabel('MAXTEMP_2003_2021',fontsize=15)
plt.title('2003_2021_berlin_maxtemp',fontsize=20, pad=15)
plt.grid(True, linestyle='--')

plt.ylim(250,320)

# x축 레이블 회전
plt.xticks(rotation=45)

# 그래프 표시
plt.show()