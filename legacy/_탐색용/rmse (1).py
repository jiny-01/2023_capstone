import numpy as np
import pandas as pd

df = pd.read_csv('c:/temp/ai_pm10.csv')
srs_ai = df['AI_PM10']
srs_real = df['TOMO_PM10']
bias = srs_ai - srs_real
rmse = np.sqrt(np.mean(np.power(bias, 2)))
print('RMSE=%f' %rmse)
print('-->> Element-wise는 빠르다')

def get_rmse(est, obs):
    n = len(est)
    def get_bias(est, obs):
        bias = [None]*n
        for i in range(n):
            bias[i] = est[i] - obs[i]
        return bias
    tot = 0
    for i in range(n):
        tot += bias[i]**2
    rmse = (tot/n)**0.5
    return rmse
rmse = get_rmse(srs_ai,srs_real)
print('RMSE=%f' %rmse)
print('-->> 루프는 느리다')
