#%%라이브러리 설치
#conda install -c conda-forge pyhdf
#pip install matplotlib
#pip install basemap
#pip install basemap-data-hires

#%% 라이브러리 
from pyhdf.SD import SD, SDC
import numpy as np
import matplotlib.pyplot as plt
import glob, os, sys
from mpl_toolkits.basemap import Basemap

#%% 적용할 년도 선택
target_year = "2007"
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

lower_left = [45, -22]
upper_right = [72, 27]

lower_left = great_circle(lon_2d, lat_2d, lower_left[1], lower_left[0])               
lower_left_minloc = np.where(lower_left == np.min(lower_left))
lat_lower_ind = lower_left_minloc[0][0]
lon_lower_ind = lower_left_minloc[1][0]

upper_right = great_circle(lon_2d, lat_2d, upper_right[1], upper_right[0])             
upper_right_minloc = np.where(upper_right == np.min(upper_right))
lat_upper_ind = upper_right_minloc[0][0]
lon_upper_ind = upper_right_minloc[1][0]



#%% 파일 경로 및 자료 읽기
path = f'C:/temp/modis/{target_year}/'
fn = glob.glob(path + f'MOD13C1.A{target_year}*.hdf')[0]
fn.sort()

for i in fn :
    filename = os.path.basename(i)

    # 파일명에서 날짜 추출
    date = i.split('\\')[-1].split('.')[1][-3:]
    print(f"Processing: {target_year} / Day {date}")
    ndvi_file = i

    # ndvi_file_2007 = glob.glob(path +'MOD13C1.A2007'+date+'*.hdf')[0]  ## 2022년도 NDVI 파일 명

    #%% NDVI 데이터 읽기 및 물리량 변환
    file = SD(i, SDC.READ)
    sds_obj = file.select(0) # 첫 번째 데이터셋 선택
    data = sds_obj.get()

    attr = sds_obj.attributes(0)
    scale = attr['scale_factor']; offset = attr['add_offset']; fv = attr['_FillValue']

    # [수정] 변수명을 일반화하여 연도와 상관없이 동작하게 함
    ndvi = (data - offset) / scale
    ndvi = np.where((data == fv) | (ndvi < 0), np.nan, ndvi)

    #%%자료 자르기
    cut_ndvi = ndvi[lat_upper_ind : lat_lower_ind, lon_lower_ind : lon_upper_ind]
    cut_lat = lat[lat_upper_ind : lat_lower_ind]
    cut_lon = lon[lon_lower_ind : lon_upper_ind]
    
    #%% 지도 그리기
    fig = plt.figure()
    map = Basemap(projection='cyl',llcrnrlat= np.min(cut_lat), urcrnrlat= np.max(cut_lat),\
                      resolution='h',  llcrnrlon= np.min(cut_lon), urcrnrlon= np.max(cut_lon))
    
    map.drawcoastlines()
    map.drawcountries(linewidth=0.5, color='k')
    map.drawparallels(np.arange(np.floor(np.min(lat)), np.ceil(np.max(lat)), 5), labels=[1, 0, 0, 0], fontsize=7)
    map.drawmeridians(np.arange(np.floor(np.min(lon)), np.ceil(np.max(lon)), 10), labels=[0, 0, 0, 1], fontsize=7)
    map.imshow(cut_ndvi, interpolation='nearest', origin='upper',cmap=plt.get_cmap('jet'), vmin=0, vmax=0.3)
    
    map.colorbar()

    plt.savefig(f'{path}{date}_ndvi_{target_year}.png', dpi=300)
    plt.show()
    plt.close()

    #print(date)
    
    
    #%% binary file 저장
    bin_name = f'{path}{date}_ndvi_{target_year}.bin'
    cut_ndvi.tofile(bin_name)
print("모든 작업이 완료되었습니다.")