# -*- coding: utf-8 -*-
"""
Created on Thu May 25 17:04:19 2023

@author: SUYOUNG
"""

import numpy as np 
import glob 
import matplotlib.pyplot as plt
import os 
os.environ["PROJ_LIB"] = "C:/anaconda3/Library/share/"
from mpl_toolkits.basemap import Basemap
import matplotlib as mpl


path  = 'C:/Temp/t2m/temp_re/'
opath = 'C:/Temp/t2m/hwd_hwi/'
gpath = 'C:/Temp/geo/'

nx = 1340; ny = 900

lat = np.fromfile(gpath+'MODIS_lat.bin', dtype=np.float32).reshape(ny,nx)
lon = np.fromfile(gpath+'MODIS_lon.bin', dtype=np.float32).reshape(ny,nx)
# st_lon = lon.min() ; ed_lon = lon.max()
# st_lat = lat.min() ; ed_lat = lat.max()
st_lat = 27; st_lon = -22
ed_lat = 72; ed_lon = 45

# 유럽 국가 매핑 파일 로드
eu_mask = np.fromfile('C:/Temp/t2m/Europe_pixel.bin', dtype=np.float32).reshape(ny, nx)

# 원하는 국가들의 숫자 리스트
desired_numbers = [11, 12, 16, 19, 32, 37]

# 원하는 국가들을 마스킹
masked_eu_mask = np.zeros_like(eu_mask)
for number in desired_numbers:
    masked_eu_mask[eu_mask == number] = 1

# 마스킹된 유럽 국가 매핑 파일 저장
masked_eu_mask.tofile('C:/Temp/t2m/combined_mask.bin')

# 마스킹된 유럽 국가 매핑 파일 로드
masked_eu_mask = np.fromfile('C:/Temp/t2m/combined_mask.bin', dtype=np.float32).reshape(ny, nx)

lon_eu = lon[masked_eu_mask == 1]
lat_eu = lat[masked_eu_mask == 1]

for yy in range(2003,2007) : 
    files = glob.glob(path+str(yy)+'*t.bin')
    
    summer = []
    for file in files : 
        mm = int(file.split('\\')[-1].split('_')[0][4:6])
        if( mm >= 6 and mm <= 8 ) : 
            summer.append(file)
    
    cnt = len(summer)
    hwd = np.zeros((ny,nx), dtype=np.float32)
    hwi = np.zeros((ny,nx), dtype=np.float32)
    
    # 국가별 빼는 값 설정
    country_values = {
        12: 30, #germany
        11: 33, #france
        19: 32, #italy
        16: 30, #hungary
        37: 34, #spain
        32: 30  #portugal
    }

    for file in summer:
        data = np.fromfile(file, dtype=np.float32).reshape(ny, nx)
        data = data - 273.0
    
        hwd_country = np.zeros((ny, nx), dtype=np.float32)
        hwi_country = np.zeros((ny, nx), dtype=np.float32)
    
        for country, value in country_values.items():
            mask = data >= value
            valid = np.where(mask, 1, 0)
            valid2 = np.where(mask, data - value, 0)
        
            hwd_country += valid
            hwi_country += valid2
    
        hwd += hwd_country
        hwi += hwi_country
    
    hwd2 = hwd / cnt 
    hwi2 = hwi / hwd
    
    hwd2_eu = hwd2[masked_eu_mask == 1]
    hwi2_eu = hwi2[masked_eu_mask == 1]
    
    with open(opath + 'hwd/' + str(yy) + '_HWD.bin', 'wb') as f : 
        f.write(hwd2)
        
    with open(opath + 'hwi/' + str(yy) + '_HWI.bin', 'wb') as f : 
        f.write(hwi2)
    
#%% HWD ploting
    hwd2[hwd2 == 0] = np.nan
        
    cmap = mpl.cm.jet  
    
    fig, ax = plt.subplots(figsize = (12,6))
    ctable = plt.cm.jet                                          
    levels = np.arange(0,1.1,0.1)
    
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
            
    # 그림 출력 및 저장                                        
    m.scatter(lon_eu, lat_eu, c = hwd2_eu, s = 1, cmap = ctable) 
    #m.contourf(lon, lat, hwi2, levels=levels, cmap = ctable)
    cb = m.colorbar(extend = 'both', pad = 0.2, location = 'right', fraction = 0.05, aspect = 50)
    cb.ax.tick_params(labelsize = 12)                                              
    plt.title(str(yy) + ' HWD', fontsize=15)
    plt.savefig(path+str(yy)+'_HWD.png', dpi=300)
    plt.show()
    plt.close()
    
    #%%
    vmin = 0; vmax = 12
    
    hwi2[hwi2 == 0] = np.nan

    fig, ax = plt.subplots(figsize = (12,6))
    ctable = plt.cm.jet                                          
    levels = np.arange(vmin,vmax,1)
    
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
            
    # 그림 출력 및 저장                                        
    m.scatter(lon_eu, lat_eu, c = hwi2_eu, s = 1, cmap = ctable) 
    #m.contourf(lon, lat, hwi2, levels=levels, cmap = ctable)
    cb = m.colorbar(extend = 'both', pad = 0.2, location = 'right', fraction = 0.05, aspect = 50)
    cb.ax.tick_params(labelsize = 12)                                              
    plt.title(str(yy) + ' HWI', fontsize=15)
    plt.savefig(path+str(yy)+'_HWI.png', dpi=300)
    plt.show()
    plt.close()