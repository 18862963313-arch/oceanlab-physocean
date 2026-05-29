# OceanLab 物理海洋 Skill 方案（草案 v2）

> 供评审用 · 2026-05-28  
> 状态：**已定案 · MVP 开工中** · **OceanLab Figure 家族首发 Skill**  
> 家族索引：[`../OCEANLAB-FIGURE-FAMILY.md`](../OCEANLAB-FIGURE-FAMILY.md)  
> 设计参照：[nature-skills/nature-figure](https://github.com/Yuan1z0825/nature-skills) + 姊妹分支 `oceanlab-seafloor`（地形地貌，待发布）  
> 目标：**物理海洋权威期刊可投稿级** 观测图件（非仅航次内部 PPT）

---

## 〇、设计原则（对齐 nature-figure）

| nature-figure 做法 | oceanlab-physocean 对应 |
|--------------------|-------------------------|
| 先 **figure contract**，再写代码 | **obs-contract + figure contract** 双契约（数据/QC/物理 + 图件论证） |
| 每 panel 服务 **一句核心结论** | 每个 CTD/断面/时序 panel 对应唯一科学问题 |
| **Evidence hierarchy**（hero / validation / control） | 航次图：站位→水团→断面→过程/对比 |
| **QA contract** 交付前检查 | 仪器、QC 标记、TEOS-10、深度方向、统计与 source data |
| **Journal profile** 可切换 | JPO / JGR-Oceans / GRL / L&O 等（非单一 L&O） |
| **Anti-patterns** | 禁 jet、禁深度向上、禁混用 θ/T、禁无 QC 删点 |
| Python-only MVP + `evals.json` | 同 oceanlab-seafloor，跑 skill-creator benchmark |

**最高优先级规则（摘自 nature-figure）：**  
**图服务于科学逻辑**；美观与模板匹配次于「结论清晰、可辩护、可审稿」。

---

## 一、为什么要单独做一套？

### Struggling moment

> CTD、气象、ADCP 数据已到手，但要出 **JPO/JGR 风格 T-S、温盐断面、混合层图** 时——格式乱、QC 无文档、密度算法不统一、**审稿人一眼能看出深度轴/单位/TEOS-10 问题**。

### 与 Figure 家族分工

| Skill | 分支 | 职责 |
|-------|------|------|
| **`oceanlab-figure`** | L1 路由 | 用户唯一入口，自动分流 |
| **`oceanlab-physocean`** | L2 · 物理海洋 | CTD/T-S/断面/QC/gsw · **首发** |
| **`oceanlab-seafloor`** | L2 · 海底地形地貌 | GEBCO、测线覆盖、map context · **待发布** |
| **offshore-wind-metocean** | 独立 | 场址风浪流、ERA5 memo |

**耦合方式：** 共享 `styles/oceanlab-journal.mplstyle` 与 export 约定（`svg.fonttype=none`）；physocean **内置** figure-contract 副本并 **扩展** obs-contract，不强制用户同时加载两个 skill。

---

## 二、Skill 命名与默认期刊

| 项 | 建议 |
|----|------|
| **Skill ID** | `oceanlab-physocean` |
| **中文名** | 物理海洋观测与投稿图件 |
| **一句话** | 观测数据 → **TEOS-10 正确、QC 可追溯、JPO 级 figure contract** → SVG/PDF + caption + source-data 说明 |
| **默认 journal profile** | **`jpo-ams`**（可改 `jgr-oceans` / `grl-aguf` / `aslo-lo`） |
| **技术栈** | Python · pandas/xarray · matplotlib · **gsw** · netCDF4（可选） |

### 权威期刊 profile（MVP 写 4 份，结构同 nature + oceanlab-seafloor）

| Profile ID | 期刊 | 典型图件 | 关键规格摘要 |
|------------|------|----------|--------------|
| `jpo-ams` | *Journal of Physical Oceanography* | T-S、断面、谱图、时间序列 | AMS 字体；单栏 ~3.3 in；深度 **y 向下**；colorbar 单位完整 |
| `jgr-oceans` | *JGR: Oceans* | 同上 + 地理场 | AGU 指南；editable PDF；避免 rainbow |
| `grl-aguf` | *Geophysical Research Letters* | 少 panel、信息密度高 | 图件数/尺寸严格；单栏 ~3.3 in；caption 自洽 |
| `aslo-lo` | *Limnology & Oceanography* | 航次综合 multi-panel | 3.5 in；与 oceanlab-seafloor 一致 |

> 用户未指定期刊时，**默认 `jpo-ams`**；intake 中问一句「目标期刊？」。

---

## 三、双契约 workflow（核心，参照 nature-figure）

### 3.1 Obs-contract（物理与数据，physocean 独有）

```text
Core scientific claim:        （一句，带动词）
Observation type:             CTD / TS / section / met / ADCP / cruise-composite
Cruise or experiment ID:
Region & dates:
Instruments & calibration:    （CTD 型号、校准日期、气象传感器高度）
Depth convention:             positive down (m or dbar) — MUST state
Temperature:                  in situ T vs potential θ — MUST state
Salinity standard:            PSS-78 / gsw SA
Density:                      TEOS-10 (gsw) — sigma0 or sigma_theta
QC policy:                    flag-only | flag-and-drop (default: flag-only)
Mixed-layer criterion:        Δσ_θ = 0.03 kg/m³ or user-defined
Source files:
Reviewer risk:                （例：近底 spike 未解释、断面插值过密）
```

### 3.2 Figure-contract（论证与版式，对齐 nature-figure）

```text
Core conclusion:              （与 obs 对齐或更图件化）
Figure archetype:             quantitative grid | cruise-composite | section-led | ts-led
Target journal/profile:       jpo-ams | jgr-oceans | grl-aguf | aslo-lo
Final size & column:          single 3.3 in | double 7 in
Panel map:                    a / b / c …
Evidence hierarchy:
  hero:                       （如：断面显示锋面结构）
  validation:                 （如：T-S 水团类型）
  context:                    （如：站位地图）
Statistics / n:               casts, bins, smoothing
Export:                       SVG + PDF (+ TIFF 300 dpi if required)
Caption draft + source-data note
```

### 3.3 航次类 figure 的 evidence 顺序（默认 panel 逻辑）

1. **系统/context** — 站位图或研究区 schematic  
2. **hero** — 温/盐/密度 **断面** 或核心 **T-S**（水团/锋面）  
3. **profiles** — 代表站 CTD 剖面（可选）  
4. **validation** — 第二变量断面、混合层深度对比、或 QC 标记示意  
5. **met/context** — 表面 forcing 时序（若与过程相关）

---

## 四、图件类型体系（Chart-type Atlas · 对齐 nature-figure）

> **主索引：** `references/chart-types.md`（**v3 · 12 家族 · 101 chart ID**，对照 DPO/JOA + GO-SHIP 审计）  
> **每类规范：** `references/*-style.md` + `design-theory.md` + `api.md` + `common-patterns.md`  
> **期刊规格：** `references/journal-profiles/`（jpo / jgr / grl / aslo 四份）

### 4.1 十二大家族（v3 · 权威审计版）

| 家族 | 代表 chart ID | 规范文档 |
|------|---------------|----------|
| **A** 垂直剖面 | `ctd-profile`, `bottle-profile`, `profile-ekman-spiral` | `ctd-profile-style.md` |
| **B** T–S / 水团 | `ts-diagram`, `ts-spice`, `ts-turner` | `ts-diagram-style.md` |
| **C** 垂直断面 | `section-filled`, `section-multi`, `section-meridional` | `section-style.md` |
| **D** Hovmöller | `hovmoller-depth-time`, `hovmoller-distance-time` | `section-style.md` |
| **E** 时序 / 强迫 | `met-timeseries`, `met-wind-stick`, `mooring-ts` | `met-timeseries-style.md` |
| **F** 玫瑰 / 方向统计 | `wind-rose`, `current-rose`, `wave-rose` | `rose-diagram-style.md` |
| **G** 矢量 / ADCP | `vector-section`, `tidal-ellipse`, `stick-plot-time` | `vector-field-style.md` |
| **H** 谱 / 波浪 | `spectrum-1d`, `rotary-spectrum`, `wave-spectrum` | `spectra-style.md`, `wave-style.md` |
| **I** 层结 / 衍生 | `mld-profile`, `n2-profile`, `dynamic-height-section` | `stratification-style.md` |
| **J** BGC / 示踪剂 | `section-oxygen`, `section-nutrient-*`, `section-cfc` | `biogeochem-tracer-style.md` |
| **K** 航次 composite | `cruise-multipanel`, `goship-grid`, `process-multipanel` | `cruise-composite-style.md` |
| **L** 地图 / QC | `qc-overlay`, `surface-property-map`, `station-map-context`* | `qc-style.md`, `surface-property-style.md` |

\* 站位底图 → **`oceanlab-seafloor`**。完整 **101 ID** 见 `chart-types.md` exhaustive checklist。

### 4.2 图件 archetype（一张稿 figure 讲一个故事）

| Archetype | 适用 | 典型 panel |
|-----------|------|------------|
| `profile-led` | 单站垂直结构 | CTD 三联 + 可选 T-S inset |
| `ts-led` | 水团 / 混合 | θ–S hero + 端元剖面 |
| `section-led` | 锋面 / 跃层 | 温/盐/密度断面 hero |
| `directional-led` | 风向/流向气候态 | **wind-rose**, current-rose |
| `vector-led` | 潮流/风矢量过程 | stick-plot, vector-section |
| `spectral-led` | 内波/潮汐频谱 | spectrum-1d, rotary-spectrum |
| `cruise-composite` | 航次论文 Fig.1 | 站位图 + 断面 + T-S |
| `quantitative-grid` | GO-SHIP 多变量 | 2×2 断面网格 |
| `validation-overlay` | QC / 方法 | 删点前后对比 |
| `grl-compact` | GRL 短文 | ≤3 panel，见 `grl-aguf.md` |

### 4.3 Phase 1 vs Phase 2（脚本落地边界）

| Phase | 图件脚本 | 说明 |
|-------|----------|------|
| **Phase 1** | `plot_ctd_profile`, `plot_ts_diagram`, `plot_section` | 规范 **v3：101 ID / 12 家族** 已写全；脚本仍仅 hydro 核心 |
| **Phase 2** | `plot_wind_rose`, `plot_met_timeseries`, `plot_cruise_multipanel`, `qc_ctd` | **玫瑰图**、时序、composite、QC |
| **不做** | GEBCO 地形、模式场 | 归 figure / 数值模式 skill |

### 4.4 权威期刊作图硬规则（全类型通用）

- **gsw / TEOS-10** 算密度；caption 标明 θ vs T、σ₀ vs σ_θ  
- **深度轴向下**（profile / section / Hovmöller）  
- **禁 jet**；断面用 viridis/cividis 或合理 diverging  
- **仪器诚实**：Argo ≠ 船测 CTD ≠ ERA5  
- **SVG 可编辑文字** + PDF fonttype 42  
- Panel 标签 **a,b,c** lowercase bold  

详细：`design-theory.md`、`anti-patterns.md`、`qa-contract.md`

### 4.5 QC / 分析（MVP，可写进 QA）

- 深度单调性、spike 检测（文档化阈值）  
- **默认 flag，不静默 drop**  
- 混合层深度（Δσ_θ = 0.03）  
- 输出 `qc_summary.md` + 可选 `qc_flags.csv`  
- **gsw 强制**；EOS-80 仅用户显式要求  

### MVP 不做

- R / ODV / Java OceanAtlas 替代  
- 完整 GO-SHIP 自动化 QC 套件  
- ROMS/FVCOM 模式图  
- 风电场址 screening（metocean skill）  

---

## 五、公开数据源策略

对齐 `oceanlab-seafloor` 的 `gebco-download.md`：**Tier 分级 + intake + 引用 + 失败回退**。

### 5.1 三级 Tier

| Tier | 含义 | MVP 脚本 |
|------|------|----------|
| **A 可脚本拉数** | API/ERDDAP 可复现 | **`download_argo_box.py`**（Argo） |
| **B Agent 引导** | 门户异步下载，用户回传路径 | WODselect、GO-SHIP/CCHDO、PANGAEA |
| **C 仅作补充** | 再分析/模式，**非原位** | ERA5（caption 必须标明） |

### 5.2 按观测类型选源（默认推荐）

| 观测 | 首选公开源 | 期刊图注意 |
|------|------------|------------|
| **CTD 剖面 / T-S** | **Argo（Ifremer ERDDAP）** | caption 写 profiling float，非船测 |
| **船测断面 / GO-SHIP 风格** | **WOD CTD** 或 **CCHDO** | 写 cruise ID、航次 |
| **气象时序（实测）** | **NDBC ERDDAP** `cwwcNDBCMet` | 写 buoy ID、UTC |
| **气象（无测站）** | ERA5 | **不得冒充观测** |
| **ADCP** | 用户文件 / NCEI | Phase 2 脚本化 |

详细文档：`references/data-sources/`（index + 5 个子文档）。

### 5.3 Eval / Demo 固定区域（可复现）

| Demo | 范围 | 数据源 |
|------|------|--------|
| Argo box | 25–30°N, 130–135°E, 2020–2023 | Ifremer ERDDAP |
| 合成航次 | `demo-data/synthetic_cruise/` | 无网络 |
| NDBC | 同洋区 buoy（网络允许时） | `cwwcNDBCMet` |

### 5.4 与 GEBCO / metocean 的边界

| Skill | 公开数据 |
|-------|----------|
| **oceanlab-seafloor** | GEBCO 海底地形 |
| **offshore-wind-metocean** | ERA5/CMEMS 工程筛查 |
| **oceanlab-physocean** | **原位** CTD/气象/ADCP；ERA5 仅 Tier C 补充 |

### 5.5 交付物中的引用块（强制）

每个 `output.md` 含 Dataset / Provider / URL / 检索日期 / 子集范围 / License / 局限说明（模板见 `data-sources/index.md`）。

---

## 六、User intake（Agent 必问）

| # | 问题 | 默认 |
|---|------|------|
| 1 | 目标期刊 / profile？ | `jpo-ams` |
| 2 | 图件类型 + **一句 core claim**？ | 推断 → 确认 |
| 3 | 数据路径与格式（cn/csv/nc）？ | 列名映射表 |
| 4 | 深度轴：dbar or m？正向下？ | 正向下 |
| 5 | T vs θ？σ_θ or σ_0？ | 标注在 caption |
| 6 | QC：仅标记 or 剔除？ | 仅标记 |
| 7 | 输出：SVG/PDF + contract + caption？ | 是 |
| 8 | **公开数据还是本地文件？** | Tier A/B/C，见 §五 |

---

## 七、目录结构（对齐 nature-figure + oceanlab-seafloor）

```
oceanlab-physocean/
├── SKILL.md                      # 双契约 workflow + journal 切换 + 脚本索引
├── README.md
├── LICENSE
├── styles/
│   ├── oceanlab-jpo.mplstyle     # 默认 JPO/AMS 倾向
│   └── oceanlab-lo.mplstyle      # 与 figure skill 同构，便于复用
├── scripts/
│   ├── load_obs.py               # CTD / met 统一加载
│   ├── download_argo_box.py      # Tier A：Ifremer ERDDAP / argopy
│   ├── download_ndbc_met.py      # Tier A：NDBC 气象（Phase 1 可选）
│   ├── derived_gsw.py            # SA, CT, sigma0, sigma_theta, MLD
│   ├── qc_ctd.py
│   ├── plot_ctd_profile.py
│   ├── plot_ts_diagram.py
│   ├── plot_section.py
│   ├── plot_met_timeseries.py
│   ├── plot_cruise_multipanel.py
│   └── export_bundle.py          # SVG/PDF + output.md + qc_summary
├── references/
│   ├── obs-contract.md           # 双契约之一
│   ├── figure-contract.md        # 移植+裁剪 nature-figure 逻辑
│   ├── design-theory.md          # 物理海洋图为何这样画
│   ├── anti-patterns.md          # jet / 深度 / θ-T 混用 / 无 QC
│   ├── qa-contract.md            # 投稿前检查（含 source data）
│   ├── chart-types.md            # ★ 主索引：7 大家族 40+ chart ID
│   ├── design-theory.md          # 深度/TEOS-10/导出/色标
│   ├── api.md                    # PALETTE、figsize、save_pub
│   ├── common-patterns.md        # 多 panel 布局、反冗余
│   ├── ctd-profile-style.md
│   ├── ts-diagram-style.md
│   ├── section-style.md
│   ├── met-timeseries-style.md
│   ├── cruise-composite-style.md
│   ├── station-map-style.md      # 耦合 oceanlab-seafloor
│   ├── velocity-section-style.md
│   ├── spectra-style.md
│   ├── mld-style.md
│   ├── qc-style.md
│   ├── api.md                    # save_pub, apply_style, panel labels
│   ├── data-formats/
│   │   ├── seabird-cn.md
│   │   ├── csv-columns.md
│   │   └── netcdf-cf-obs.md
│   ├── data-sources/               # 公开数据源（Tier A/B/C）
│   │   ├── index.md
│   │   ├── argo-erddap.md          # MVP 默认 CTD 拉数
│   │   ├── wod-ncei.md
│   │   ├── goship-pangaea.md
│   │   ├── met-buoy-era5.md
│   │   └── adcp-mooring.md         # Phase 2
│   └── journal-profiles/
│       ├── jpo-ams.md            # 默认 ✅
│       ├── jgr-oceans.md         # ✅
│       ├── grl-aguf.md           # ✅
│       └── aslo-lo.md            # ✅
├── demo-data/synthetic_cruise/
└── evals/evals.json
```

---

## 八、QA contract 要点（physocean 扩展）

| Check | Pass |
|-------|------|
| Core claim | 一句，每 panel 可映射 |
| TEOS-10 | 密度来自 `gsw`，非手写公式 |
| Depth axis | **向下增加**，标签含 m 或 dbar |
| Salinity | PSU / g kg⁻¹，非 ppt 混写 |
| Colormap | 无 `jet`；T-S 等密度线清晰 |
| QC | 删点/插值策略已写入 caption 或 methods note |
| Panel labels | a,b,c lowercase bold |
| Export | SVG editable text + PDF fonttype 42 |
| Source data | 脚本可追溯到输入 CSV/nc 路径（脱敏写法） |
| Instrument | caption 含 CTD/传感器类型或「见 methods」 |

---

## 九、Eval 设计（skill-creator · 3 条，强调期刊规范）

| # | Prompt | with_skill 应多出 |
|---|--------|-------------------|
| 1 | 「CTD csv → T/S/σ_θ 剖面，**投 JPO 单栏**，写 obs+figure contract」 | gsw、invert_yaxis、双契约、禁 jet |
| 2 | 「4 站 θ-S + 温盐断面 multi-panel，**JGR-Oceans**」 | panel a/b/c、evidence hierarchy、σ 等值线 |
| 3 | 「航次气象+表层 SST 时序，QC 缺失段说明，**GRL 少 panel**」 | 时区、单位、qa-contract、compact layout |

**iteration-2 断言建议（学 oceanlab-seafloor benchmark）：**  
必须输出 `output.md` 含 obs-contract；必须 `gsw`；必须 `svg.fonttype`；禁止 `jet`；断面必须 `set_ylim` 深度向下。

---

## 十、与 oceanlab-seafloor 的关系（避免重复）

```
              ┌─────────────────────┐
              │   oceanlab-figure   │  ← L1 路由（用户只装这一个）
              └──────────┬──────────┘
           ┌───────────────┴───────────────┐
           ▼                               ▼
┌─────────────────────┐         ┌─────────────────────┐
│  oceanlab-physocean │         │  oceanlab-seafloor  │
│  obs + gsw + QC     │         │  bathymetry/survey  │
│  phys ocean charts  │         │  GEBCO / cartopy    │
└─────────────────────┘         └─────────────────────┘
           │ 共享 style / export / anti-patterns │
           └───────────────────────────────────┘
```

- **(physocean 独做)** T-S、CTD QC、σ_θ 断面、混合层、航次 obs-contract  
- **(seafloor 独做)** GEBCO、测线覆盖、地貌 multi-panel  
- **(联合)** cruise-composite 里 **b/c 调 physocean，a 站位图调 seafloor**（Phase 2 文档化）

---

## 十一、Phase 2 / 3

| 阶段 | 内容 |
|------|------|
| Phase 2 | ADCP 断面；mooring；Argo profile；中英文 caption 模板 |
| Phase 3 | 国内航次 Excel；CF NetCDF 导出；与 figure skill 联合 eval |
| 不做 | 地貌/GEBCO；风电 metocean；Nature 生命科学图（heatmap/blot） |

---

## 十二、定案记录（2026-05-28 默认拍板）

| # | 议题 | 决定 |
|---|------|------|
| 1 | 默认期刊 | **`jpo-ams`** |
| 2 | 双契约 | **obs-contract + figure-contract 均先写再画图** |
| 3 | MVP 范围 | **CTD + T-S + 断面**；`met-timeseries` **不进 Phase 1**（Phase 2） |
| 4 | 公开数据 Tier A | **仅 Argo ERDDAP**（`download_argo_box.py`）；WOD/GO-SHIP → Tier B |
| 5 | ERA5 | **Tier C**，caption 强制标注再分析 |
| 6 | Demo 区域 | **25–30°N, 130–135°E, 2020–2023**（西北太平洋 Argo box） |
| 7 | 仓库 | **独立 `oceanlab-physocean` repo**（与 figure 并列） |
| 8 | 开工顺序 | references → journal-profiles → **`download_argo_box.py` demo** → 出图脚本 |

---

## 十三、同意后的 2 周 MVP 节奏

| 天 | 交付 |
|----|------|
| 1–2 | obs-contract、figure-contract、anti-patterns、qa-contract、**data-sources/**、**jpo-ams.md** |
| 3–4 | **`download_argo_box.py`** + Argo NW Pacific demo `.nc` |
| 5–6 | `derived_gsw` + `plot_ctd_profile` + `plot_ts_diagram` |
| 7–8 | `plot_section` + `qc_ctd` + `export_bundle` + output.md 模板 |
| 9–10 | evals.json + iteration-1 benchmark |
| 11–14 | README、GitHub、公众号提纲 |

---

*OceanLab · 物理海洋 Skill 方案 v2 · 已定案 · MVP 开工*
