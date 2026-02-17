from netCDF4 import Dataset
import numpy as np

# 입력 파일 경로
file_path = "C:/Users/Master/Desktop/dro/ECMWF_FWI_DC_20030101_1200_hr_v4.0_con.nc"

# 자르기 위한 경계 좌표
lower_left = [27, -22]
upper_right = [72, 45]

# NetCDF 파일 열기
data = Dataset(file_path)

# 전체 위경도 값과 해당 인덱스 정보 얻기
lats = data.variables['latitude'][:]
lons = data.variables['longitude'][:]
lat_indices = np.where((lats >= lower_left[0]) & (lats <= upper_right[0]))[0]
lon_indices = np.where((lons >= lower_left[1]) & (lons <= upper_right[1]))[0]

# 자른 데이터를 저장할 새로운 NetCDF 파일 생성
new_data = Dataset("C:/Users/Master/Desktop/cut_dro/ECMWF_FWI_DC_20030101_1200_hr_v4.0_con_cut.nc", "w", format="NETCDF4")

# 차원 정보 복사
new_data.createDimension('time', None)
new_data.createDimension('latitude', len(lat_indices))
new_data.createDimension('longitude', len(lon_indices))

# 변수 정보 복사
time_var = new_data.createVariable('time', 'f4', ('time',))
lat_var = new_data.createVariable('latitude', 'f4', ('latitude',))
lon_var = new_data.createVariable('longitude', 'f4', ('longitude',))
dc_var = new_data.createVariable('dc', 'f4', ('time', 'latitude', 'longitude',))

# 전체 위경도 정보와 해당 인덱스만 저장
lat_var[:] = lats[lat_indices]
lon_var[:] = lons[lon_indices]

# 자른 데이터 저장
dc = data.variables['dc'][:, lat_indices, lon_indices]
dc_var[:] = dc

# 원본 데이터와 새로운 데이터 모두 닫기
data.close()
new_data.close()
