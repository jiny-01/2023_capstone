import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import datetime


path = 'C:/Temp/'

dat = pd.read_csv(path+'ndvi_mean.csv')
num = len(dat)

print(type(dat))

t  = np.arange(0, num)

#date  = np.asarray(dat['파일명']) ## csv 파일 내 date 변수 할당 받기
#ndvi = np.asarray(dat['평균값'])

date  = np.asarray(dat.iloc[0]) ## csv 파일 내 date 변수 할당 받기
ndvi = np.asarray(dat.iloc[1])

fig, ax = plt.subplots(2, 1)
#ax[0].plot(t, date, label='파일명', color = 'gray', linewidth=1.5)
ax[0].plot(t, ndvi, label='평균값', color = 'gray', linewidth=1.5)
ax[0].set_xlabel('date')
ax[0].set_ylabel('ndvi')
ax[0].legend()

plot.savefig('c:/temp/ndvi_time_series.png')