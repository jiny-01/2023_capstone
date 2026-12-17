import netCDF4
from netCDF4 import Dataset 
import numpy as np 
from datetime import datetime, timedelta
import glob, os

path = 'D:/capstone/ECMWF/'

data = Dataset(path + "adaptor.mars.internal-1685080899.1344357-4670-1-4a5216a9-3f8f-4878-a168-e0826ede6468.nc", mode='r')


key = list(data.variables.keys())

# extract select variables
temp = data.variables[key[3]]

#calcurate the time (yyyy_mm_dd)
time = data.variables['time']
t=netCDF4.num2date(np.array(time), time.units, 'gregorian')
#calendar = time.calendar : if is not operate this line

'''
time = temp.shape[0] ; nx = temp.shape[1] ; ny = temp.shape[2]
fv = temp._FillValue ; 
'''    
for j in range(temp.shape[0]):
    date = t[j].strftime("%Y%m%d%H")
    day  = date[0:8]
    time = date[8:]
    temp2 = temp[j,:,:]
    # write binary file
    #f = open(path+key[3]+'_'+day+'_'+time+'.bin', 'wb')
    f = open(path++key[3]+'_'+day+'.bin', 'wb')
    f.write(temp2)
    f.close()
    print(date) 
    
data.close()