# -*- coding: utf-8 -*-
"""
Created on Fri Jun  2 23:55:58 2023

@author: SUYOUNG
"""

import numpy as np 
import glob 
import matplotlib.pyplot as plt
import os 
os.environ["PROJ_LIB"] = "C:/anaconda3/Library/share/"
from mpl_toolkits.basemap import Basemap
import matplotlib as mpl


path  = 'D:/capstone/01.data/02.temperature/01.Max_temp/'
path  = 'D:/capstone/01.data/02.temperature/02.ERA5/04.reproj/'
opath = 'D:/capstone/01.data/06.HWI_HWD/'
gpath = 'D:/capstone/geo/'

# path  = 'C:/Temp/t2m/temp_re/'
# opath = 'C:/Temp/t2m/hwd_hwi/'
# gpath = 'C:/Temp/geo/'

nx = 1340; ny = 900

lat = np.fromfile(gpath+'MODIS_lat.bin', dtype=np.float32).reshape(ny,nx)
lon = np.fromfile(gpath+'MODIS_lon.bin', dtype=np.float32).reshape(ny,nx)

st_lat = 35; st_lon = -10
ed_lat = 65; ed_lon = 40


# st_lat = 35; st_lon = -5
# ed_lat = 60; ed_lon = 30

# 유럽 국가 매핑 파일 로드
eu_mask = np.fromfile(gpath + 'Europe_pixel.bin', dtype=np.float32).reshape(ny, nx)
eu_temp = np.fromfile(path + '../temp_percent_90_europe_reproj.bin',
                      dtype=np.float32).reshape(ny,nx)


for yy in range(2003,2022) : 
    files = glob.glob(path+'t2m_max_'+str(yy)+'*.bin')
    
    summer = []
    for file in files : 
        # mm = int(file.split('\\')[-1].split('_')[0][4:6])
        mm = int(file.split('\\')[-1].split('_')[2][4:6])
        if( mm >= 7 and mm <= 8 ) : 
            summer.append(file)
    
    cnt = len(summer)
    hwd = np.zeros((ny,nx), dtype=np.float32)
    hwi = np.zeros((ny,nx), dtype=np.float32)
    

    for file in summer:
        data = np.fromfile(file, dtype=np.float32).reshape(ny, nx)
        data = data 
        
        mask   = data >= eu_temp
        valid  = np.where(mask, 1, 0)
        valid2 = np.where(mask, data-eu_temp, 0)
    
        hwd += valid
        hwi += valid2
    
    hwd2 = hwd / float(cnt) 
    hwi2 = hwi / float(cnt)
    

    hwd2 = np.where(eu_mask >= 0, hwd2, 0)
    hwi2 = np.where(eu_mask >= 0, hwi2, 0)
                              
    with open(opath + 'hwd/' + str(yy) + '_HWD_recalc.bin', 'wb') as f : 
        f.write(hwd2)
        
    with open(opath + 'hwi/' + str(yy) + '_HWI_recalc.bin', 'wb') as f : 
        f.write(hwi2)
    
#%% HWD ploting

    vmin = 0; vmax = 1.0
    hwd2[hwd2 == 0] = np.nan
        
    cmap = mpl.cm.jet  
    
    fig, ax = plt.subplots(figsize = (12,6))
    ctable = plt.cm.gist_heat_r                
    levels = np.arange(vmin,vmax+0.1,0.1)
    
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
    #m.scatter(lon_eu, lat_eu, c = hwd2, s = 1, cmap = 'Reds', vmin=0, vmax=8) 
    m.contourf(lon,lat, hwd2, levels=levels, cmap = ctable)
    cb = m.colorbar(extend = 'both', pad = 0.2, location = 'right', fraction = 0.05, aspect = 50)
    cb.ax.tick_params(labelsize = 12)                                              
    plt.title('Heat Wave Duration in Europe Summer ('+str(yy)+')', fontsize=15)
    plt.savefig(opath+'HWD/fig/'+str(yy)+'_HWD_recalc.png', dpi=300)
    plt.show()
    plt.close()
    
    #%%
    vmin = 0; vmax = 3
    
    hwi2[hwi2 == 0] = np.nan

    fig, ax = plt.subplots(figsize = (12,6))
    ctable = plt.cm.gist_heat_r                                      
    levels = np.arange(vmin,vmax+0.5,0.5)
    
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
    #m.scatter(lon_eu, lat_eu, c = hwi2_eu, s = 1, cmap = 'Reds') 
    m.contourf(lon,lat, hwi2, levels=levels, cmap = ctable, extend='max')
    cb = m.colorbar(extend = 'both', pad = 0.2, location = 'right', fraction = 0.05, aspect = 50)
    cb.ax.tick_params(labelsize = 12)                                              
    plt.title('Heat Wave Index in Europe Summer ('+str(yy)+')', fontsize=15)
    plt.savefig(opath+'HWI/fig/'+str(yy)+'_HWI_recalc.png', dpi=300)
    plt.show()
    plt.close()