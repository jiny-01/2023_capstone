# -*- coding: utf-8 -*-
"""
Created on Wed Jun  7 13:55:24 2023

@author: SUYOUNG
"""

import seaborn as sns
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 

path = 'D:/capstone/01.data/'
df = pd.read_csv(path+'Europe_summer_mean_all_area_recalc_heat.csv')

f = open('D:/capstone/geo/Europe.txt', 'r')
lines = f.readlines()

desired_numbers = np.arange(1,54,1)
df_all = pd.DataFrame(columns=['Country', 'LST', 'drou', 'prec', 'temp', 'HWI', 'HWD'])

for i in range(len(desired_numbers)) : 
    t1 = df['area'] == desired_numbers[i] 
    df_temp2 = df[t1]
    #name = country[i]
    name = lines[i].split('\n')[0]
    
    df_temp = pd.DataFrame()
    df_temp['NDVI']    = df_temp2.groupby('year')['NDVI'].mean()
    df_temp['LST']     = df_temp2.groupby('year')['LST'].mean()
    df_temp['drought'] = df_temp2.groupby('year')['drought'].mean()
    df_temp['precipitaion'] = df_temp2.groupby('year')['precipitaion'].mean()
    df_temp['max_temp'] = df_temp2.groupby('year')['max_temp'].mean()
    df_temp['HWI'] = df_temp2.groupby('year')['HWI'].mean()
    df_temp['HWD'] = df_temp2.groupby('year')['HWD'].mean()

    # 각 지수를 정규화
    ndvi_nor = (df_temp['NDVI'] - df_temp['NDVI'].min()) / (df_temp['NDVI'].max() - df_temp['NDVI'].min())
    LST_nor  = (df_temp['LST'] - df_temp['LST'].min()) / (df_temp['LST'].max() - df_temp['LST'].min())
    drou_nor = (df_temp['drought'] - df_temp['drought'].min()) / (df_temp['drought'].max() - df_temp['drought'].min())
    prec_nor = (df_temp['precipitaion'] - df_temp['precipitaion'].min()) / (df_temp['precipitaion'].max() - df_temp['precipitaion'].min())
    temp_nor = (df_temp['max_temp'] - df_temp['max_temp'].min()) / (df_temp['max_temp'].max() - df_temp['max_temp'].min())
    hwi_nor  = (df_temp['HWI'] - df_temp['HWI'].min()) / (df_temp['HWI'].max() - df_temp['HWI'].min())
    hwd_nor  = (df_temp['HWD'] - df_temp['HWD'].min()) / (df_temp['HWD'].max() - df_temp['HWD'].min())
    

    df2 = pd.DataFrame()
    df2['NDVI'] = ndvi_nor
    df2['LST']  = LST_nor
    df2['drou'] = drou_nor
    df2['prec'] = prec_nor
    df2['temp'] = temp_nor
    df2['hwi']  = hwi_nor 
    df2['hwd']  = hwd_nor 
    
    #break 

    corr = df2.corr()
    
    # mask = np.zeros_like(corr, dtype=bool)
    # mask[np.triu_indices_from(mask)]= True
    
    # fig = plt.subplots(figsize=(8,6))
    # plot = sns.heatmap(corr, 
    #                   xticklabels = corr.columns.values,
    #                   yticklabels = corr.columns.values,
    #                   mask = mask,
    #                   cmap = "bwr", 
    #                   vmin = -1, vmax = 1,
    #                   annot=True, fmt=".1f")
    
    # plt.title('Heatmap between variables ('+name+')')
    # plt.ylabel('Variables')
    # #plt.savefig(path+'98.fig/heatmap_recalc_'+name+'.png', dpi=300)
    # plt.show()
    # plt.close()
    
    
    corr2    = np.array(corr.iloc[0])
    corr2[0] = desired_numbers[i].round(0)
    
    df_all.loc[i] = corr2 
    # break 

df_all.to_csv(path+'Europe_NDVI_corr.csv', sep=',')
