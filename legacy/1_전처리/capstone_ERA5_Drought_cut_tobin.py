#%% 라이브러리
import pandas as pd
import numpy as np
import glob
from datetime import timedelta, time
import datetime as dt
import datetime as dt
import xarray as xr

#%% path
ipath = 'C:/Users/John/Desktop/Capstone/Data/ERA_drt/'          ###ERA5 Drought 자료 디렉토리! 꼭 ERA5 DRT 자료만 넣기
opath = 'C:/Users/John/Desktop/Capstone/Data/ERA_drt_bin/'      ###ERA5 Drought 아웃풋(bin) 자료 디렉토리!

#%% Drought Code : ERA5  

fn = glob.glob(ipath + '*.nc')

# set the latitude and longitude boundaries of the region of interest
latmin = 27.0
latmax = 72.0
lonmin = 0;  lonmin2 = 338
lonmax = 45; lonmax2 = 360

for i in fn :    
    drt_file = xr.open_dataset(i)
    
    for i in range(len(drt_file['time'])):
        drt_time = drt_file['time'][i].values
        drt_time= pd.to_datetime(str(drt_time))
        t = dt.datetime.strftime(drt_time, '%Y%m%d')

        ds1 = drt_file.sel(latitude=slice(latmax, latmin), longitude=slice(lonmin, lonmax))
        ds2 = drt_file.sel(latitude=slice(latmax, latmin), longitude=slice(lonmin2, lonmax2))
    
        ds1 = np.array(ds1['dc']); ds2 = np.array(ds2['dc'])
        drt_arr = np.concatenate((ds2,ds1), axis = 2)
    
    
        drt_arr.tofile(opath + t + '_Drought_Code.bin')
        print(t +' : DRT! saved as binary file.')
    