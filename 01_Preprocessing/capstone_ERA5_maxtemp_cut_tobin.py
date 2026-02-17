#%% 라이브러리
import pandas as pd
import numpy as np
import glob
from datetime import timedelta, time
import datetime as dt
import datetime as dt
import xarray as xr

#%% path
ipath = 'C:/Users/John/Desktop/Capstone/Data/ERA_temp/'          ###ERA5 temperature 자료 디렉토리! 꼭 ERA5 temp 자료만 넣기
opath = 'C:/Users/John/Desktop/Capstone/Data/ERA_temp_bin/'      ###ERA5 temperature 아웃풋(bin) 자료 디렉토리!
#%% Temperature : ERA5

fn = glob.glob(ipath + '*.nc')
 
for i in fn :    
    temp_file = xr.open_dataset(i)
    print(temp_file)
    # Cut the data to a specific area
    lat_range = slice(27, 72) # set latitude range
    lon_range = slice(-22, 45) # set longitude range
    
    temp_roi = temp_file.sel(lat=lat_range, lon=lon_range)
    
    temp_lat = temp_roi['lat']
    temp_lon = temp_roi['lon']
    
    
    for i in range(len(temp_roi['time'])) :
        temp_time = temp_roi['time'][i].values
        temp_time= pd.to_datetime(str(temp_time)) 
        t = dt.datetime.strftime(temp_time, '%Y%m%d')
        temp_arr = np.array(temp_roi['t2m'][i], dtype = np.float32)
        
        temp_arr = np.flip(temp_arr, axis=0)
        
        temp_arr.tofile(opath + t + '_Max_temperature.bin')
        print(t +' : TEMP! saved as binary file.')

