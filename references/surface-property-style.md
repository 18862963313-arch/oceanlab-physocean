# Surface Property & Dynamic Topography Map Style

**Chart IDs:** `surface-property-map`, `dynamic-topography-map`, `property-map-gridded-obs`, `mld-map`  
**Family:** L · DPO §4.2.1 (surface T,S), §7 (dynamic topography)  
**Skill:** `both` (physocean data + often `oceanlab-seafloor` basemap)

---

## Surface property map (`surface-property-map`)

**Use:** horizontal distribution of **observed** surface θ, S, or σ at cast locations or shallowest CTD bin.

| Encoding | When |
|----------|------|
| Scatter colored by value | Few stations — honest |
| Contour from objective analysis | Many stations — **state OA method** in caption |

Do not use satellite SSS/SST gridded products without Tier C product label.

---

## Dynamic topography map (`dynamic-topography-map`)

**Use:** geostrophic circulation context from **hydrographic** survey (dynamic height relative to reference level).

- Computed from CTD/bottle + gsw — not altimetry alone  
- If altimetry SSH added for comparison → label **satellite product** separately  

DPO Chapter 7 standard figure type.

---

## Gridded observation map (`property-map-gridded-obs`)

Objective analysis (OI, kriging) from in-situ casts → 2D field.

Caption must include: analysis method, decorrelation scale, data count.

---

## Coupling with oceanlab-seafloor

```text
Panel a: GEBCO bathymetry + coast (oceanlab-seafloor)
Panel b: surface θ stations or dynamic height (physocean)
```

---

## Related

- `station-map-style.md`  
- `stratification-style.md` — `mld-map`  
- `oceanlab-seafloor` — bathymetry basemap
