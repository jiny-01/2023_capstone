import numpy as np
import pandas as pd
from geo_utils import great_circle_distance

def find_nearest_pixel(target_lat, target_lon, lats, lons):
    dist = great_circle_distance(
        target_lat, target_lon,
        lats[:, None], lons[None, :]
    )
    return np.unravel_index(np.argmin(dist), dist.shape)

def extract_region_mean(data, region):
    lat_mask = (data["lats"] >= region["lat_min"]) & (data["lats"] <= region["lat_max"])
    lon_mask = (data["lons"] >= region["lon_min"]) & (data["lons"] <= region["lon_max"])

    region_data = data["values"][np.ix_(lat_mask, lon_mask)]
    return np.nanmean(region_data)

def build_timeseries(files, region):
    series = []

    for f in files:
        raw = np.load(f, allow_pickle=True).item()

        mean_val = extract_region_mean(raw, region)
        series.append(mean_val)

    return pd.Series(series)
