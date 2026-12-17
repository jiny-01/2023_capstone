# -*- coding: utf-8 -*-
"""
Created on Fri Jun  2 17:25:02 2023

@author: SUYOUNG
"""

import numpy as np
import matplotlib.pyplot as plt
import glob
import scipy
import pandas as pd 
from sklearn.metrics import mean_squared_error
from math import sqrt

path = 'D:/capstone/01.data/'
df = pd.read_csv(path+'Europe_summer_mean_all_area.csv')

ndvi = np.array(df['NDVI'])
temp = np.array(df['max_temp'])
drou = np.array(df['drought'])
prec = np.array(df['precipitaion'])
evi  = np.array(df['EVI'])
hwi  = np.array(df['HWI'])
hwd  = np.array(df['HWD'])
lst  = np.array(df['LST'])

xyrange = [[ndvi.min(), ndvi.max()],[drou.min(), drou.max()]]

xmin  = 0; xmax= 1
ymin =  0; ymax= 1200

flagx = 'NDVI mean value in summer'
flagy = 'Drought code mean value in summer'

m, b = np.polyfit(ndvi, drou, 1)

r_matrix=np.corrcoef(ndvi, drou)
r=r_matrix[0,1]
strR=str(r.round(3))
rmse = sqrt(mean_squared_error(ndvi, drou))
strRmse=str(round(rmse,3))
bias=(ndvi - drou).mean()
strBias=str(round(bias,3))
strCount=str(len(drou))

#plot
bins = 300
thresh = 10

hh, locx, locy = np.histogram2d(ndvi, drou, range=xyrange, bins=bins)
posx = np.digitize(ndvi, locx)
posy = np.digitize(drou, locy)

ind = (posx > 0) & (posx <= bins) & (posy > 0) & (posy <= bins)
hhsub = hh[posx[ind] - 1, posy[ind] - 1]
ndvi  = ndvi[ind][hhsub < thresh]
drou = drou[ind][hhsub < thresh]
hh[hh < thresh] = np.nan


# Setting figure 
fig = plt.figure()
ax = fig.add_subplot(111)

plt.imshow(np.flipud(hh.T),cmap='jet',extent=np.array(xyrange).flatten(), 
            vmin= 0, vmax = 100, interpolation='none', origin='upper')

#plt.plot([xmin,xmax], [xmin*m+b, xmax*m+b], color='r', linestyle='--', linewidth=0.8) # Poly-fit line 


plt.xlabel(flagx)
plt.ylabel(flagy) 

plt.xlim(xmin, xmax)
plt.ylim(ymin, ymax)

#axis equal 
ax.set_aspect(1.0/ax.get_data_ratio(), adjustable='box')

#plt.xticks(np.arange(xmin, xmax+1 ,step = 5))
#plt.yticks(np.arange(ymin, ymax+1 ,step = 10))

plt.text(xmin+0.1, ymax-100,  'R:'+strR, fontsize=10)
# plt.text(xmin+0.1, ymax-180, 'RMSE:'+strRmse, fontsize=10)
# plt.text(xmin+0.1, ymax-260, 'Bias:'+strBias, fontsize=10)
plt.text(xmin+0.1, ymax-180, 'Count:'+strCount, fontsize=10)

plt.grid(True)
plt.rc('grid', linestyle = ':')

plt.colorbar(label = 'count');

#plt.axis(optin = 'square')
#plt.text(3,25, 'R:'+strR, fontsize=11)

plt.savefig(path+'98.fig/max_drou_ndvi_summer_density..png', dpi=300)
plt.show()
plt.close()