import numpy as np
import pandas as pd

bin_ndvi = 'C:/temp/nk_ndvi_20120727.bin'
arr_ndvi = np.fromfile(bin_ndvi, dtype='float32')
bin_ndwi = 'C:/temp/nk_ndwi_20120727.bin'
arr_ndwi = np.fromfile(bin_ndwi, dtype='float32')
merg = np.stack((arr_ndvi, arr_ndwi), -1)
df = pd.DataFrame(merg, columns=['ndvi', 'ndwi'])
cc = df.corr('pearson')
print(cc)
print('-->> df.corr는 빠르다')

#루프로 상관계수 구하기
cnt = len(arr_ndvi)
avg_ndvi = np.nanmean(arr_ndvi)
avg_ndwi = np.nanmean(arr_ndwi)
std_ndvi = np.nanstd(arr_ndvi)
std_ndwi = np.nanstd(arr_ndwi)
sum = 0
cnt2 = 0
for i in range(cnt):
	ndvi = arr_ndvi[i]
	ndwi = arr_ndwi[i]
	if np.isnan(ndvi): continue
	##########
	##########
	#some codes here
	##########
	##########

cov = sum / cnt2
cc2 = cov / (std_ndvi*std_ndwi)
print(cc2)
print('-->> 루프는 느리다')
