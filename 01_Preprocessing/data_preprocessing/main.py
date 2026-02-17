import glob
from regions import REGIONS
from ndvi_timeseries_extractor import build_timeseries

files = sorted(glob.glob("data/*.npy"))

region = REGIONS["europe"]

variables = ["ndvi", "temperature", "precipitation"]


ndvi_series = build_timeseries(files, region)
ndvi_series.to_csv("europe_ndvi.csv", index=False)
#다른 변수
# build_timeseries(files, region, variable="ndvi")
# build_timeseries(files, region, variable="temperature")
# build_timeseries(files, region, variable="precipitation")

for var in variables:
    series = build_timeseries(files, region, var)
    series.to_csv(f"{var}_europe.csv", index=False)

print("완료!")
