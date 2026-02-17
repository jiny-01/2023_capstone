# -*- coding: utf-8 -*-
"""
Created on Wed Jun  7 15:04:56 2023

@author: SUYOUNG
"""

import numpy as np
import pandas as pd  
import glob 
import matplotlib.pyplot as plt
import os 
os.environ["PROJ_LIB"] = "C:/anaconda3/Library/share/"
from mpl_toolkits.basemap import Basemap
import matplotlib as mpl

path = 'D:/capstone/01.data/'
gpath = 'D:/capstone/geo/'

df = pd.read_csv(path+'Europe_NDVI_corr.csv')

nx = 1340; ny = 900

lat = np.fromfile(gpath+'MODIS_lat.bin', dtype=np.float32).reshape(ny,nx)
lon = np.fromfile(gpath+'MODIS_lon.bin', dtype=np.float32).reshape(ny,nx)

eu_mask = np.fromfile(gpath + 'Europe_pixel.bin', dtype=np.float32).reshape(ny, nx)
eu_mask2 = np.empty_like(eu_mask)

flat_eu  = eu_mask.flatten()
flat_eu2 = eu_mask2.flatten()

st_lat = 35; st_lon = -10
ed_lat = 65; ed_lon = 40

##원하는 변수 명 설정 (그림 제목과 파일명에 설정)
var = 'HWI'

for i in range(eu_mask.shape[0]):
    for j in range(eu_mask.shape[1]):
        value = eu_mask[i, j]
        if((value <= 0) or (value >= 54) ) :
            eu_mask2[i,j] = -999
            continue
        else : 
            # print(value)
            eu_mask2[i, j] = df.loc[df['Country'] == value]['HWI'].values[0] ## HWI -> 원하는 변수 (df 내)


eu_mask2[eu_mask2 < -1] = np.nan 
vmin = -1.0; vmax = 1.0
    
cmap = mpl.cm.bwr  

fig, ax = plt.subplots(figsize = (12,6))
#ctable = plt.cm.gist_heat_r                
levels = np.arange(vmin,vmax+0.1,0.2)

m = Basemap(resolution = 'l', area_thresh = 1000., 
            llcrnrlon = st_lon, urcrnrlon = ed_lon,
            llcrnrlat = st_lat, urcrnrlat = ed_lat,
            projection = 'cyl')
            # lon_0=100, lat_0=20)                     
m.drawcoastlines(color = 'black', linewidth = 1 )         # 해안선
m.drawcountries(color = 'black', linewidth = 1)          # 국경선

dlon = dlat = 10                                                               
parallels = np.arange(st_lat, ed_lat + dlat, dlat)                             
m.drawparallels(parallels, labels = [1,0,0,0], linewidth = 0.2, fontsize = 12) 
meridians = np.arange(st_lon, ed_lon + dlon, dlon)                              
m.drawmeridians(meridians, labels = [0,0,0,1], linewidth = 0.2, fontsize = 12) 
        
# x, y = m(2.8,46.5)

# # Write text on the plot at the specified coordinates
# plt.text(x, y, '-0.75', fontsize=12, color='white', ha='center', va='center')

# 그림 출력 및 저장                                        
#m.scatter(lon_eu, lat_eu, c = hwd2, s = 1, cmap = 'Reds', vmin=0, vmax=8) 
m.contourf(lon,lat, eu_mask2, levels=levels, cmap = cmap)
cb = m.colorbar(extend = 'both', pad = 0.2, location = 'right', fraction = 0.05, aspect = 50)
cb.ax.tick_params(labelsize = 12)                                              
plt.title('NDVI-'+var+' Correlation coefficient in Europe', fontsize=15) 
plt.savefig(path+'98.fig/NDVI_'+var+'_Corr_Europe.png', dpi=300)
plt.show()
plt.close()