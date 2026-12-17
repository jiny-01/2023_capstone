"""국가별 NDVI와 환경 변수의 상관분석과 그림.

원본: 04_Statistical_Analysis/mean_values_normalization_all_europe.py, correlation_map_fig.py,
      05_Visualization/heatmap_summer_mean_all_vals.py, 03_Index_Modeling/HWI_HWD_recalc.py(그림)
순서
 1) 국가·연도별 평균 (값이 0인 화소는 제외)
 2) 국가 안에서 변수별 min-max 정규화
 3) NDVI와 다른 변수의 피어슨 상관계수 -> CSV/Europe_NDVI_corr.csv
 4) 그림: 상관 지도(NDVI-변수), 변수 간 상관 히트맵(유럽 전체), 연도별 HWD·HWI 지도
출력: CSV/Europe_NDVI_corr.csv, FIG/*.png

사용: python -m pipeline.s09_analysis
"""
import numpy as np
import pandas as pd
from . import config as C
from .common import country_names, read_grid

VARS = ["NDVI", "LST", "drought", "precipitation", "max_temp", "HWI", "HWD"]


def country_year_means(df):
    d = df.copy()
    for v in VARS:
        if v in d:
            d[v] = d[v].where(d[v] > 0)  # 0은 결측(국가 밖·자료 없음)
    return d.groupby(["area", "year"])[[v for v in VARS if v in d]].mean()


def minmax(s):
    r = s.max() - s.min()
    return (s - s.min()) / r if r > 0 else s * np.nan


def correlations(cym, names):
    rows = []
    for area, g in cym.groupby(level="area"):
        g = g.droplevel("area").dropna(axis=1, how="all")
        if len(g) < 3 or "NDVI" not in g:
            continue
        n = g.apply(minmax)
        c = n.corr()["NDVI"].drop("NDVI")
        row = {"area": int(area), "Country": names[int(area) - 1] if int(area) <= len(names) else str(area), "years": len(g)}
        row.update({f"NDVI_{k}": v for k, v in c.items()})
        rows.append(row)
    return pd.DataFrame(rows)


def draw(corr, df, g):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    C.ensure(C.FIG)
    country = g["country"]
    ext = [g["lon"].min(), g["lon"].max(), g["lat"].min(), g["lat"].max()]
    # 1) NDVI-변수 상관 지도
    for col in [c for c in corr.columns if c.startswith("NDVI_")]:
        m = np.full(country.shape, np.nan, dtype="f4")
        for _, r in corr.iterrows():
            m[country == r["area"]] = r[col]
        fig, ax = plt.subplots(figsize=(9, 6))
        im = ax.imshow(m, extent=ext, cmap="bwr", vmin=-1, vmax=1, aspect="auto")
        plt.colorbar(im, ax=ax, label="Correlation coefficient")
        ax.set_title(f"{col.replace('_', '-')} Correlation coefficient in Europe")
        fig.savefig(C.FIG / f"{col}_Corr_Europe.png", dpi=150, bbox_inches="tight")
        plt.close(fig)
    # 2) 변수 간 상관 히트맵 (유럽 전체, 연도 평균 후 정규화)
    cols = [v for v in VARS if v in df]
    yearly = country_year_means(df).groupby(level="year")[cols].mean().apply(minmax)
    cm = yearly.corr()
    fig, ax = plt.subplots(figsize=(7, 6))
    im = ax.imshow(cm.values, cmap="bwr", vmin=-1, vmax=1)
    ax.set_xticks(range(len(cols)), cols, rotation=45, ha="right")
    ax.set_yticks(range(len(cols)), cols)
    for i in range(len(cols)):
        for j in range(len(cols)):
            ax.text(j, i, f"{cm.values[i, j]:.2f}", ha="center", va="center", fontsize=8)
    plt.colorbar(im, ax=ax)
    ax.set_title("Heatmap between variables")
    fig.savefig(C.FIG / "heatmap_variables.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    # 3) 연도별 HWD·HWI 지도
    for name, vmax in (("HWD", 1.0), ("HWI", 3.0)):
        for y in C.YEARS:
            f = C.INDEX / f"{name}_{y}.bin"
            if not f.exists():
                continue
            a = read_grid(f)
            a = np.where(a > 0, a, np.nan)
            fig, ax = plt.subplots(figsize=(9, 6))
            im = ax.imshow(a, extent=ext, cmap="gist_heat_r", vmin=0, vmax=vmax, aspect="auto")
            plt.colorbar(im, ax=ax)
            ax.set_title(f"{'Heat Wave Duration' if name == 'HWD' else 'Heat Wave Intensity'} in Europe Summer ({y})")
            fig.savefig(C.FIG / f"{y}_{name}.png", dpi=150, bbox_inches="tight")
            plt.close(fig)


def main():
    g = C.load_geo()
    df = pd.read_csv(C.CSV / "Europe_summer_mean_all_area.csv")
    corr = correlations(country_year_means(df), country_names())
    corr.to_csv(C.CSV / "Europe_NDVI_corr.csv", index=False)
    print(corr.round(2).to_string(index=False))
    draw(corr, df, g)
    print("그림 저장:", C.FIG)


if __name__ == "__main__":
    main()
