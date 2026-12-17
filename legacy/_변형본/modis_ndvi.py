import numpy as np
import matplotlib.pyplot as plt

nk_crop = np.fromfile('c:/temp/0316/nk_crop_int8.bin', dtype='int8')
nk_crop = nk_crop.reshape(1297, 1558)

red = np.fromfile('c:/temp/NK.sur_refl_b01.dat', dtype='int16')
nir = np.fromfile('c:/temp/NK.sur_refl_b02.dat', dtype='int16')
swir = np.fromfile('c:/temp/NK.sur_refl_b07.dat', dtype='int16')

red = red.reshape(1297, 1558)
nir = nir.reshape(1297, 1558)
swir = swir.reshape(1297, 1558)

red = red.astype('float32')
nir = nir.astype('float32')
swir =  swir.astype('float32')

red[red == -28672] = np.nan
nir[nir == -28672] = np.nan
swir[swir == -28672] = np.nan

red[nk_crop == 0] = np.nan
nir[nk_crop == 0] = np.nan
swir[nk_crop == 0] = np.nan

ndwi = (nir-swir) / (nir+swir)
ndvi = (nir-red) / (nir+red)

plt.imshow(ndvi, interpolation = 'none')
plt.show()