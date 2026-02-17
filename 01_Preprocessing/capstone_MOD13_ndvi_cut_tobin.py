#%% 라이브러리
from pyhdf.SD import SD, SDC
import numpy as np
import matplotlib.pyplot as plt
import glob, os, sys

#%% 자료 내 위치 찾기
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

#%% 위경도 생산 및 필요한 지점 설정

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


#%% 파일 경로 및 자료 읽기
path = 'C:/Users/John/Desktop/Capstone/'                       ### 파일 인풋 경로 ###
outpath = 'C:/Users/John/Desktop/Capstone/MODIS_bin/'          ### 파일 아웃풋 경로 ###  
 
fn = glob.glob(path + 'MOD13C1*.hdf')
fn.sort()

for i in fn:
    jdate = i.split('\\')[-1].split('A')[-1].split('.')[0]
    
    file = SD(i, SDC.READ)
    datasets_dic = file.datasets()
    
    sds_obj = file.select(0)
    sds_obj = file.select('CMG 0.05 Deg 16 days NDVI')
    data = sds_obj.get()

    attr = sds_obj.attributes(0)
    scale_factor = attr['scale_factor']
    offset = attr['add_offset']
    fillvalue = attr['_FillValue']

    ndvi = (data - offset)/scale_factor
    ndvi = np.where(data == fillvalue, np.nan, ndvi)
    ndvi = np.where(ndvi < 0, np.nan, ndvi)

    cut_ndvi = ndvi[lat_upper_ind : lat_lower_ind, lon_lower_ind : lon_upper_ind]
    cut_lat = lat[lat_upper_ind : lat_lower_ind]
    cut_lon = lon[lon_lower_ind : lon_upper_ind]
    
    cut_ndvi = np.float32(cut_ndvi)
    # cut_ndvi 배열을 이진 파일로 저장
    with open(outpath + jdate + '_ndvi.bin', 'wb') as f:
        f.write(cut_ndvi.tobytes())

    print(jdate +' saved as binary file.')

