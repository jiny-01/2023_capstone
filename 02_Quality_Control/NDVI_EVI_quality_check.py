# -*- coding: utf-8 -*-
"""
Created on Tue May 30 11:44:53 2023

@author: SUYOUNG
"""

# -*- coding: utf-8 -*-
"""
Created on Wed Sep 23 17:58:49 2020

@author: SUYOUNG
"""

import numpy as np 
import glob 
from pyhdf import SD
# from pyhdf.SD import SD, SDC

# Setting path
path    = 'D:/capstone/modis/'
outpath = path + 'output/'

file = glob.glob(path+'*.hdf')
file = [i.replace('\\','/') for i in file]

def great_circle(lon1, lat1, lon2, lat2):
    #lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
    ## lon1 & lat1 : 위성 자료의 경도 & 위도
    ## lon2 & lat2 : 지점 자료의 경도 & 위도
    
    pi = np.double(np.pi)    
    deg2rad = pi / np.double(180.)
    
    sinlat1 = np.sin(lat1 * deg2rad)
    sinlat2 = np.sin(lat2 * deg2rad)
    coslat1 = np.cos(lat1 * deg2rad)
    coslat2 = np.cos(lat2 * deg2rad)
    dlon = np.abs(lon1-lon2)
    cosdlon = np.cos(dlon * deg2rad)
        
    return 6371 * (np.arccos(sinlat1 * sinlat2 + coslat1 * coslat2 * cosdlon))
#%%
gridsize = 0.05
lat = (np.arange(1,3601,1) * gridsize) - (gridsize/2) - 90
lat = np.flip(lat)
lon = (np.arange(0,7200,1) * gridsize) + (gridsize/2) - 180
lat = np.round(lat, 3)
lon = np.round(lon, 3)

lat_2d = np.zeros((3600,7200))
lon_2d = np.zeros((3600,7200))
for i in range(0,7200): lat_2d[:,i] = lat[:]
for i in range(0,3600): lon_2d[i,:] = lon[:]


lower_left = [27, -22]
upper_right = [72, 45]

lower_left = great_circle(lon_2d, lat_2d, lower_left[1], lower_left[0])               
lower_left_minloc = np.where(lower_left == np.min(lower_left))
lat_lower_ind = lower_left_minloc[0][0]
lon_lower_ind = lower_left_minloc[1][0]

upper_right = great_circle(lon_2d, lat_2d, upper_right[1], upper_right[0])             
upper_right_minloc = np.where(upper_right == np.min(upper_right))
lat_upper_ind = upper_right_minloc[0][0]
lon_upper_ind = upper_right_minloc[1][0]

nx = 1340; ny = 900; nz = 16

cnt = 0
for i in file :
    cnt = cnt + 1
    print(str(cnt) + '/' + str(len(file)))
    
    band_hdf = SD.SD(i)
    BAND_NAME1 = 'CMG 0.05 Deg 16 days pixel reliability'
    BAND_NAME2 = 'CMG 0.05 Deg 16 days VI Quality'
    
    band_var1 = band_hdf.select(BAND_NAME1)
    band_var2 = band_hdf.select(BAND_NAME2)
                                
    pixel2      = band_var1.get()
    quality2    = band_var2.get()
    
    pixel   = pixel2[  lat_upper_ind : lat_lower_ind, lon_lower_ind : lon_upper_ind]
    quality = quality2[lat_upper_ind : lat_lower_ind, lon_lower_ind : lon_upper_ind]
    
    ## Calc binary(QC file)          
    temp2 = quality[:,:]
    temp  = temp2 / 2
    temp  = temp.astype(np.int16)

    quality_3d = np.zeros([nz,ny,nx], dtype=np.int8)

    for k in range(16):
        quality_3d[k,:,:] = temp2 - temp * 2
    
        temp2 = temp
        temp  = temp2 / 2
        temp  = temp.astype(np.int16)
    
    ## Set values
    vi_quality = quality_3d[0,:,:] + quality_3d[1,:,:] * 2
    vi_useful  = quality_3d[2,:,:] + quality_3d[3,:,:] * 2 + quality_3d[4,:,:] * 4 + quality_3d[5,:,:] * 8
    
    aerosol    = quality_3d[6,:,:] + quality_3d[7,:,:] * 2
    cloud      = quality_3d[8,:,:]
    mix_cloud     = quality_3d[10,:,:]
    
    land       = quality_3d[11,:,:] + quality_3d[12,:,:] * 2 + quality_3d[13,:,:] * 4
    
    snow_prof = quality_3d[14,:,:] 
    
    shadow = quality_3d[15,:,:]
    
    

    NDVI = 'CMG 0.05 Deg 16 days NDVI'
    EVI  = 'CMG 0.05 Deg 16 days EVI'
    
    ndvi_ori = band_hdf.select(NDVI).get()
    evi_ori  = band_hdf.select(EVI ).get()
    
    ndvi_arr = ndvi_ori[lat_upper_ind : lat_lower_ind, lon_lower_ind : lon_upper_ind]
    evi_arr  = evi_ori[ lat_upper_ind : lat_lower_ind, lon_lower_ind : lon_upper_ind]
    
    ndvi = ndvi_arr / 10000.
    evi  = evi_arr / 10000. 
    
    ## Masking Values by QC
    mask = np.zeros((ny,nx), dtype=np.int8)
    
    mask = np.where((vi_quality > 2), -1, mask)
    mask = np.where((vi_useful > 4) , -1, mask)
    mask = np.where((cloud == 1)    , -1, mask)
    mask = np.where((mix_cloud == 1), -1, mask)
    mask = np.where((land != 1)     , -1, mask)
    mask = np.where(pixel != 0      , -1, mask)
    #mask = np.where(pixel == 3       , -1, mask)
    
    outname = i.split('/')[-1].split('.')[0]
    date    = i.split('/')[-1].split('.')[1][1:]
    
    
    ndvi = np.where(mask == 0, ndvi, np.nan)
    evi  = np.where(mask == 0, evi, np.nan)
    
    ndvi = ndvi.astype(np.float32)
    evi =  evi.astype(np.float32)
    
    
    with open(outpath+outname+'_ndvi_qc_bin', 'wb') as f : 
            f.write(ndvi)
            
    with open(outpath+outname+'_evi_qc_bin', 'wb') as f : 
            f.write(evi)
    
    print(date +  ' Complete')
print('='*40)
print('Complete!!')

