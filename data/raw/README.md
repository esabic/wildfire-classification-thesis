# Raw Data

This folder contains the raw satellite and reference data used in this project.
Due to file size, these are **not tracked in git** (see `.gitignore`). Follow the
steps below to obtain and place the data if setting up this project from scratch.

## 1. `sentinel2_prefire/` and `sentinel2_postfire/`

Sentinel-2 Level-2A (atmospherically corrected, bottom-of-atmosphere reflectance)
products, downloaded from the
[Copernicus Data Space Ecosystem](https://dataspace.copernicus.eu/) using the
Copernicus Browser.

**Study area / fire event:** Tučepi / Podgora, at the foot of Biokovo Nature Park,
Split-Dalmatia County, Croatia. Fire detected 30 July 2024, 19:32 UTC; last
update 1 August 2024, 09:47 UTC. Burned area: ~1259 ha (Sentinel-2-based EFFIS
mapping).

**Selected scenes:**

| Role | Product ID | Date | Tile | Cloud cover |
|---|---|---|---|---|
| Pre-fire | S2A_MSIL2A_20240727T094031_N0511_R036_T33TXH_20240727T154151 | 27 Jul 2024 | T33TXH | 0.002% |
| Post-fire | S2A_MSIL2A_20240809T095031_N0511_R079_T33TXH_20240809T133058 | 9 Aug 2024 | T33TXH | 0.002% |

To re-download: search the Copernicus Browser for the above product names, or
filter by tile T33TXH, date range, and Sentinel-2 L2A collection for the given
dates, then download the full `.SAFE` product.

## 2. `effis_burned_area/`

Burned area perimeter for the Tučepi/Podgora fire, obtained via the
[EFFIS Data Request Form](https://effis.jrc.ec.europa.eu/apps/data.request.form)
(Country: Croatia, Data type: Fire/Burnt Areas, date range 28/07/2024–05/08/2024).
The original EFFIS response contained 9 fire records for Croatia in that date
range; the record matching this fire (ID 235863, Tučepi, Splitsko-dalmatinska
županija, area 1259 ha, Sentinel-2-based mapping) was filtered out and saved as
`tucepi_fire_235863.shp` (with accompanying `.shx`, `.dbf`, `.prj`, `.cpg` files).

See `tucepi_fire_235863_README.txt` in this folder for full provenance details
and data license information.

## Folder Contents (expected)

```
data/raw/
├── sentinel2_prefire/
│   └── S2A_MSIL2A_20240727T094031_N0511_R036_T33TXH_20240727T154151.SAFE/
├── sentinel2_postfire/
│   └── S2A_MSIL2A_20240809T095031_N0511_R079_T33TXH_20240809T133058.SAFE/
└── effis_burned_area/
    ├── tucepi_fire_235863.shp
    ├── tucepi_fire_235863.shx
    ├── tucepi_fire_235863.dbf
    ├── tucepi_fire_235863.prj
    ├── tucepi_fire_235863.cpg
    └── tucepi_fire_235863_README.txt
```