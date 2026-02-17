# -*- coding: utf-8 -*-
"""
Created on Fri Jun  2 16:43:33 2023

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

#desired_numbers = [11, 12, 16, 19, 31, 50]
#country = ['France', 'Germany', 'Hungary', 'Italy', 'Poland', 'Romania']

desired_numbers = np.arange(1,54,1)

for i in range(len(desired_numbers)) : 
    df_temp = df['area'] == desired_numbers[i] 
    #name = country[i]
    name = lines[i].split('\n')[0]
    
    corr = df[df_temp].corr()
    corr2 = np.array(corr)
    corr2 = corr2[2:,2:]
    
    mask = np.zeros_like(corr2, dtype=bool)
    mask[np.triu_indices_from(mask)]= True
    
    fig = plt.subplots(figsize=(8,6))
    plot = sns.heatmap(corr2, 
                      xticklabels = corr.columns.values[2:],
                      yticklabels = corr.columns.values[2:],
                      mask = mask,
                      cmap = "bwr", 
                      vmin = -1, vmax = 1,
                      annot=True, fmt=".1f")
    
    plt.title('Heatmap between variables ('+name+')')
    plt.ylabel('Variables')
    plt.savefig(path+'98.fig/heatmap_recalc_'+name+'.png', dpi=300)
    plt.show()
    plt.close()

#%%
corr = df.corr()
corr2 = np.array(corr)
corr2 = corr2[2:,2:]

mask = np.zeros_like(corr2, dtype=bool)
mask[np.triu_indices_from(mask)]= True

fig = plt.subplots(figsize=(8,6))
plot = sns.heatmap(corr2, 
                  xticklabels = corr.columns.values[2:],
                  yticklabels = corr.columns.values[2:],
                  mask = mask,
                  cmap = "bwr", 
                  vmin = -1, vmax = 1,
                  annot=True, fmt=".1f")

plt.title('Heatmap between variables')
plt.ylabel('Variables')
plt.savefig(path+'98.fig/heatmap_recalc_all.png', dpi=300)
plt.show()
plt.close()
