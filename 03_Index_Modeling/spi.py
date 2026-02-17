import os
import numpy as np
import statsmodels.distributions.empirical_distribution as st

#강수(mm/8days)
nrow = 42
ncol = 27
in_dir = 'c:/temp/0427'
files = os.listdir(in_dir)
files.sort()
num = len(files)
cube = np.empty((num, nrow, ncol))
for k in range(0, num):
    file_path = os.path.join(in_dir, files[k])
    nda = np.fromfile(file_path, dtype='float32')
    cube[k] = nda.reshape(nrow, ncol)
print('큐브처리 완료')

#10타임 누적강수
cube2 = np.empty((num, nrow, ncol))
for k in range(0, num-9):
    for i in range(0, nrow):
        for j in range(0, ncol):
            cube2[k+9, i, j] = np.sum(cube[k:k+10, i, j])
cube2[0:9] = np.nan
print('누적강수 완료')

#백분위수
serial = cube2.reshape(num*nrow*ncol)
my_100 = st.ECDF(serial)
cube3 = my_100(cube2)
print('백분위수 완료')

#Z표준화
mu = np.nanmean(cube3)
sigma = np.nanstd(cube3)
cube4 = (cube3 - mu) / sigma
print('Z표준화 완료')

#2017년 가뭄(644-689타임)
out_dir = 'c:/temp/spi_bin'
for k in range(644, 690):
    file_path = os.path.join(out_dir, files[k])
    cube4[k].tofile(file_path)