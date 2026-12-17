(async function () {
  const D = await (await fetch("data/data.json")).json();
  const LABEL = { LST: "지표 온도", drou: "가뭄 코드", prec: "강수", temp: "최고기온", HWI: "폭염 강도", HWD: "폭염 일수" };
  const grid = D.grid, H = grid.length, W = grid[0].length;
  const C = D.countries;
  let cur = "LST", sel = null;

  // 색: -1 파랑 ~ 0 흰색 ~ +1 빨강
  function color(r) {
    if (r == null) return [214, 219, 226];
    const t = Math.max(-1, Math.min(1, r));
    const a = Math.abs(t);
    const base = t < 0 ? [47, 111, 208] : [214, 80, 70];
    return base.map((c) => Math.round(255 + (c - 255) * a));
  }

  const map = document.getElementById("map"), mctx = map.getContext("2d");
  const off = document.createElement("canvas"); off.width = W; off.height = H;

  function drawMap() {
    const octx = off.getContext("2d"), img = octx.createImageData(W, H);
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
      const id = grid[j][i], k = (j * W + i) * 4;
      if (!id) { img.data.set([255, 255, 255, 0], k); continue; }
      const c = color(C[id] ? C[id].r[cur] : null);
      // 선택한 국가는 색을 유지하고 경계 칸만 진하게 표시
      const edge = sel && id === sel && (j === 0 || i === 0 || j === H - 1 || i === W - 1 || grid[j - 1][i] !== id || grid[j + 1][i] !== id || grid[j][i - 1] !== id || grid[j][i + 1] !== id);
      img.data.set(edge ? [29, 39, 51, 255] : [c[0], c[1], c[2], 255], k);
    }
    octx.putImageData(img, 0, 0);
    mctx.clearRect(0, 0, map.width, map.height);
    mctx.fillStyle = "#eef4fb"; mctx.fillRect(0, 0, map.width, map.height);
    mctx.imageSmoothingEnabled = false;
    mctx.drawImage(off, 0, 0, map.width, map.height);
  }

  function drawLegend() {
    const lg = document.getElementById("lg"), g = lg.getContext("2d");
    for (let x = 0; x < lg.width; x++) { const c = color((x / (lg.width - 1)) * 2 - 1); g.fillStyle = `rgb(${c})`; g.fillRect(x, 0, 1, lg.height); }
  }

  function cellAt(ev) {
    const b = map.getBoundingClientRect();
    const i = Math.floor(((ev.clientX - b.left) / b.width) * W), j = Math.floor(((ev.clientY - b.top) / b.height) * H);
    return i >= 0 && j >= 0 && i < W && j < H ? grid[j][i] : 0;
  }
  const tip = document.getElementById("tip");
  map.addEventListener("mousemove", (ev) => {
    const id = cellAt(ev);
    if (!id || !C[id]) { tip.style.display = "none"; map.style.cursor = "default"; return; }
    const r = C[id].r[cur];
    tip.textContent = `${C[id].ko}  ${r == null ? "값 없음" : r.toFixed(2)}`;
    tip.style.display = "block"; tip.style.left = ev.clientX + 14 + "px"; tip.style.top = ev.clientY + 14 + "px";
    map.style.cursor = "pointer";
  });
  map.addEventListener("mouseleave", () => (tip.style.display = "none"));
  map.addEventListener("click", (ev) => { const id = cellAt(ev); if (id && C[id]) select(id); });

  function buttons(el, items, get, set, key) {
    el.innerHTML = "";
    items.forEach(([k, t]) => {
      const b = document.createElement("button");
      b.className = "chip"; b.textContent = t; b.setAttribute("aria-pressed", String(get() === k));
      b.onclick = () => { set(k); buttons(el, items, get, set); };
      el.appendChild(b);
    });
  }

  function bars() {
    const el = document.getElementById("bars");
    if (!sel) { el.innerHTML = '<p class="empty">선택한 국가가 없습니다.</p>'; return; }
    const c = C[sel];
    el.innerHTML = D.vars.map((v) => {
      const r = c.r[v];
      if (r == null) return `<div class="bar"><span>${LABEL[v]}</span><span class="empty">값 없음</span><span></span></div>`;
      const left = r < 0 ? 50 + r * 50 : 50, width = Math.abs(r) * 50;
      return `<div class="bar"><span>${LABEL[v]}</span><div class="track"><div class="zero"></div><div class="fill" style="left:${left}%;width:${width}%;background:rgb(${color(r)})"></div></div><span class="val">${r.toFixed(2)}</span></div>`;
    }).join("");
  }

  function rank() {
    const rows = Object.values(C).filter((c) => c.r[cur] != null).sort((a, b) => a.r[cur] - b.r[cur]).slice(0, 5);
    document.getElementById("rankTitle").textContent = `${LABEL[cur]}와(과) 가장 강하게 반대로 움직인 국가`;
    document.getElementById("rank").innerHTML = rows.map((c) => `<tr><td>${c.ko}</td><td>${c.r[cur].toFixed(2)}</td></tr>`).join("");
  }

  function select(id) {
    sel = Number(id);
    document.getElementById("selName").textContent = C[sel].ko;
    document.getElementById("selSub").textContent = `${C[sel].name} · NDVI와의 상관계수`;
    bars(); drawMap();
  }

  // 시계열
  const TS = D.timeseries, NAMES = { NDVI: "NDVI", LST: "지표 온도", drought: "가뭄 코드", maxtemp: "최고기온", precip: "강수", HWI: "폭염 강도", HWD: "폭염 일수" };
  const PAL = { NDVI: "#1f8a4c", LST: "#d9534f", drought: "#8e6bbf", maxtemp: "#e08a1e", precip: "#2f6fd0", HWI: "#a05a2c", HWD: "#555" };
  let region = "Hungary"; let on = new Set(["NDVI", "maxtemp", "drought"]);
  const ts = document.getElementById("ts"), tctx = ts.getContext("2d");

  function norm(vals) {
    const v = vals.filter((x) => x != null), lo = Math.min(...v), hi = Math.max(...v);
    return vals.map((x) => (x == null || hi === lo ? null : (x - lo) / (hi - lo)));
  }
  function corr(a, b) {
    const p = a.map((x, i) => [x, b[i]]).filter(([x, y]) => x != null && y != null);
    const n = p.length, ma = p.reduce((s, q) => s + q[0], 0) / n, mb = p.reduce((s, q) => s + q[1], 0) / n;
    let sab = 0, saa = 0, sbb = 0; p.forEach(([x, y]) => { sab += (x - ma) * (y - mb); saa += (x - ma) ** 2; sbb += (y - mb) ** 2; });
    return sab / Math.sqrt(saa * sbb);
  }
  function drawTS() {
    const keys = Object.keys(TS[region]).filter((k) => on.has(k));
    const w = ts.width, h = ts.height, L = 44, R = 16, T = 16, B = 34;
    tctx.clearRect(0, 0, w, h); tctx.fillStyle = "#fff"; tctx.fillRect(0, 0, w, h);
    tctx.font = "13px sans-serif"; tctx.textBaseline = "middle";
    const years = TS[region].NDVI.years, x0 = years[0], x1 = years[years.length - 1];
    const X = (y) => L + ((y - x0) / (x1 - x0)) * (w - L - R), Y = (v) => T + (1 - v) * (h - T - B);
    tctx.strokeStyle = "#e5ecf5"; tctx.fillStyle = "#64748b"; tctx.textAlign = "right";
    [0, 0.25, 0.5, 0.75, 1].forEach((v) => { tctx.beginPath(); tctx.moveTo(L, Y(v)); tctx.lineTo(w - R, Y(v)); tctx.stroke(); tctx.fillText(v.toFixed(2), L - 6, Y(v)); });
    tctx.textAlign = "center";
    years.forEach((y) => { if ((y - x0) % 2 === 0) tctx.fillText(y, X(y), h - 14); });
    keys.forEach((k) => {
      const s = TS[region][k], n = norm(s.values);
      tctx.strokeStyle = PAL[k]; tctx.lineWidth = 2.2; tctx.beginPath(); let st = false;
      n.forEach((v, i) => { if (v == null) { st = false; return; } const x = X(s.years[i]), y = Y(v); st ? tctx.lineTo(x, y) : tctx.moveTo(x, y); st = true; });
      tctx.stroke();
      tctx.fillStyle = PAL[k]; n.forEach((v, i) => { if (v != null) { tctx.beginPath(); tctx.arc(X(s.years[i]), Y(v), 3, 0, 7); tctx.fill(); } });
    });
    const nd = norm(TS[region].NDVI.values);
    const txt = keys.filter((k) => k !== "NDVI").map((k) => `NDVI-${NAMES[k]} ${corr(nd, norm(TS[region][k].values)).toFixed(2)}`).join(" · ");
    document.getElementById("tsNote").textContent = `각 변수를 0~1로 정규화해 겹쳐 그렸습니다. 연도별 상관: ${txt || "-"}`;
  }
  function tsControls() {
    buttons(document.getElementById("regionBtns"), [["Hungary", "헝가리"], ["Moscow", "모스크바"]], () => region, (k) => {
      region = k; on = new Set([...on].filter((x) => TS[region][x])); tsControls(); drawTS();
    });
    const el = document.getElementById("serChecks"); el.innerHTML = "";
    Object.keys(TS[region]).forEach((k) => {
      const l = document.createElement("label"); l.className = "chk";
      l.innerHTML = `<input type="checkbox" ${on.has(k) ? "checked" : ""}> <span style="color:${PAL[k]}">●</span> ${NAMES[k]}`;
      l.querySelector("input").onchange = (e) => { e.target.checked ? on.add(k) : on.delete(k); drawTS(); };
      el.appendChild(l);
    });
  }

  // 주소로 상태 지정: ?var=temp&country=16 (공유·시험용)
  const q = new URLSearchParams(location.search);
  if (q.get("var") && D.vars.includes(q.get("var"))) cur = q.get("var");
  buttons(document.getElementById("varBtns"), D.vars.map((v) => [v, LABEL[v]]), () => cur, (k) => { cur = k; rank(); drawMap(); });
  drawLegend(); rank(); tsControls(); drawTS();
  if (q.get("country") && C[q.get("country")]) select(q.get("country")); else { bars(); drawMap(); }
})();
