import numpy as np
import matplotlib.pyplot as plt
import glob
import scipy
import pandas as pd 

#path_trn
path = 'D:/capstone/01.data/'
temp_path = path + '02.temperature/02.ERA5/05.mean/'
drou_path = path + '03.drought/02.mean/'
prec_path = path + '04.precipitation/02.mean/'
ndvi_path = path + '05.NDVI_EVI_QC/mean/ndvi/'
evi_path  = path + '05.NDVI_EVI_QC/mean/evi/'
hwi_path  = path + '06.HWI_HWD/HWI/'
hwd_path  = path + '06.HWI_HWD/HWD/'
lst_path  = path + '07.LST/03.mean/'

# 유럽 국가 매핑 파일 로드
gpath = 'D:/capstone/geo/'
nx = 1340; ny = 900
eu_mask = np.fromfile(gpath + 'Europe_pixel.bin', dtype=np.float32).reshape(ny, nx)

files = glob.glob(temp_path+'*.bin')

temp = []; drou = []; prec = []; ndvi = []
evi  = []; hwi  = []; hwd =  []; lst  = [] 
date = []; area = [];

for i in files :

    yy = i.split('\\')[-1].split('_')[0]
    
    temp_data = np.fromfile(i, dtype = 'float32')
    drou_data = np.fromfile(drou_path+yy+'_drought_summer_mean.bin',       dtype = 'float32')
    prec_data = np.fromfile(prec_path+yy+'_precipitation_summer_mean.bin', dtype = 'float32')
    ndvi_data = np.fromfile(ndvi_path+yy+'_NDVI_summer_mean.bin',          dtype = 'float32')
    evi_data  = np.fromfile(evi_path+ yy+'_EVI_summer_mean.bin',           dtype = 'float32')
    hwi_data  = np.fromfile(hwi_path+ yy+'_HWI_recalc.bin',                dtype = 'float32')
    hwd_data  = np.fromfile(hwd_path+ yy+'_HWD_recalc.bin',                dtype = 'float32')
    lst_data  = np.fromfile(lst_path+ yy+'_LST_summer_mean.bin',           dtype = 'float32')
    
    temp.extend(temp_data)
    drou.extend(drou_data)
    prec.extend(prec_data)
    ndvi.extend(ndvi_data)
    evi.extend(  evi_data)
    hwi.extend(  hwi_data)
    hwd.extend(  hwd_data)
    lst.extend(  lst_data)

    area.extend(  eu_mask)
    
    k = [yy]*900*1340
    date.extend(k)  

t_date = np.array(date)    
t_temp = np.array(temp)
t_drou = np.array(drou)
t_prec = np.array(prec)
t_ndvi = np.array(ndvi)
t_evi  = np.array( evi)
t_hwi  = np.array( hwi)
t_hwd  = np.array( hwd)
t_lst  = np.array( lst)
t_area = np.array(area)

print(len(temp), len(drou), len(prec), len(ndvi))
print(len(evi),  len(hwi),  len(hwd),  len(lst))
print('Finish reading files')

#%%
index = ((t_temp > 0) & (t_drou > 0) & (t_prec > 0) & (t_ndvi > 0) & (t_lst > 0) 
         & (t_hwi > 0) & (t_hwd > 0))
indexRemove = np.where(np.logical_not((index)))

t_date  = np.delete(t_date, indexRemove)
t_temp  = np.delete(t_temp, indexRemove)
t_drou  = np.delete(t_drou, indexRemove)
t_prec  = np.delete(t_prec, indexRemove)
t_ndvi  = np.delete(t_ndvi, indexRemove)
t_evi   = np.delete(t_evi,  indexRemove)
t_hwi   = np.delete(t_hwi,  indexRemove)
t_hwd   = np.delete(t_hwd,  indexRemove)
t_lst   = np.delete(t_lst,  indexRemove)
t_area  = np.delete(t_area,  indexRemove)

#%%
ix = np.arange(1, len(t_temp)+1, 1)
df_t = pd.DataFrame(columns = ['year','area','NDVI','max_temp', 'drought', 'precipitaion', 
                               'EVI', 'HWI', 'HWD', 'LST'])    
    
df_t['year'        ]   = pd.Series(index = ix, data=t_date)
df_t['area'        ]   = pd.Series(index = ix, data=t_area)
df_t['max_temp'    ]   = pd.Series(index = ix, data=t_temp)
df_t['drought'     ]   = pd.Series(index = ix, data=t_drou)
df_t['precipitaion']   = pd.Series(index = ix, data=t_prec)
df_t['NDVI'        ]   = pd.Series(index = ix, data=t_ndvi)
df_t['EVI'         ]   = pd.Series(index = ix, data=t_evi )
df_t['HWI'         ]   = pd.Series(index = ix, data=t_hwi )
df_t['HWD'         ]   = pd.Series(index = ix, data=t_hwd )
df_t['LST'         ]   = pd.Series(index = ix, data=t_lst )

# tt2 = (df_t['sic'] >= 0.15) & (df_t['ta'] >= 0) & (df_t['tab'] >= 0 ) & \
#       (df_t['sia'] > 0 ) & (df_t['tpw'] >= 0)  #& (df_t['ist'] < 271.5) # & (df_t['tpw'] < 21.4)
      
# df_t_all = df_t[tt2]
df_t.to_csv(path+'Europe_summer_mean_all_area_recalc_heat.csv', index = False, sep = ',')

#%%
# xyrange = [[t_tpw.min(),t_tpw.max()],[t_diff.min(),t_diff.max()]]

# from sklearn.metrics import mean_squared_error
# from math import sqrt

# m, b = np.polyfit(t_tpw, t_diff, 1)

# r_matrix=np.corrcoef(t_tpw, t_diff)
# r=r_matrix[0,1]
# strR=str(r.round(4))
# rmse = sqrt(mean_squared_error(t_tpw, t_diff))
# strRmse=str(round(rmse,4))
# bias=(t_tpw - t_diff).mean()
# strBias=str(round(bias,4))
# strCount=str(len(t_diff))

# #plot
# bins = 300
# thresh = 40

# hh, locx, locy = np.histogram2d(t_tpw, t_diff, range=xyrange, bins=bins)
# posx = np.digitize(t_tpw, locx)
# posy = np.digitize(t_diff, locy)

# ind = (posx > 0) & (posx <= bins) & (posy > 0) & (posy <= bins)
# hhsub = hh[posx[ind] - 1, posy[ind] - 1]
# t_tpw  = t_tpw[ind][hhsub < thresh]
# t_diff = t_diff[ind][hhsub < thresh]
# hh[hh < thresh] = np.nan


# # Setting figure 
# fig = plt.figure()
# ax = fig.add_subplot(111)

# plt.imshow(np.flipud(hh.T),cmap='jet',extent=np.array(xyrange).flatten(), 
#            vmin= 0, vmax = 1000, interpolation='none', origin='upper')

# #plt.plot([xmin,xmax], [xmin*m+b, xmax*m+b], color='r', linestyle='--', linewidth=0.8) # Poly-fit line 

# plt.xlabel(flagx)
# plt.ylabel(flagy) 

# plt.xlim(xmin, xmax)
# plt.ylim(ymin, ymax)

# #axis equal 
# ax.set_aspect(1.0/ax.get_data_ratio(), adjustable='box')

# #plt.xticks(np.arange(xmin, xmax+1 ,step = 5))
# #plt.yticks(np.arange(ymin, ymax+1 ,step = 10))

# plt.text(xmin+2, ymax-3,  'R:'+strR, fontsize=10)
# plt.text(xmin+2, ymax-6, 'RMSE:'+strRmse, fontsize=10)
# plt.text(xmin+2, ymax-9, 'Bias:'+strBias, fontsize=10)
# plt.text(xmin+2, ymax-12, 'Count:'+strCount, fontsize=10)

# plt.grid(True)
# plt.rc('grid', linestyle = ':')

# plt.colorbar(label = 'count');

# #plt.axis(optin = 'square')
# #plt.text(3,25, 'R:'+strR, fontsize=11)

# plt.savefig(fig_path+'Ta-IST_TP(ERA5)_density(binary)_v2.png', dpi=300)






