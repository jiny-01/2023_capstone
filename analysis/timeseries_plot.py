"""지역 시계열 CSV들을 0~1로 정규화해 한 그래프로 비교하고 NDVI와의 상관계수를 표시한다.

대체하는 원본(같은 그림을 지역·변수만 바꿔 그리던 코드)
  csv_to_time.py, csv_to_time_CC.py, 3time.py, all_ndvi_lst_maxtemp.py, NDVI_monthly_meanval_timeseries*.py,
  monthly_timeseries_heatmap.py, lst_time.py, lst_timeseries.py, time.py, timeseries.py, year time.py
고친 문제
  - csv_to_time_CC.py: 최고기온을 가뭄 파일에서 읽던 오류
  - 월별 코드: 최고기온과 가뭄 라벨이 서로 바뀌어 있던 오류 (변수 이름을 파일 이름에서 그대로 사용)
  - 정규화 전 결측을 0으로 채우던 것을 결측 제외로 변경 (평균·상관을 왜곡하지 않도록)

입력 : CSV/{지역}_{변수}_timeseries.csv  (analysis.region_timeseries 출력)
출력 : FIG/{지역}_timeseries_{freq}.png  (freq=month|year|raw), month 는 상관 히트맵도 함께 저장

사용: python -m analysis.timeseries_plot --region Hungary --vars ndvi temp drought --freq month
"""
import argparse
import numpy as np
import pandas as pd
from pipeline import config as C

LABEL = {"ndvi": "NDVI", "evi": "EVI", "lst": "LST", "temp": "Max Temp", "drought": "Drought code", "precip": "Precipitation"}


def load(region, var, freq):
    df = pd.read_csv(C.CSV / f"{region}_{var}_timeseries.csv", dtype={"date": str})
    df["date"] = pd.to_datetime(df["date"], format="%Y%m%d")
    key = {"raw": df["date"], "month": df["date"].dt.strftime("%Y-%m"), "year": df["date"].dt.strftime("%Y")}[freq]
    return df.groupby(key)["mean"].mean().rename(var)


def minmax(s):
    r = s.max() - s.min()
    return (s - s.min()) / r if r > 0 else s * np.nan


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--region", required=True)
    ap.add_argument("--vars", nargs="+", default=["ndvi", "temp", "drought"])
    ap.add_argument("--freq", choices=["raw", "month", "year"], default="year")
    a = ap.parse_args()
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    data = pd.concat([load(a.region, v, a.freq) for v in a.vars], axis=1).dropna()
    norm = data.apply(minmax)
    corr = norm.corr()
    C.ensure(C.FIG)
    fig, ax = plt.subplots(figsize=(14, 5))
    for v in a.vars:
        ax.plot(range(len(norm)), norm[v], marker="o" if a.freq == "year" else None, label=LABEL[v])
    step = max(1, len(norm) // 20)
    ax.set_xticks(range(0, len(norm), step), norm.index[::step], rotation=45)
    ax.set(xlabel="Date", ylabel="Normalized value", title=f"Time Series Comparison ({a.region})")
    ax.grid(True, linestyle="--")
    ax.legend()
    if "ndvi" in a.vars:
        txt = ", ".join(f"NDVI-{LABEL[v]}: {corr.loc['ndvi', v]:.2f}" for v in a.vars if v != "ndvi")
        ax.text(0.01, 0.02, "Correlation  " + txt, transform=ax.transAxes)
    fig.savefig(C.FIG / f"{a.region}_timeseries_{a.freq}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    if a.freq == "month":
        fig, ax = plt.subplots(figsize=(5, 4.5))
        im = ax.imshow(corr.values, cmap="bwr", vmin=-1, vmax=1)
        names = [LABEL[v] for v in a.vars]
        ax.set_xticks(range(len(names)), names, rotation=45, ha="right")
        ax.set_yticks(range(len(names)), names)
        for i in range(len(names)):
            for j in range(len(names)):
                ax.text(j, i, f"{corr.values[i, j]:.2f}", ha="center", va="center")
        plt.colorbar(im, ax=ax)
        ax.set_title(f"Monthly correlation ({a.region})")
        fig.savefig(C.FIG / f"{a.region}_monthly_heatmap.png", dpi=150, bbox_inches="tight")
        plt.close(fig)
    print(corr.round(2).to_string())


if __name__ == "__main__":
    main()
