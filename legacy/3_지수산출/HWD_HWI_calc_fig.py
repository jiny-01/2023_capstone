# -*- coding: utf-8 -*-
"""
Created on Thu May 25 17:04:19 2023

@author: SUYOUNG
"""

import numpy as np 
import glob 
import matplotlib.pyplot as plt
import os 
os.environ["PROJ_LIB"] = "C:/Users/SUYOUNG/anaconda3/Library/share/"
from mpl_toolkits.basemap import Basemap
import matplotlib as mpl


path  = 'D:/capstone/output/temperature/'
opath = 'D:/capstone/output/'
gpath = 'D:/capstone/geo/'

nx = 1340; ny = 900

lat = np.fromfile(gpath+'MODIS_lat.bin', dtype=np.float32).reshape(ny,nx)
lon = np.fromfile(gpath+'MODIS_lon.bin', dtype=np.float32).reshape(ny,nx)
# st_lon = lon.min() ; ed_lon = lon.max()
# st_lat = lat.min() ; ed_lat = lat.max()
st_lat = 27; st_lon = -22
ed_lat = 72; ed_lon = 45
 
for yy in range(2015,2018) : 
    files = glob.glob(path+str(yy)+'*.bin')
    
    summer = []
    for file in files : 
        mm = int(file.split('\\')[-1].split('_')[0][4:6])
        if( mm >= 6 and mm <= 8 ) : 
            summer.append(file)
    
    cnt = len(summer)
    hwd = np.zeros((ny,nx), dtype=np.int8)
    hwi = np.zeros((ny,nx), dtype=np.float32)
    
    for file in summer : 
        data = np.fromfile(file, dtype=np.float32).reshape(ny,nx)
        data = data - 273.0
        
        valid  = np.where(data >= 33, 1, 0)
        valid2 = np.where(data >= 33, data-33, 0)
        
        hwd += valid
        hwi += valid2 
        
    hwd2 = hwd / cnt 
    hwi2 = hwi / hwd
    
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
    m.scatter(lon, lat, c = hwd2, s = 1, cmap = ctable) 
    #m.contourf(lon, lat, hwi2, levels=levels, cmap = ctable)
    cb = m.colorbar(extend = 'both', pad = 0.2, location = 'right', fraction = 0.05, aspect = 50)
    cb.ax.tick_params(labelsize = 12)                                              
    plt.tight_layout()           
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
    m.scatter(lon, lat, c = hwi2, s = 1, cmap = ctable) 
    #m.contourf(lon, lat, hwi2, levels=levels, cmap = ctable)
    cb = m.colorbar(extend = 'both', pad = 0.2, location = 'right', fraction = 0.05, aspect = 50)
    cb.ax.tick_params(labelsize = 12)                                              
    plt.tight_layout()           
    plt.title(str(yy) + ' HWI', fontsize=15)
    plt.savefig(path+str(yy)+'_HWI.png', dpi=300)
    plt.show()
    plt.close()