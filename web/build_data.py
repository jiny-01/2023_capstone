"""웹에서 쓰는 JSON을 만든다. 저장소의 실제 결과만 사용한다.

입력
  data/results/Europe_NDVI_corr.csv   국가별 NDVI와 환경 변수의 상관계수 (팀 분석 결과)
  data/geo/Europe_pixel.bin           국가 번호 격자 (900x1340)
  data/geo/Europe_countries.txt       국가 이름 (줄 번호 = 국가 번호)
  data/timeseries/*.csv               헝가리·모스크바 연도별 평균 시계열
출력: web/data/data.json

사용: python web/build_data.py
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
NY, NX, F = 900, 1340, 4  # 격자 크기, 웹용 축소 배율

KO = {
    "Albania": "알바니아", "Andorra": "안도라", "Austria": "오스트리아", "Belgium": "벨기에",
    "Bosnia Herzegovina": "보스니아 헤르체고비나", "Croatia": "크로아티아", "Czech Republic": "체코",
    "Denmark": "덴마크", "Estonia": "에스토니아", "Finland": "핀란드", "France": "프랑스", "Germany": "독일",
    "Gibraltar (UK)": "지브롤터", "Greece": "그리스", "Guernsey (UK)": "건지", "Hungary": "헝가리",
    "Ireland": "아일랜드", "Isle of Man (UK)": "맨섬", "Italy": "이탈리아", "Jersey (UK)": "저지",
    "Latvia": "라트비아", "Liechtenstein": "리히텐슈타인", "Lithuania": "리투아니아", "Luxembourg": "룩셈부르크",
    "Macedonia": "북마케도니아", "Malta": "몰타", "Monaco": "모나코", "Montenegro": "몬테네그로",
    "Netherlands": "네덜란드", "Norway": "노르웨이", "Poland": "폴란드", "Portugal": "포르투갈",
    "San Marino": "산마리노", "Serbia": "세르비아", "Slovakia": "슬로바키아", "Slovenia": "슬로베니아",
    "Spain": "스페인", "Sweden": "스웨덴", "Switzerland": "스위스", "United Kingdom": "영국",
    "Armenia": "아르메니아", "Azerbaijan": "아제르바이잔", "Belarus": "벨라루스", "Bulgaria": "불가리아",
    "Faeroe Islands (Denmark)": "페로 제도", "Georgia": "조지아", "Iceland": "아이슬란드",
    "Jan Mayen (Norway)": "얀마옌", "Moldova": "몰도바", "Romania": "루마니아",
    "Svalbard (Norway)": "스발바르", "Turkey": "튀르키예", "Ukraine": "우크라이나", "Russia": "러시아",
}
VARS = ["LST", "drou", "prec", "temp", "HWI", "HWD"]


def main():
    names = [l.strip() for l in open(ROOT / "data/geo/Europe_countries.txt", encoding="utf-8") if l.strip()]
    corr = pd.read_csv(ROOT / "data/results/Europe_NDVI_corr.csv", index_col=0)
    corr["Country"] = corr["Country"].astype(int)
    countries = {}
    for _, r in corr.iterrows():
        a = int(r["Country"])
        countries[a] = {"id": a, "name": names[a - 1], "ko": KO.get(names[a - 1], names[a - 1]),
                        "r": {v: (None if pd.isna(r[v]) else round(float(r[v]), 3)) for v in VARS}}
    # 국가 번호 격자: F x F 칸의 최빈 국가(바다는 0)
    g = np.fromfile(ROOT / "data/geo/Europe_pixel.bin", "f4").reshape(NY, NX)
    g = np.where(g > 0, g, 0).astype(int)
    blocks = g.reshape(NY // F, F, NX // F, F).transpose(0, 2, 1, 3).reshape(NY // F, NX // F, F * F)
    small = np.zeros(blocks.shape[:2], dtype=int)
    for j in range(small.shape[0]):
        for i in range(small.shape[1]):
            v = blocks[j, i]
            v = v[v > 0]
            if v.size >= F * F // 2:
                small[j, i] = np.bincount(v).argmax()
    # 시계열 (연도별 평균)
    ts = {}
    for region, files in {"Hungary": {"NDVI": "ndvi", "LST": "LST", "drought": "drought", "maxtemp": "maxtemp",
                                      "precip": "precipitation", "HWI": "HWI", "HWD": "HWD"},
                          "Moscow": {"NDVI": "NDVI", "LST": "LST", "drought": "Drought", "maxtemp": "maxtemp"}}.items():
        ts[region] = {}
        for key, f in files.items():
            d = pd.read_csv(ROOT / f"data/timeseries/{region}_{f}_timeseries.csv")
            ts[region][key] = {"years": [int(x) for x in d["date"]], "values": [None if pd.isna(x) else round(float(x), 4) for x in d["mean"]]}
    out = {"countries": countries, "grid": small.tolist(), "timeseries": ts, "vars": VARS}
    (ROOT / "web/data/data.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("저장:", ROOT / "web/data/data.json", f"({(ROOT / 'web/data/data.json').stat().st_size // 1024}KB)")
    # 논문 수치와 교차 확인 (루마니아 최고기온 -0.742, 가뭄 -0.698, LST -0.873)
    ro = countries[names.index("Romania") + 1]["r"]
    print("루마니아:", {k: ro[k] for k in ("temp", "drou", "LST")}, "← 논문 -0.742 / -0.698 / -0.873")
    allr = corr[VARS].apply(pd.to_numeric)
    print("국가 수:", len(countries), "결측 변수 수:", int(allr.isna().sum().sum()))


if __name__ == "__main__":
    main()
