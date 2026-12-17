# -*- coding: utf-8 -*-
"""
Created on Thu Jun  1 17:22:14 2023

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
    files = glob.glob(path+'05.NDVI_EVI_QC/MOD13C1_'+str(yy)+'*ndvi_qc.bin')
    
    summer = []
    for file in files : 
        date = file.split('\\')[-1].split('_')[1]
        
        cal_date = str(datetime.datetime.strptime(date, '%Y%j').date()).replace('-','')
        mm = int(cal_date[4:6])
        
        if( mm >= 7 and mm <= 8 ) :
            summer.append(file)
        else :
           continue 
    
    ndvi  = np.zeros((ny,nx), dtype=np.float32)
    cnt_n = np.zeros((ny,nx), dtype=np.float32)

    evi   = np.zeros((ny,nx), dtype=np.float32)
    cnt_e = np.zeros((ny,nx), dtype=np.float32)

    for file in summer :     
        ## NDVI 
        data  = np.fromfile(file,  dtype=np.float32).reshape(ny,nx)
                
        mask  = data > 0        
        cnt   = np.where(mask, 1,    0)
        valid = np.where(mask, data, 0)

        cnt_n += cnt 
        ndvi  += valid
        
        ## EVI        
        file2 = file.replace('ndvi', 'evi')
        data2 = np.fromfile(file2, dtype=np.float32).reshape(ny,nx)

        mask2 = data2 > 0 
        cnt2   = np.where(mask2, 1,    0)
        valid2 = np.where(mask2, data2, 0)

        cnt_e += cnt2
        evi  += valid2

    ndvi_mean  = ndvi / cnt_n 
    evi_mean   = evi /  cnt_e 
    
    ndvi_mean = np.where(europe ==1, ndvi_mean, 0)
    evi_mean  = np.where(europe ==1, ndvi_mean, 0)

    with open(path+'05.NDVI_EVI_QC/mean/ndvi/'+str(yy)+'_NDVI_summer_mean.bin', 'wb') as f : 
        f.write(ndvi_mean)
        
    with open(path+'05.NDVI_EVI_QC/mean/evi/'+str(yy)+'_EVI_summer_mean.bin', 'wb') as f : 
        f.write(evi_mean)
        
        
#%%
    vmin = 0; vmax = 1
    ndvi_mean[ndvi_mean == 0] = np.nan
        
    cmap = mpl.cm.jet  
    
    fig, ax = plt.subplots(figsize = (12,6))
    # ctable = plt.cm.gist_heat_r                
    levels = np.arange(vmin,vmax+0.05,0.05)
    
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
    #m.scatter(lon_eu, lat_eu, c = ndvi_mean, s = 1, cmap = 'Reds', vmin=0, vmax=8) 
    m.contourf(lon,lat, ndvi_mean, levels=levels, cmap = cmap)
    cb = m.colorbar(extend = 'both', pad = 0.2, location = 'right', fraction = 0.05, aspect = 50)
    cb.ax.tick_params(labelsize = 12)                                              
    plt.title(' NDVI Mean Vaule in Summer ('+str(yy)+')', fontsize=15)
    plt.savefig(path+'05.NDVI_EVI_QC/mean/ndvi/fig/'+str(yy)+'_NDVI_Mean.png', dpi=300)
    plt.show()
    plt.close()
    
#%%
    vmin = 0; vmax = 1
    evi_mean[evi_mean == 0] = np.nan
        
    cmap = mpl.cm.jet  
    
    fig, ax = plt.subplots(figsize = (12,6))
    # ctable = plt.cm.gist_heat_r                
    levels = np.arange(vmin,vmax+0.05,0.05)
    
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
    #m.scatter(lon_eu, lat_eu, c = evi_mean, s = 1, cmap = 'Reds', vmin=0, vmax=8) 
    m.contourf(lon,lat, evi_mean, levels=levels, cmap = cmap)
    cb = m.colorbar(extend = 'both', pad = 0.2, location = 'right', fraction = 0.05, aspect = 50)
    cb.ax.tick_params(labelsize = 12)                                              
    plt.title(' EVI Mean Vaule in Summer ('+str(yy)+')', fontsize=15)
    plt.savefig(path+'05.NDVI_EVI_QC/mean/evi/fig/'+str(yy)+'_EVI_mean.png', dpi=300)
    plt.show()
    plt.close()
