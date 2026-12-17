import pandas as pd
import numpy as np
import glob 
import matplotlib.pyplot as plt 
from sklearn.metrics import mean_squared_error
from math import sqrt
import math 

path = 'D:/capstone/csv/' 

ndvi = pd.read_csv(path+'2003_2006_ndvi.csv', sep=',')
temp = pd.read_csv(path+'2003_2006_temp.csv', sep=',')
drou = pd.read_csv(path+'drought_average_2003_2006.csv', encoding='cp949', sep=',')

drou['날짜'] = drou['파일명'].str[:8]

temp2 = temp[temp['날짜'].isin(ndvi['날짜'])]
drou2 = drou[temp['날짜'].isin(ndvi['날짜'])]
ndvi2 = ndvi[ndvi['날짜'].isin(temp['날짜'])]

ndvi_arr = np.array(ndvi2['평균값'])
temp_arr = np.array(temp2['평균값'])
drou_arr = np.array(drou2['평균값'])

#%% NDVI-max temperaute
m, b = np.polyfit(ndvi_arr, temp_arr, 1)
strSlope = str(m.round(2))
strInter = str(b.round(2))

r_matrix=np.corrcoef(ndvi_arr, temp_arr,)
r=r_matrix[0,1]
strR=str(r.round(3))
rmse = sqrt(mean_squared_error(ndvi_arr, temp_arr))
strRmse=str(round(rmse,4))
bias=(ndvi_arr - temp_arr).mean()
strBias=str(round(bias,4))
count = len(ndvi_arr)
strCount= str(count)

xmin = ndvi_arr.min(); xmax = ndvi_arr.max()
ymin = 260; ymax = 300
diff = ymax - ymin 
scale = diff * 0.1

plt.title('NDVI-Max Temperature Correlation', fontsize=15)
plt.xlabel('NDVI', fontsize=12)
plt.ylabel('Max Temperature (K)',  fontsize=12)
# plt.plot([xmin,xmax],[ymin, ymax], color='black', linestyle='-', linewidth=0.5, alpha=0.7)
plt.plot([xmin,xmax],[xmin*m+b, xmax*m+b], color='r', linestyle='--', linewidth=1, alpha=0.7)
plt.grid(True, linestyle='--')
plt.text(xmin+0.02,ymax-scale,  'R:'+strR, fontsize=13)
plt.text(xmin+0.02,ymax-(2*scale),  'Slope:'+strSlope, fontsize=13)
plt.text(xmin+0.02,ymax-(3*scale),  'Intercept:'+strInter, fontsize=13)

plt.scatter(ndvi_arr, temp_arr)

plt.savefig(path+'NDVI_Max_temperature_correlation.png', dpi=300, bbox_inches='tight')
plt.show()
plt.close()

#%%
m, b = np.polyfit(ndvi_arr, drou_arr, 1)
strSlope = str(m.round(2))
strInter = str(b.round(2))

r_matrix=np.corrcoef(ndvi_arr, drou_arr,)
r=r_matrix[0,1]
strR=str(r.round(3))
rmse = sqrt(mean_squared_error(ndvi_arr, drou_arr))
strRmse=str(round(rmse,4))
bias=(ndvi_arr - drou_arr).mean()
strBias=str(round(bias,4))
count = len(ndvi_arr)
strCount= str(count)

xmin = ndvi_arr.min(); xmax = ndvi_arr.max()
ymin = drou_arr.min(); ymax = drou_arr.max()
diff = ymax - ymin 
scale = diff * 0.1

plt.title('NDVI-Drought Index Correlation', fontsize=15)
plt.xlabel('NDVI', fontsize=12)
plt.ylabel('Drought Index',  fontsize=12)
# plt.plot([xmin,xmax],[ymin, ymax], color='black', linestyle='-', linewidth=0.5, alpha=0.7)
plt.plot([xmin,xmax],[xmin*m+b, xmax*m+b], color='r', linestyle='--', linewidth=1, alpha=0.7)
plt.grid(True, linestyle='--')
plt.text(xmin+0.02,ymax-scale,  'R:'+strR, fontsize=13)
plt.text(xmin+0.02,ymax-(2*scale),  'Slope:'+strSlope, fontsize=13)
plt.text(xmin+0.02,ymax-(3*scale),  'Intercept:'+strInter, fontsize=13)

plt.scatter(ndvi_arr, drou_arr)

plt.savefig(path+'NDVI_Drought Index _correlation.png', dpi=300, bbox_inches='tight')
plt.show()
plt.close()