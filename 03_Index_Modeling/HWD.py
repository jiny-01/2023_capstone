# -*- coding: utf-8 -*-
"""
Created on Sat May 20 11:57:00 2023

@author: 82103
"""

import os
import glob
import numpy as np

# 폴더 경로 설정
folder_path = 'C:/Users/82103/Desktop/temp_re/'

# 폭염지수 계산 함수
def calculate_hwd(data_path):
    # 자료 로드
    data = np.fromfile(data_path, dtype=np.float32)
    
    # 데이터 형태 및 크기 추론
    data_shape = (-1, 900, 1340)  # 예상되는 데이터 형태 (시간, 경도, 위도)
    data = data.reshape(data_shape)
    
    # 폭염지수 계산
    threshold = 33  # 폭염 기준 온도
    hwd = (data >= threshold).astype(int)  # 기준 온도를 이상하는 값은 1, 그 외는 0으로 표시
    
    return hwd

# 폭염지수 계산 및 파일 저장 실행
bin_files = glob.glob(os.path.join(folder_path, '*.bin'))
for file_path in bin_files:
    hwd = calculate_hwd(file_path)
    
    # 파일 저장
    save_file_path = file_path.replace('.bin', '_hwd.bin')
    hwd.astype(np.float32).tofile(save_file_path)
    
    file_name = os.path.basename(file_path)
    print(f'File: {file_name}, 폭염지수 저장 완료')


