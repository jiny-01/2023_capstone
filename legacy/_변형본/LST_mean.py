# -*- coding: utf-8 -*-
"""
Created on Fri Jun  2 15:59:00 2023

@author: SUYOUNG
"""

import numpy as np 
import glob 
import matplotlib.pyplot as plt
import os 
os.environ["PROJ_LIB"] = "C:/Users/SUYOUNG/anaconda3/Library/share/"
from mpl_toolkits.basemap import Basemap
import matplotlib as mpl
import datetime

path = 'D:/capstone/01.data/'
gpath = 'D:/capstone/geo/'
 
nx = 1340; ny = 900

lat = np.fromfile(gpath+'MODIS_lat.bin', dtype=np.float32).reshape(ny,nx)
lon = np.fromfile(gpath+'MODIS_lon.bin', dtype=np.float32).reshape(ny,nx)

europe = np.fromfile(gpath + 'combined_mask.bin', dtype=np.float32).reshape(ny,nx).astype(np.int8)


st_lat = 35; st_lon = -5
ed_lat = 60; ed_lon = 30

for yy in range(2003,2022) : 
    files = glob.glob(path+'07.LST/02.bin/MOD11C2_'+str(yy)+'*.bin')
    
    summer = []
    for file in files : 
        date = file.split('\\')[-1].split('_')[1]
        
        cal_date = str(datetime.datetime.strptime(date, '%Y%j').date()).replace('-','')
        mm = int(cal_date[4:6])
        
        if( mm >= 7 and mm <= 8 ) :
            summer.append(file)
        else :
           continue 
    
    temp  = np.zeros((ny,nx), dtype=np.float32)
    cnt_n = np.zeros((ny,nx), dtype=np.float32)


    for file in summer :     
        ## temp 
        data  = np.fromfile(file,  dtype=np.float32).reshape(ny,nx)
                
        mask  = data > 0        
        cnt   = np.where(mask, 1,    0)
        valid = np.where(mask, data, 0)

        cnt_n += cnt 
        temp  += valid

    temp_mean  = temp / cnt_n    
    temp_mean = np.where(europe ==1, temp_mean, 0)


    with open(path+'07.LST/03.mean/'+str(yy)+'_LST_summer_mean.bin', 'wb') as f : 
        f.write(temp_mean)
        
        
#%%
    vmin = 280; vmax = 320
    temp_mean[temp_mean == 0] = np.nan
        
    cmap = mpl.cm.jet  
    
    fig, ax = plt.subplots(figsize = (12,6))
    # ctable = plt.cm.gist_heat_r                
    levels = np.arange(vmin,vmax+1,1)
    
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
    #m.scatter(lon_eu, lat_eu, c = temp_mean, s = 1, cmap = 'Reds', vmin=0, vmax=8) 
    m.contourf(lon,lat, temp_mean, levels=levels, cmap = cmap)
    cb = m.colorbar(extend = 'both', pad = 0.2, location = 'right', fraction = 0.05, aspect = 50)
    cb.ax.tick_params(labelsize = 12)                                              
    plt.title(' Land Surface Temperature Mean Vaule in Summer ('+str(yy)+')', fontsize=15)
    plt.savefig(path+'07.LST/03.mean/fig/'+str(yy)+'_Max_temp_Mean.png', dpi=300)
    plt.show()
    plt.close()
