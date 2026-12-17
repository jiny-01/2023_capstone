import os
import fnmatch as fm
import numpy as np
import cartopy.crs as crs
import matplotlib.cm as mcm
import matplotlib.pyplot as plt
import warnings as wa

wa.filterwarnings(action='ignore')
out_dir = 'c:/temp/npp_png'
in_dir = 'c:/temp/npp_dat'
files = os.listdir(in_dir)
dat = fm.filter(files, '*.dat')

cell = 1/240
half = cell/2
lons = np.arange(124+half, 131-half, cell)
lats = np.arange(33+half, 43-half, cell)
prj = crs.PlateCarree()
lgnd = mcm.get_cmap('Greens', 64)

for a_file in dat:
    print(a_file)
    a_path = os.path.join(in_dir,a_file)
    npp = np.fromfile(a_path, dtype='int16')
    npp = npp.astype('float32')
    npp[npp > 32700] = np.nan
    npp[npp < -30000] = np.nan
    npp = npp*0.0001
    print('최소=', np.nanmin(npp))
    print('최대=', np.nanmax(npp))
    print('평균=', np.nanmean(npp))
    print()
    npp = npp.reshape(2400,1680)
    npp = np.flipud(npp)
    png = os.path.join(out_dir,a_file+'.png')
    ax = plt.axes(projection=prj)
    ax.gridlines(draw_labels=True)
    ax.coastlines()
    plt.pcolormesh(lons, lats, npp, transform=prj, cmap=lgnd, vmin=0, vmax=1.3)
    plt.title('NPP'+a_file[12:16], pad=10)
    plt.colorbar(extend='max', pad=0.15, label='(kg C/m2)')
    plt.savefig(png, dpi=200)
    plt.close()
