import numpy as np
import glob 

path = 'C:/Users/82103/Desktop/pre/'
opath ='C:/Users/82103/Desktop/pre_re/'
files = glob.glob(path+'tp*.bin') ## 가뭄과 temp 경로로 각각 run! 

mx = 1340; my = 900 
ex = 269;  ey = 181

indx = np.fromfile(path+'ECMWF_to_MODIS_indx.bin', dtype=np.int16).reshape(my,mx)
indy = np.fromfile(path+'ECMWF_to_MODIS_indy.bin', dtype=np.int16).reshape(my,mx)

for file in files : 
    fname = file.split('\\')[-1].split('.')[0]
    data = np.fromfile(file, dtype=np.float32).reshape(ey,ex)
    
    reproj = np.empty((my,mx),dtype=np.float32)
    reproj[:,:] = data[indy[:,:], indx[:,:]]
    
    # for j in range(my) : 
    #     for i in range(mx) : 
    #         reproj[j,i] = data[indy[j,i], indx[j,i]]
            
    with open(opath+fname+'_reproj_v2.bin', 'wb') as f : ## output 경로 설정! 
        f.write(reproj)

    print('Complete! ',fname)
    