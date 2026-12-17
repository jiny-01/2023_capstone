"""NDVI와 다른 변수의 관계 그림 (화소 밀도 산점도 / 국가별 산점도).

대체하는 원본: ndvi_drought_density.py, ndvi_lst_correlation_density.py, correlation_density_plot.py,
              ndvi_drought_max_temp_scatter.py
고친 문제
  - NDVI와 기온·가뭄 코드는 단위가 달라 RMSE·bias가 의미 없다 -> 상관계수 R, 기울기, 개수만 표시
  - 산점도 코드에서 서로 다른 표의 행을 같은 위치로 맞추던 부분(날짜가 다르면 어긋남) -> 날짜·연도로 병합

입력 : CSV/Europe_summer_mean_all_area.csv (pipeline.s08_build_dataset 출력)
출력 : FIG/density_{y}.png (유럽 전체) 또는 FIG/scatter_{국가}_{y}.png (--country)

사용: python -m analysis.density_scatter --y LST
      python -m analysis.density_scatter --y max_temp --country Romania
"""
import argparse
import numpy as np
import pandas as pd
from pipeline import config as C
from pipeline.common import country_names


def stats(x, y):
    m, b = np.polyfit(x, y, 1)
    return float(np.corrcoef(x, y)[0, 1]), float(m), float(b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--x", default="NDVI")
    ap.add_argument("--y", required=True, help="LST, drought, max_temp, precipitation, HWI, HWD 등")
    ap.add_argument("--country")
    ap.add_argument("--bins", type=int, default=300)
    ap.add_argument("--min-count", type=int, default=10)
    a = ap.parse_args()
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    df = pd.read_csv(C.CSV / "Europe_summer_mean_all_area.csv")
    d = df[(df[a.x] > 0) & (df[a.y] > 0)]
    C.ensure(C.FIG)
    if a.country:
        d = d[d["area"] == country_names().index(a.country) + 1]
        g = d.groupby("year")[[a.x, a.y]].mean()
        x, y = g[a.x].to_numpy(), g[a.y].to_numpy()
        r, m, b = stats(x, y)
        fig, ax = plt.subplots(figsize=(6, 5))
        ax.scatter(x, y)
        xs = np.array([x.min(), x.max()])
        ax.plot(xs, m * xs + b, "r--", alpha=0.7)
        ax.text(0.03, 0.95, f"R: {r:.3f}\nSlope: {m:.2f}\nYears: {len(x)}", transform=ax.transAxes, va="top")
        ax.set(xlabel=a.x, ylabel=a.y, title=f"{a.x}-{a.y} ({a.country})")
        ax.grid(True, linestyle="--")
        out = C.FIG / f"scatter_{a.country}_{a.y}.png"
    else:
        x, y = d[a.x].to_numpy(), d[a.y].to_numpy()
        r, m, b = stats(x, y)
        hh, ex, ey = np.histogram2d(x, y, bins=a.bins)
        hh[hh < a.min_count] = np.nan
        fig, ax = plt.subplots(figsize=(7, 6))
        im = ax.imshow(hh.T, origin="lower", cmap="jet", aspect="auto", interpolation="none",
                       extent=[ex[0], ex[-1], ey[0], ey[-1]])
        plt.colorbar(im, ax=ax, label="Count")
        ax.text(0.03, 0.95, f"R: {r:.3f}\nN: {len(x)}", transform=ax.transAxes, va="top")
        ax.set(xlabel=f"{a.x} mean value in summer", ylabel=f"{a.y} mean value in summer",
               title=f"{a.x}-{a.y} density")
        out = C.FIG / f"density_{a.y}.png"
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"저장: {out}  R={r:.3f}")


if __name__ == "__main__":
    main()
